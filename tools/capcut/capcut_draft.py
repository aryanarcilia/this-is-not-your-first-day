"""Minimal CapCut (desktop 9.8, macOS) draft writer.

Experimental. Writes a NEW draft folder into CapCut's project root and registers
it in root_meta_info.json. Never modifies an existing draft. CapCut must be
closed while it runs (it rewrites drafts on quit).

Media are copied into <draft>/media/ because CapCut is sandboxed: it can read
its own project root but not arbitrary paths written into a draft.

Element templates come from tools/capcut/templates.json (cloned from the
user's own drafts, user paths blanked). Effect/animation resources must already
be in CapCut's local effect cache (they are, for every id used here).

Coordinates: x, y in pixels on a 1920x1080 canvas (origin top-left, element
centre). Times in seconds.
"""
import copy, json, os, shutil, subprocess, time, uuid

ROOT = os.path.expanduser("~/Movies/CapCut/User Data/Projects/com.lveditor.draft")
CACHE = os.path.expanduser(
    "~/Library/Containers/com.lemon.lvoverseas/Data/Movies/CapCut/User Data/Cache/effect")
SYSFONT = "/Applications/CapCut.app/Contents/Resources/Font/SystemFont/en.ttf"
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.path.join(HERE, "templates.json")))
SEC = 1_000_000
W, H = 1920, 1080

ANIM_ID = {"Zoom In": "6798332801864176142", "Zoom Out": "6798332584276267527"}


def U():
    return str(uuid.uuid4()).upper()


def us(t):
    return int(round(t * SEC))


def cache_path(rid):
    d = os.path.join(CACHE, rid)
    if not os.path.isdir(d):
        raise SystemExit(f"effect {rid} not in CapCut cache; open it once in CapCut first")
    sub = [x for x in os.listdir(d) if not x.startswith(".")]
    return os.path.join(d, sub[0])


def rgb(hexs):
    h = hexs.lstrip("#")
    return [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]


def pos(x, y):
    return {"x": (x - W / 2) / (W / 2), "y": (H / 2 - y) / (H / 2)}


class Draft:
    def __init__(self, name, skeleton="1130"):
        self.name = name
        self.dst = os.path.join(ROOT, name)
        self.skel = os.path.join(ROOT, skeleton)
        self.media = os.path.join(self.dst, "media")
        d = json.load(open(os.path.join(self.skel, "draft_info.json")))
        self.info = d
        self.mats = {k: ([] if isinstance(v, list) else v) for k, v in d["materials"].items()}
        self.tracks = {}  # (kind, n) -> track dict
        self.busy = {}  # (kind, n) -> list of (start, end)
        self.photos_meta = []
        self.pending = {}  # final media path -> source path
        self.duration = 0

    # ---------- tracks ----------
    def _track(self, kind, start, end, lane=None):
        """Return first track of kind free in [start, end). lane forces a track."""
        n = 0 if lane is None else lane
        while True:
            key = (kind, n)
            spans = self.busy.setdefault(key, [])
            if lane is not None or all(end <= a or start >= b for a, b in spans):
                if key not in self.tracks:
                    tk = copy.deepcopy(T["track_keys"])
                    ttype = {"main": "video", "over": "video", "text": "text", "sub": "text",
                             "fx": "effect", "audio": "audio"}[kind]
                    tk.update(id=U(), type=ttype, segments=[], flag=0, attribute=0)
                    self.tracks[key] = tk
                spans.append((start, end))
                self.duration = max(self.duration, end)
                return self.tracks[key]
            n += 1

    # ---------- media ----------
    def add_media(self, src, name=None):
        """Register a file to be copied into <draft>/media/; returns its final path."""
        dst = os.path.join(self.media, name or os.path.basename(src))
        prev = self.pending.get(dst)
        if prev and prev != src:
            raise SystemExit(f"media name clash: {dst}")
        self.pending[dst] = src
        return dst

    def _photo_mat(self, path):
        out = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", self.pending.get(path, path)],
                             capture_output=True, text=True).stdout.split()
        w, h = int(out[out.index("pixelWidth:") + 1]), int(out[out.index("pixelHeight:") + 1])
        m = copy.deepcopy(T["video_mat"])
        m.update(id=U(), unique_id=uuid.uuid4().hex, path=path, width=w, height=h, type="photo",
                 duration=10800000000, material_name=os.path.basename(path),
                 local_material_id="", origin_material_id="", media_path="")
        self.mats["videos"].append(m)
        if path not in [p["file_Path"] for p in self.photos_meta]:
            self.photos_meta.append({"ai_group_type": "", "create_time": int(time.time()),
                                     "duration": 5000000, "enter_from": 0,
                                     "extra_info": os.path.basename(path), "file_Path": path,
                                     "height": h, "id": str(uuid.uuid4()),
                                     "import_time": int(time.time()),
                                     "import_time_ms": int(time.time() * SEC), "item_source": 1,
                                     "material_color_tag": "", "md5": "", "metetype": "photo",
                                     "roughcut_time_range": {"duration": -1, "start": -1},
                                     "sub_time_range": {"duration": -1, "start": -1},
                                     "type": 0, "width": w})
        return m

    def _refs(self, base_refs, anims):
        ids = []
        for kind, items in base_refs.items():
            for it in items:
                x = copy.deepcopy(it)
                x["id"] = U()
                if kind == "material_animations":
                    x["animations"] = anims
                self.mats.setdefault(kind, []).append(x)
                ids.append(x["id"])
        return ids

    def _anim(self, name, start, dur, rid=None):
        if name in ANIM_ID:  # combo zoom, cloned from the Typewriter entry shape
            a = copy.deepcopy(T["anim"]["Fade In"])
            rid = ANIM_ID[name]
            a.update(id=rid, resource_id=rid, third_resource_id=rid, name=name, type="in",
                     path=cache_path(rid))
        else:
            a = copy.deepcopy(T["anim"][name])
            a["path"] = cache_path(a["resource_id"])
        a.update(start=start, duration=dur, request_id="")
        return a

    # ---------- photo clip ----------
    def photo(self, path, start, end, kind="main", motion=None, alpha=1.0, scale=1.0,
              x=W / 2, y=H / 2, flip=False, lane=None, fade_in=0.0, fade_out=0.0, kf=None):
        """motion: 'Zoom In' | 'Zoom Out' | 'Pan Left' | 'Pan Right' | None.
        fade_in/fade_out: seconds of Fade In / Fade Out animation (overlays)."""
        tr = self._track(kind, start, end, lane=lane if kind == "main" else lane)
        m = self._photo_mat(path)
        dur = us(end) - us(start)
        seg = copy.deepcopy(T["video_seg"])
        sc = scale
        kfs = []
        anims = []
        if fade_in:
            anims.append(self._anim("Fade In", 0, min(us(fade_in), dur // 2)))
        if fade_out:
            od = min(us(fade_out), dur // 2)
            anims.append(self._anim("Fade Out", dur - od, od))
        if motion in ("Zoom In", "Zoom Out"):
            anims = [self._anim(motion, 0, dur)]
        elif motion in ("Pan Left", "Pan Right"):
            sc = max(scale, 1.12)
            amp = (sc - 1) * 0.85
            x0, x1 = (amp, -amp) if motion == "Pan Left" else (-amp, amp)
            kfs = [{"id": U(), "material_id": "", "property_type": "KFTypePositionX",
                    "keyframe_list": [
                        {"id": U(), "curveType": "Line", "time_offset": t,
                         "left_control": {"x": 0.0, "y": 0.0}, "right_control": {"x": 0.0, "y": 0.0},
                         "values": [v], "string_value": "", "graphID": ""}
                        for t, v in ((0, x0), (dur, x1))]}]
        # kf: {"KFTypeScaleX"|"KFTypePositionX"|"KFTypePositionY"|"KFTypeAlpha": [(t_s, value), ...]}
        # times relative to the clip start; ScaleX drives uniform scale (verified in user drafts)
        for prop, pts in (kf or {}).items():
            kfs.append({"id": U(), "material_id": "", "property_type": prop, "keyframe_list": [
                {"id": U(), "curveType": "Line", "time_offset": us(t),
                 "left_control": {"x": 0.0, "y": 0.0}, "right_control": {"x": 0.0, "y": 0.0},
                 "values": [v], "string_value": "", "graphID": ""} for t, v in pts]})
            if prop == "KFTypeScaleX":
                sc = pts[0][1]
        seg.update(id=U(), material_id=m["id"],
                   source_timerange={"start": 0, "duration": dur},
                   target_timerange={"start": us(start), "duration": dur},
                   common_keyframes=kfs, keyframe_refs=[])
        p = pos(x, y)
        for k in kfs:
            if k["property_type"] == "KFTypePositionX":
                p["x"] = k["keyframe_list"][0]["values"][0]
            elif k["property_type"] == "KFTypePositionY":
                p["y"] = k["keyframe_list"][0]["values"][0]
        seg["clip"] = {"scale": {"x": sc, "y": sc}, "rotation": 0.0, "transform": p,
                       "flip": {"vertical": False, "horizontal": flip}, "alpha": alpha}
        seg["uniform_scale"] = {"on": True, "value": sc}
        seg["extra_material_refs"] = self._refs(T["seg_refs"], anims)
        tr["segments"].append(seg)
        return seg

    # ---------- video clip ----------
    def video(self, path, start, end, kind="main", lane=None, src_start=0.0, fade_in=0.0, fade_out=0.0):
        """Silent video footage (pre-rendered to the exact look/speed; speed stays 1.0).
        src_start: where in the file this segment begins (seconds)."""
        src = self.pending.get(path, path)
        probe = json.loads(subprocess.run(
            ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
             "stream=width,height:format=duration", "-of", "json", src],
            capture_output=True, text=True, check=True).stdout)
        w, h = probe["streams"][0]["width"], probe["streams"][0]["height"]
        mdur = us(float(probe["format"]["duration"]))
        dur = us(end) - us(start)
        if us(src_start) + dur > mdur + 1000:
            raise ValueError(f"{os.path.basename(path)}: segment runs past the end of the file")
        tr = self._track(kind, start, end, lane=lane)
        m = copy.deepcopy(T["video_mat"])
        m.update(id=U(), unique_id=uuid.uuid4().hex, path=path, width=w, height=h, type="video",
                 duration=mdur, has_audio=False, material_name=os.path.basename(path),
                 local_material_id="", origin_material_id="", media_path="")
        self.mats["videos"].append(m)
        if path not in [p["file_Path"] for p in self.photos_meta]:
            self.photos_meta.append({"ai_group_type": "", "create_time": int(time.time()),
                                     "duration": mdur, "enter_from": 0,
                                     "extra_info": os.path.basename(path), "file_Path": path,
                                     "height": h, "id": str(uuid.uuid4()),
                                     "import_time": int(time.time()),
                                     "import_time_ms": int(time.time() * SEC), "item_source": 1,
                                     "material_color_tag": "", "md5": "", "metetype": "video",
                                     "roughcut_time_range": {"duration": -1, "start": -1},
                                     "sub_time_range": {"duration": -1, "start": -1},
                                     "type": 0, "width": w})
        anims = []
        if fade_in:
            anims.append(self._anim("Fade In", 0, min(us(fade_in), dur // 2)))
        if fade_out:
            od = min(us(fade_out), dur // 2)
            anims.append(self._anim("Fade Out", dur - od, od))
        seg = copy.deepcopy(T["video_seg"])
        seg.update(id=U(), material_id=m["id"], speed=1.0,
                   source_timerange={"start": us(src_start), "duration": dur},
                   target_timerange={"start": us(start), "duration": dur},
                   common_keyframes=[], keyframe_refs=[], volume=0.0, last_nonzero_volume=1.0)
        seg["clip"] = {"scale": {"x": 1.0, "y": 1.0}, "rotation": 0.0, "transform": pos(W / 2, H / 2),
                       "flip": {"vertical": False, "horizontal": False}, "alpha": 1.0}
        seg["uniform_scale"] = {"on": True, "value": 1.0}
        seg["extra_material_refs"] = self._refs(T["seg_refs"], anims)
        tr["segments"].append(seg)
        return seg

    # ---------- text ----------
    def text(self, runs, start, end, x=W / 2, y=H / 2, size=8, kind="text", anim="Fade In",
             anim_out=None, align=1, alpha=1.0, stroke=False, lane=None, font=None):
        """runs: str or list of (text, '#RRGGBB'). Default colour #C9CED1.
        font: a name in templates.json "fonts" (harvested from a user draft), else the system font."""
        fnt = T["fonts"][font] if font else None
        fpath = os.path.expanduser(fnt["font"]["path"]) if fnt else SYSFONT
        fid = fnt["font"]["resource_id"] if fnt else ""
        if isinstance(runs, str):
            runs = [(runs, "#C9CED1")]
        txt = "".join(r[0] for r in runs)
        tr = self._track(kind, start, end, lane=lane)
        tm = copy.deepcopy(T["text_mat"])
        tm["id"] = U()
        styles, i = [], 0
        for s, col in runs:
            n = len(s.encode("utf-16-le")) // 2
            st = {"fill": {"alpha": 1.0, "content": {"render_type": "solid",
                                                      "solid": {"alpha": 1.0, "color": rgb(col)}}},
                  "font": {"id": fid, "path": fpath}, "range": [i, i + n], "size": size}
            if fnt and fnt.get("bold"):
                st["bold"] = True
            if stroke:
                st["strokes"] = [{"content": {"render_type": "solid",
                                              "solid": {"alpha": 1.0, "color": [0, 0, 0]}},
                                  "width": 0.06}]
            styles.append(st)
            i += n
        tm["content"] = json.dumps({"styles": styles, "text": txt}, ensure_ascii=False)
        fonts = []
        if fnt:
            fonts = [dict(fnt["font"], id=U(), path=fpath)]
        tm.update(base_content="", recognize_text="", fonts=fonts, font_path=fpath,
                  font_resource_id=fid, font_title="none", font_size=float(size),
                  text_color=runs[0][1], alignment=align, line_max_width=0.9,
                  border_color="#000000" if stroke else "", border_width=0.06 if stroke else 0.08)
        if fnt and fnt.get("bold"):
            tm["bold_width"] = fnt.get("bold_width", 0.008)
        self.mats["texts"].append(tm)
        dur = us(end) - us(start)
        anims = []
        if anim:
            anims.append(self._anim(anim, 0, min(500000, dur // 2)))
        if anim_out:
            od = min(500000, dur // 2)
            anims.append(self._anim(anim_out, dur - od, od))
        seg = copy.deepcopy(T["text_seg"])
        seg.update(id=U(), material_id=tm["id"],
                   source_timerange={"start": 0, "duration": dur},
                   target_timerange={"start": us(start), "duration": dur},
                   common_keyframes=[], keyframe_refs=[])
        seg["clip"] = {"scale": {"x": 1.0, "y": 1.0}, "rotation": 0.0, "transform": pos(x, y),
                       "flip": {"vertical": False, "horizontal": False}, "alpha": alpha}
        tmpl = copy.deepcopy(T["text_refs_anim"])
        tmpl["id"] = U()
        tmpl["animations"] = anims
        self.mats.setdefault("material_animations", []).append(tmpl)
        seg["extra_material_refs"] = [tmpl["id"]]
        tr["segments"].append(seg)
        return seg

    # ---------- screen effect ----------
    def effect(self, name, start, end):
        tr = self._track("fx", start, end)
        g = copy.deepcopy(T["video_effects"][name])
        g.update(id=U(), request_id="", path=cache_path(g["resource_id"]))
        self.mats["video_effects"].append(g)
        es = copy.deepcopy(T["effect_track"]["segments"][0])
        es.update(id=U(), material_id=g["id"], extra_material_refs=[], common_keyframes=[],
                  target_timerange={"start": us(start), "duration": us(end) - us(start)})
        tr["segments"].append(es)

    # ---------- audio ----------
    def audio(self, path, start, dur_s, track_name="", src_start=0.0, mat_dur=None, lane=None,
              voice_changer=None, voice_filters=(), gain_db=0.0):
        """voice_changer: dict from production/character_voice_fx.json (capcut_voice_changer).
        CapCut renders it (cloud) into <draft>/Resources/audioAlg/ when the draft is opened."""
        tr = self._track("audio", start, start + dur_s, lane=lane)
        if track_name:
            tr.update(name=track_name, is_default_name=False)
        a = copy.deepcopy(T["audio"]["mat"])
        a.update(id=U(), path=path, name=os.path.basename(path), duration=us(mat_dur or dur_s),
                 type="extract_music", category_name="local", local_material_id="")
        self.mats["audios"].append(a)
        seg = copy.deepcopy(T["audio"]["seg"])
        seg.update(id=U(), material_id=a["id"], common_keyframes=[], keyframe_refs=[],
                   source_timerange={"start": us(src_start), "duration": us(dur_s)},
                   target_timerange={"start": us(start), "duration": us(dur_s)})
        # unity gain: the template clip was a ducked music bed (-15.7 dB + fades)
        g = 10 ** (gain_db / 20)
        seg.update(volume=g, last_nonzero_volume=g)
        ids = []
        for kind, items in T["audio"]["refs"].items():
            if kind == "audio_fades":
                continue
            for it in items:
                x = copy.deepcopy(it)
                x["id"] = U()
                self.mats.setdefault(kind, []).append(x)
                ids.append(x["id"])
        if voice_changer:
            vc = copy.deepcopy(T["audio_effect"])
            vc.update(id=U(), constant_material_id=U(), name=voice_changer["name"],
                      resource_id=voice_changer["resource_id"],
                      third_resource_id=voice_changer.get("third_resource_id", ""),
                      speaker_id=voice_changer.get("speaker_id", vc.get("speaker_id", "")),
                      category_name=voice_changer.get("group", vc.get("category_name", "")),
                      production_path="", path="",
                      time_range={"start": us(src_start), "duration": us(dur_s)})
            self.mats.setdefault("audio_effects", []).append(vc)
            ids.append(vc["id"])
        for vf in voice_filters:  # CapCut "Voice filters" (e.g. Lo-Fi); stack after a voice character
            x = copy.deepcopy(T["voice_filters"][vf["name"]])
            x.update(id=U(), constant_material_id=U(), path=os.path.expanduser(x.get("path", "")))
            for prm in x.get("audio_adjust_params", []):
                if prm["name"] in vf.get("params", {}):
                    prm["value"] = vf["params"][prm["name"]]
            self.mats.setdefault("audio_effects", []).append(x)
            ids.append(x["id"])
        if voice_changer or voice_filters:
            # CapCut only runs a clip's voice effects when its audio material has
            # check_flag bit 2 (manual drafts: 3 with an effect, 1 without). With 1
            # the effect shows in the panel but is not heard (v12, user 2026-12-02).
            a["check_flag"] = a.get("check_flag", 1) | 2
        seg["extra_material_refs"] = ids
        tr["segments"].append(seg)

    # ---------- write ----------
    def save(self):
        if subprocess.run(["pgrep", "-x", "CapCut"], capture_output=True).returncode == 0:
            # normal quit (same as Cmd+Q, CapCut saves first); user OK'd this 2026-12-02
            subprocess.run(["osascript", "-e", 'tell application id "com.lemon.lvoverseas" to quit'])
            for _ in range(30):
                time.sleep(1)
                if subprocess.run(["pgrep", "-x", "CapCut"], capture_output=True).returncode:
                    break
            else:
                raise SystemExit("CapCut is still running: quit it (Cmd+Q) first")
        if os.path.exists(self.dst):
            raise SystemExit(f"exists, refusing to overwrite: {self.dst}")
        shutil.copytree(self.skel, self.dst, ignore=shutil.ignore_patterns(
            "draft.extra", "*.bak", "template*.tmp", "crypto_key_store.dat*", "media"))
        os.makedirs(self.media, exist_ok=True)
        for dst, src in self.pending.items():
            os.makedirs(os.path.dirname(dst), exist_ok=True)   # media/<part>/ subfolders
            shutil.copy2(src, dst)
        return self._write()

    def _ordered_tracks(self):
        order = ["main", "over", "fx", "text", "sub", "audio"]
        keys = sorted(self.tracks, key=lambda k: (order.index(k[0]), k[1]))
        out = []
        for k in keys:
            t = self.tracks[k]
            t["segments"].sort(key=lambda s: s["target_timerange"]["start"])
            out.append(t)
        return out

    def _write(self):
        d, dst = self.info, self.dst
        now_us = int(time.time() * SEC)
        tl_id = U()
        total = us(self.duration)
        d.update(id=tl_id, duration=total, tracks=self._ordered_tracks(), materials=self.mats, name="")
        d["canvas_config"] = {"ratio": "16:9", "width": W, "height": H, "background": None}
        d["fps"] = 30.0
        tdir = os.path.join(dst, "Timelines")
        old = [x for x in os.listdir(tdir) if os.path.isdir(os.path.join(tdir, x))][0]
        os.rename(os.path.join(tdir, old), os.path.join(tdir, tl_id))
        pj = json.load(open(os.path.join(tdir, "project.json")))
        pj.update(id=U(), main_timeline_id=tl_id, create_time=now_us, update_time=now_us)
        pj["timelines"] = [dict(pj["timelines"][0], id=tl_id, create_time=now_us, update_time=now_us)]
        json.dump(pj, open(os.path.join(tdir, "project.json"), "w"))
        for p in (os.path.join(dst, "draft_info.json"), os.path.join(tdir, tl_id, "draft_info.json")):
            json.dump(d, open(p, "w"), ensure_ascii=False)
        for junk in ("template.json", "template.tmp", "draft.extra", "draft_info.json.bak", "template-2.tmp"):
            p = os.path.join(tdir, tl_id, junk)
            if os.path.exists(p):
                os.remove(p)
        lay = json.load(open(os.path.join(dst, "timeline_layout.json")))
        lay["dockItems"][0]["timelineIds"] = [tl_id]
        json.dump(lay, open(os.path.join(dst, "timeline_layout.json"), "w"))
        json.dump({}, open(os.path.join(dst, "key_value.json"), "w"))
        json.dump({"draft_materials": [], "draft_virtual_store": [{"type": i, "value": []} for i in (0, 1, 2)]},
                  open(os.path.join(dst, "draft_virtual_store.json"), "w"))
        with open(os.path.join(dst, "draft_settings"), "w") as f:
            f.write(f"[General]\ndraft_create_time={int(time.time())}\ndraft_last_edit_time={int(time.time())}\n"
                    "real_edit_keys=0\nreal_edit_seconds=0\n")
        draft_id = U()
        meta = json.load(open(os.path.join(self.skel, "draft_meta_info.json")))
        for k in list(meta):
            if k.startswith("tm_draft_cloud"):
                meta[k] = "" if isinstance(meta[k], str) else (-1 if "parent" in k else 0)
        meta.update(draft_id=draft_id, draft_name=self.name, draft_fold_path=dst,
                    cloud_package_completed_time="", tm_draft_create=now_us,
                    tm_draft_modified=now_us, tm_duration=total)
        meta["draft_materials"] = [{"type": t, "value": (self.photos_meta if t == 0 else [])}
                                   for t in (0, 1, 2, 3, 6, 7, 8)]
        json.dump(meta, open(os.path.join(dst, "draft_meta_info.json"), "w"), ensure_ascii=False)
        rp = os.path.join(ROOT, "root_meta_info.json")
        bdir = os.path.join(os.path.dirname(ROOT), "draft-backups")
        os.makedirs(bdir, exist_ok=True)
        bak = os.path.join(bdir, f"root_meta_info.before-{self.name}.{int(time.time())}.json")
        shutil.copy2(rp, bak)
        r = json.load(open(rp))
        ent = copy.deepcopy([x for x in r["all_draft_store"] if x["draft_fold_path"] == self.skel][0])
        for k in list(ent):
            if k.startswith("tm_draft_cloud"):
                ent[k] = "" if isinstance(ent[k], str) else (-1 if "parent" in k else 0)
        ent.update(draft_id=draft_id, draft_name=self.name, draft_fold_path=dst,
                   draft_json_file=os.path.join(dst, "draft_info.json"),
                   draft_cover=os.path.join(dst, "draft_cover.jpg"),
                   tm_draft_create=now_us, tm_draft_modified=now_us, tm_duration=total)
        r["all_draft_store"].insert(0, ent)
        json.dump(r, open(rp, "w"), ensure_ascii=False)
        return dict(path=dst, draft_id=draft_id, timeline=tl_id, backup=bak,
                    tracks=[(t["type"], len(t["segments"])) for t in d["tracks"]])


class Shifted:
    """View of a Draft that places everything `offset` seconds later.

    Lets one episode builder (e.g. P01) be appended after another (the INTRO) in
    a single draft without changing its own times."""

    def __init__(self, draft, offset):
        self._d, self.offset = draft, offset

    def __getattr__(self, k):
        return getattr(self._d, k)

    def photo(self, path, start, end, *a, **k):
        return self._d.photo(path, start + self.offset, end + self.offset, *a, **k)

    def video(self, path, start, end, *a, **k):
        return self._d.video(path, start + self.offset, end + self.offset, *a, **k)

    def text(self, runs, start, end, *a, **k):
        return self._d.text(runs, start + self.offset, end + self.offset, *a, **k)

    def effect(self, name, start, end):
        return self._d.effect(name, start + self.offset, end + self.offset)

    def audio(self, path, start, dur_s, *a, **k):
        return self._d.audio(path, start + self.offset, dur_s, *a, **k)
