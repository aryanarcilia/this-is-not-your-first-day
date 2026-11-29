import { BadRequestException, Injectable, NotFoundException } from '@nestjs/common';
import type {
  AssetItem,
  AssetLibrary,
  AssetUpdate,
  AuditionView,
  FileRef,
  ImageRequestView,
  OutputView,
  SoundCueView,
  VoicePartView,
} from '@studio/shared';
import { posix } from 'node:path';
import { PythonService } from '../python/python.service';
import { PROJECT_RE, RepoService } from '../repo/repo.service';
import { currentTake, isMedia, mediaKind, mimeOf, voiceState } from './media';

/** Folders whose media files must all be accounted for by some data document. */
const SCANNED = ['assets', 'voice', 'subtitles', 'capcut'];

/**
 * One view of every file a project uses: registered assets, AI image attempts,
 * sound cues/candidates, voice takes and auditions, timeline outputs, documents,
 * plus media on disk that no data document mentions ("untracked").
 */
@Injectable()
export class AssetsService {
  /** Paths in the project's media.lock.json, refreshed at the start of every library() call. */
  private onDrive = new Set<string>();

  constructor(
    private readonly repo: RepoService,
    private readonly python: PythonService,
  ) {}

  private check(id: string) {
    if (!PROJECT_RE.test(id)) throw new BadRequestException('ID project phải có dạng SCP-6820');
    if (!this.repo.projectIds().includes(id)) throw new NotFoundException(`Không có project ${id}`);
  }

  private ref(path: string | null | undefined, known?: Set<string>): FileRef | null {
    if (!path) return null;
    known?.add(path);
    let st = null;
    try {
      st = this.repo.stat(path);
    } catch {
      // Path outside the repo (bad data): report as missing.
    }
    return {
      path,
      exists: Boolean(st?.isFile()),
      on_drive: this.onDrive.has(path),
      bytes: st?.isFile() ? st.size : null,
      media: mediaKind(path),
      mime: mimeOf(path),
    };
  }

  library(id: string): AssetLibrary {
    this.check(id);
    const data = `production/${id}/data`;
    const known = new Set<string>();
    const json = <T>(rel: string) => this.repo.readJson<T>(`${data}/${rel}`);
    this.onDrive = new Set(Object.keys(this.repo.readJson<any>(`production/${id}/media.lock.json`)?.files ?? {}));

    // Registered media (authoritative registry).
    const assetsDoc = json<any>('assets.json');
    const registered: AssetItem[] = (assetsDoc?.assets ?? []).map((a: any) => {
      if (a.sidecar) known.add(a.sidecar);
      return {
        id: a.id,
        type: a.type,
        origin: a.origin,
        status: a.status,
        file: this.ref(a.path, known),
        sidecar: a.sidecar,
        parent_id: a.parent_id,
        request: a.request,
        source: a.source,
        license: a.license,
        tech: a.tech ?? {},
        uses: a.uses ?? [],
        notes: a.notes ?? '',
        updated_at: a.updated_at,
      };
    });

    // AI image requests and every attempt file.
    const images: ImageRequestView[] = (json<any>('images.json')?.requests ?? []).map((r: any) => ({
      id: r.id,
      status: r.status,
      scene_id: r.scene_id,
      purpose_vi: r.purpose_vi,
      prompt: r.prompt,
      aspect_ratio: r.aspect_ratio,
      asset_id: r.asset_id,
      updated_at: r.updated_at,
      attempts: (r.attempts ?? []).map((t: any) => {
        if (t.sidecar) known.add(t.sidecar);
        return { n: t.n, status: t.status, model: t.model, file: this.ref(t.file, known), width: t.width, height: t.height, error: t.error, created_at: t.created_at };
      }),
    }));

    // Sound cues (candidates are remote previews until fetched into assets).
    const sounds: SoundCueView[] = (json<any>('sounds.json')?.cues ?? []).map((c: any) => ({
      id: c.id,
      kind: c.kind,
      status: c.status,
      scene_id: c.scene_id,
      brief_vi: c.brief_vi,
      queries: c.queries,
      asset_ids: c.asset_ids ?? [],
      updated_at: c.updated_at,
      candidates: (c.candidates ?? []).map((k: any) => ({
        id: k.id,
        source: k.source,
        title: k.title,
        duration_s: k.duration_s,
        license: k.license,
        license_class: k.license_class,
        creator: k.creator,
        page_url: k.page_url,
        preview_url: k.preview_url,
        status: k.status,
        asset_id: k.asset_id,
        notes: k.notes,
      })),
    }));

    // Voice: script spine lines joined with their takes.
    const voice: VoicePartView[] = [];
    const outputs: OutputView[] = [];
    const parts = this.repo
      .list(`${data}/script`)
      .map((d) => /^part(\d+)\.json$/.exec(d.name)?.[1])
      .filter((n): n is string => Boolean(n))
      .sort();
    for (const nn of parts) {
      const script = json<any>(`script/part${nn}.json`);
      if (!script) continue;
      const vp = json<any>(`voice/part${nn}.json`)?.lines ?? {};
      const states: VoicePartView['states'] = {};
      const lines = script.lines.map((l: any) => {
        const v = vp[l.id];
        const state = voiceState(l.text_hash, v);
        states[state] = (states[state] ?? 0) + 1;
        const cur = currentTake(l.text_hash, v);
        return {
          id: l.id,
          scene: l.scene,
          role: l.role,
          text: l.text,
          text_vi: l.text_vi ?? '',
          state,
          review: { status: v?.review?.status ?? 'pending', chosen_take: v?.review?.chosen_take ?? null, notes: v?.review?.notes ?? '', actor: v?.review?.actor ?? null },
          takes: (v?.takes ?? []).map((t: any) => {
            if (t.wav && t.file) known.add(t.wav);
            return {
              take: t.take,
              voice: t.voice,
              status: t.status,
              file: this.ref(t.file || t.wav, known),
              duration_s: t.duration_s,
              text_match: t.text_match,
              current: cur?.take === t.take,
            };
          }),
        };
      });
      voice.push({ part: script.part, states, lines });

      const tl = json<any>(`timeline/part${nn}.json`);
      if (tl) {
        const audio = this.ref(tl.audio?.file, known);
        if (audio) outputs.push({ label_vi: 'Voice ghép (assembled)', part: script.part, file: audio, note: tl.provisional ? 'tạm tính' : undefined });
        const srt = this.ref(tl.exports?.srt, known);
        if (srt) outputs.push({ label_vi: 'Phụ đề SRT', part: script.part, file: srt, note: tl.provisional ? 'thời gian ước lượng' : undefined });
        const map = this.ref(tl.exports?.map, known);
        if (map) outputs.push({ label_vi: 'Bản đồ thời gian', part: script.part, file: map });
      }
    }

    // Auditions (casting samples).
    const auditions: AuditionView[] = (json<any>('voice_cast.json')?.auditions ?? []).map((a: any) => ({
      id: a.id,
      role: a.role,
      text: a.text,
      created_at: a.created_at,
      results: (a.results ?? []).map((r: any) => {
        if (r.wav && r.file) known.add(r.wav);
        return { voice: r.voice, verdict: r.verdict, notes: r.notes ?? '', file: this.ref(r.file || r.wav, known) };
      }),
    }));

    // Documents: scripts, briefs, prompts, research notes.
    const docs = [
      ...this.repo.walkFiles(`production/${id}`, (p) => p === `production/${id}/data` || SCANNED.some((s) => p === `production/${id}/${s}`), 2),
      ...this.repo.walkFiles(`scripts-en/${id}`, () => false, 3),
      ...this.repo.list(`research/${id}`).filter((d) => d.isFile()).map((d) => `research/${id}/${d.name}`),
    ].filter((p) => mediaKind(p) === 'text');
    const documents = docs.sort().map((p) => this.ref(p)!);

    // Media on disk that no document references.
    const untracked = SCANNED.flatMap((s) => this.repo.walkFiles(`production/${id}/${s}`))
      .filter((p) => isMedia(p) && !known.has(p))
      .sort()
      .map((p) => this.ref(p)!);

    const all = [
      ...registered.map((a) => a.file),
      ...images.flatMap((r) => r.attempts.map((t) => t.file)),
      ...voice.flatMap((p) => p.lines.flatMap((l) => l.takes.map((t) => t.file))),
      ...auditions.flatMap((a) => a.results.map((r) => r.file)),
      ...outputs.map((o) => o.file),
      ...untracked,
    ].filter((f): f is FileRef => Boolean(f));
    const schema = this.repo.readJson<any>('tools/studio/schemas/assets.schema.json');
    const props = schema.properties.assets.items.properties;

    return {
      project: id,
      revisions: { assets: assetsDoc?.revision ?? 0 },
      registered,
      images,
      sounds,
      voice,
      auditions,
      outputs,
      documents,
      untracked,
      totals: {
        files: all.filter((f) => f.exists).length,
        bytes: all.reduce((n, f) => n + (f.bytes ?? 0), 0),
        missing: all.filter((f) => !f.exists && !f.on_drive).length,
        untracked: untracked.length,
      },
      vocab: { asset_statuses: props.status.enum, license_classes: props.license.properties.class.enum },
    };
  }

  /** Edit one registered asset through studio.py asset (validated, locked). */
  async update(id: string, assetId: string, body: AssetUpdate): Promise<AssetLibrary> {
    this.check(id);
    if (!/^(IMG|CLIP|SFX|AMB|MUS)-[A-Za-z0-9-]+$/.test(assetId)) throw new BadRequestException('ID asset không hợp lệ');
    if (!Number.isInteger(body?.revision)) throw new BadRequestException('Thiếu revision (cần để chống ghi đè).');
    const lib = this.library(id);
    const args = ['asset', '--episode', id, '--id', assetId, '--existing', '--revision', String(body.revision)];
    const base = args.length;
    if (body.status !== undefined) {
      if (!lib.vocab.asset_statuses.includes(body.status)) throw new BadRequestException(`Trạng thái không hợp lệ: ${body.status}`);
      args.push('--status', body.status);
    }
    if (body.license_class !== undefined) {
      if (!lib.vocab.license_classes.includes(body.license_class)) throw new BadRequestException(`Loại license không hợp lệ: ${body.license_class}`);
      args.push('--license-class', body.license_class);
    }
    if (body.license) args.push('--license', String(body.license));
    if (body.credit) args.push('--credit', String(body.credit));
    if (body.note !== undefined) args.push('--note', String(body.note));
    if (args.length === base) throw new BadRequestException('Không có thay đổi nào');
    await this.python.write(args);
    return this.library(id);
  }

  /** Absolute path of a project file that may be streamed to the browser (must exist locally). */
  mediaPath(id: string, rel: string): string {
    const abs = this.checkMediaPath(id, rel);
    if (!this.repo.stat(rel)?.isFile()) throw new NotFoundException(`Không có file ${rel} trên máy này`);
    return abs;
  }

  /** Validate that `rel` is a viewable file of this project; returns its absolute path (may not exist). */
  checkMediaPath(id: string, rel: string): string {
    this.check(id);
    const roots = [`production/${id}/`, `scripts-en/${id}/`, `research/${id}/`];
    // Normalise BEFORE the prefix check so "production/SCP-X/../../AGENTS.md" cannot pass.
    const clean = typeof rel === 'string' ? posix.normalize(rel) : '';
    if (!rel || clean !== rel || rel.split('/').includes('..') || !roots.some((r) => clean.startsWith(r))) {
      throw new BadRequestException('Chỉ mở file thuộc project này');
    }
    if (mediaKind(rel) === 'other' && !rel.endsWith('.pdf')) throw new BadRequestException('Loại file không xem được');
    return this.repo.abs(rel);
  }
}
