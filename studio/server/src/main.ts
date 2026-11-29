import 'reflect-metadata';
import { Logger } from '@nestjs/common';
import { NestFactory } from '@nestjs/core';
import type { NestExpressApplication } from '@nestjs/platform-express';
import type { NextFunction, Request, Response } from 'express';
import fs from 'node:fs';
import path from 'node:path';
import { AppModule } from './app.module';

// Local-only tool: bind to loopback so nothing on the network can read or write the repo.
const HOST = '127.0.0.1';
const PORT = Number(process.env.STUDIO_PORT || 4810);

async function bootstrap() {
  // forceCloseConnections: the UI keeps an SSE stream (/api/events) open forever; without
  // this, Ctrl+C waits for that connection to end and the server never stops.
  const app = await NestFactory.create<NestExpressApplication>(AppModule, { logger: ['error', 'warn', 'log'], forceCloseConnections: true });
  app.enableShutdownHooks();
  // Safety net: once a stop signal arrives, never hang longer than 3 s
  // (sync jobs are marked "interrupted" in onModuleDestroy before this fires).
  for (const signal of ['SIGINT', 'SIGTERM'] as const) {
    process.once(signal, () => setTimeout(() => process.exit(0), 3000).unref());
  }

  // Built web app (npm run build) is served by the same process; in dev, Vite proxies /api here.
  const web = path.resolve(__dirname, '../../web/dist');
  if (fs.existsSync(path.join(web, 'index.html'))) {
    app.useStaticAssets(web, { index: false });
    // Client-side routes (/projects/…, /handbook, /file) all load the SPA shell.
    app.use((req: Request, res: Response, next: NextFunction) => {
      if (req.method !== 'GET' || req.path.startsWith('/api/')) return next();
      res.sendFile(path.join(web, 'index.html'));
    });
  }

  await app.listen(PORT, HOST);
  Logger.log(`SCP Studio: http://${HOST}:${PORT}`, 'Studio');
}

bootstrap();
