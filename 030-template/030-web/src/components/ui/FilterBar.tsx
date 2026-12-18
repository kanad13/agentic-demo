import type { ReactNode } from 'react';
import { RotateCcw } from 'lucide-react';

export interface FilterBarProps {
  children: ReactNode;
  onReset?: () => void;
  summaryText?: string;
}

export function FilterBar({ children, onReset, summaryText }: FilterBarProps) {
  return (
    <div className="flex flex-wrap items-center justify-between gap-3 rounded-xl border border-slate-200 bg-white px-4 py-3 shadow-xs">
      <div className="flex flex-wrap items-center gap-3">{children}</div>
      <div className="flex items-center gap-3">
        {summaryText ? (
          <span className="text-xs font-medium text-slate-500 tabular-nums">{summaryText}</span>
        ) : null}
        {onReset ? (
          <button
            type="button"
            onClick={onReset}
            className="inline-flex items-center gap-1.5 rounded-lg border border-slate-200 bg-slate-50 px-3 py-1.5 text-xs font-medium text-slate-700 transition hover:bg-slate-100"
          >
            <RotateCcw className="h-3.5 w-3.5" />
            Reset
          </button>
        ) : null}
      </div>
    </div>
  );
}
