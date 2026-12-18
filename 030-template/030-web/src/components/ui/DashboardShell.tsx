import type { ReactNode } from 'react';
import { Compass, GitBranch } from 'lucide-react';
import { Badge } from './Badge';
import type { Tone } from '../../styles/tokens';

export interface DashboardShellProps {
  title: string;
  subtitle: string;
  branchName: string;
  statusLabel?: string;
  statusTone?: Tone;
  headerRight?: ReactNode;
  children: ReactNode;
}

/**
 * Shared top navigation chrome and responsive canvas so all three parallel
 * dashboards share a consistent layout side-by-side.
 */
export function DashboardShell({
  title,
  subtitle,
  branchName,
  statusLabel = 'Live Data',
  statusTone = 'success',
  headerRight,
  children,
}: DashboardShellProps) {
  return (
    <div className="min-h-screen bg-slate-50 text-slate-900">
      <header className="sticky top-0 z-20 border-b border-slate-200 bg-white/95 backdrop-blur-xs">
        <div className="mx-auto flex max-w-7xl flex-wrap items-center justify-between gap-4 px-4 py-4 sm:px-6 lg:px-8">
          <div className="flex items-start gap-3">
            <div className="mt-0.5 flex h-9 w-9 shrink-0 items-center justify-center rounded-lg bg-blue-600 text-white shadow-xs">
              <Compass className="h-5 w-5" />
            </div>
            <div>
              <div className="flex flex-wrap items-center gap-2">
                <span className="text-xs font-semibold tracking-wider text-blue-600 uppercase">
                  Northstar Commerce Analytics
                </span>
                <Badge tone="neutral">
                  <GitBranch className="h-3 w-3" />
                  {branchName}
                </Badge>
                <Badge tone={statusTone}>{statusLabel}</Badge>
              </div>
              <h1 className="mt-0.5 text-xl font-semibold tracking-tight text-slate-900">
                {title}
              </h1>
              <p className="text-sm text-slate-500">{subtitle}</p>
            </div>
          </div>
          {headerRight ? <div className="flex items-center gap-2">{headerRight}</div> : null}
        </div>
      </header>
      <main className="mx-auto max-w-7xl space-y-6 px-4 py-6 sm:px-6 lg:px-8">{children}</main>
    </div>
  );
}
