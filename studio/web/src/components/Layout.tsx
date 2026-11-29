import { NavLink, Outlet } from 'react-router';
import { useLiveRefresh, useProjects } from '../lib/api';

const nav = ({ isActive }: { isActive: boolean }) =>
  `block rounded-md px-3 py-1.5 text-sm ${isActive ? 'bg-ink-800 text-ink-100' : 'text-ink-300 hover:bg-ink-850 hover:text-ink-100'}`;

export function Layout() {
  useLiveRefresh();
  const projects = useProjects();
  return (
    <div className="flex h-full">
      <aside className="flex w-60 shrink-0 flex-col border-r border-ink-800 bg-ink-900">
        <div className="border-b border-ink-800 px-4 py-4">
          <div className="text-[10px] font-semibold uppercase tracking-[0.2em] text-signal">SCP Studio</div>
          <div className="mt-1 text-sm font-semibold leading-tight">NO, THIS IS NOT YOUR FIRST DAY</div>
        </div>
        <nav className="flex-1 space-y-1 overflow-y-auto p-3">
          <NavLink to="/" end className={nav}>
            Projects
          </NavLink>
          <div className="space-y-0.5 pl-3">
            {projects.data?.map((p) => (
              <div key={p.id}>
                <NavLink to={`/projects/${p.id}`} end className={nav}>
                  <span className="font-mono text-xs">{p.id}</span>
                </NavLink>
                <NavLink to={`/projects/${p.id}/assets`} className={({ isActive }) => `${nav({ isActive })} pl-6 text-xs`}>
                  Assets
                </NavLink>
              </div>
            ))}
          </div>
          <div className="pt-3" />
          <NavLink to="/sync" className={nav}>
            Đồng bộ Drive
          </NavLink>
          <NavLink to="/handbook" className={nav}>
            Skills &amp; thiết lập
          </NavLink>
        </nav>
        <div className="border-t border-ink-800 px-4 py-3 text-[11px] text-ink-500">Dữ liệu: file trong repo · ghi qua studio.py</div>
      </aside>
      <main className="min-w-0 flex-1 overflow-y-auto">
        <Outlet />
      </main>
    </div>
  );
}
