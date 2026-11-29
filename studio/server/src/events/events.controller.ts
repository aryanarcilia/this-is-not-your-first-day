import { Controller, MessageEvent, Sse } from '@nestjs/common';
import { Observable, interval, map, merge } from 'rxjs';
import { EventsService } from './events.service';

@Controller('api')
export class EventsController {
  constructor(private readonly events: EventsService) {}

  /** Server-sent events: `change` on file edits, `ping` every 25 s to keep the stream open. */
  @Sse('events')
  stream(): Observable<MessageEvent> {
    return merge(
      this.events.changes.pipe(map((data) => ({ type: 'change', data }) as MessageEvent)),
      interval(25_000).pipe(map(() => ({ type: 'ping', data: {} }) as MessageEvent)),
    );
  }
}
