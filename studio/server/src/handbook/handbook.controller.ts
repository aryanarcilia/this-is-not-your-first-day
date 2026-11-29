import { Controller, Get, Query } from '@nestjs/common';
import { SchemaService } from '../repo/schema.service';
import { HandbookService } from './handbook.service';

@Controller('api')
export class HandbookController {
  constructor(
    private readonly handbook: HandbookService,
    private readonly schemas: SchemaService,
  ) {}

  @Get('meta')
  meta() {
    return this.schemas.meta();
  }

  @Get('handbook')
  index() {
    return this.handbook.handbook();
  }

  @Get('files')
  file(@Query('path') rel: string) {
    return this.handbook.file(rel);
  }
}
