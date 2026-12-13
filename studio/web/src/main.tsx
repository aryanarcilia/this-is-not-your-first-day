import { QueryClientProvider } from '@tanstack/react-query';
import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import { BrowserRouter, Route, Routes } from 'react-router';
import { Layout } from './components/Layout';
import './index.css';
import { queryClient } from './lib/api';
import { AssetsPage } from './pages/AssetsPage';
import { FilePage } from './pages/FilePage';
import { HandbookPage } from './pages/HandbookPage';
import { ProjectPage } from './pages/ProjectPage';
import { ProjectsPage } from './pages/ProjectsPage';
import { SyncPage } from './pages/SyncPage';
import { YoutubePage } from './pages/YoutubePage';

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <QueryClientProvider client={queryClient}>
      <BrowserRouter>
        <Routes>
          <Route element={<Layout />}>
            <Route index element={<ProjectsPage />} />
            <Route path="projects/:id" element={<ProjectPage />} />
            <Route path="projects/:id/assets" element={<AssetsPage />} />
            <Route path="projects/:id/youtube" element={<YoutubePage />} />
            <Route path="sync" element={<SyncPage />} />
            <Route path="handbook" element={<HandbookPage />} />
            <Route path="file" element={<FilePage />} />
          </Route>
        </Routes>
      </BrowserRouter>
    </QueryClientProvider>
  </StrictMode>,
);
