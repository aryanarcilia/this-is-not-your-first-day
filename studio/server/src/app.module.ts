import { Module } from '@nestjs/common';
import { AssetsController } from './assets/assets.controller';
import { AssetsService } from './assets/assets.service';
import { EventsController } from './events/events.controller';
import { EventsService } from './events/events.service';
import { HandbookController } from './handbook/handbook.controller';
import { HandbookService } from './handbook/handbook.service';
import { ProjectsController } from './projects/projects.controller';
import { ProjectsService } from './projects/projects.service';
import { PythonService } from './python/python.service';
import { RepoService } from './repo/repo.service';
import { SchemaService } from './repo/schema.service';
import { AuthService } from './sync/auth.service';
import { DriveService } from './sync/drive.service';
import { SyncJobsService } from './sync/sync-jobs.service';
import { DRIVE_API, SyncOpsService } from './sync/sync-ops.service';
import { SyncStateService } from './sync/sync-state.service';
import { SyncConfig } from './sync/sync.config';
import { SyncController } from './sync/sync.controller';
import { YoutubeController } from './youtube/youtube.controller';
import { YoutubeService } from './youtube/youtube.service';

@Module({
  controllers: [ProjectsController, AssetsController, HandbookController, EventsController, SyncController, YoutubeController],
  providers: [
    RepoService,
    AssetsService,
    SchemaService,
    PythonService,
    ProjectsService,
    HandbookService,
    EventsService,
    SyncConfig,
    AuthService,
    DriveService,
    { provide: DRIVE_API, useExisting: DriveService },
    SyncStateService,
    SyncOpsService,
    SyncJobsService,
    YoutubeService,
  ],
})
export class AppModule {}
