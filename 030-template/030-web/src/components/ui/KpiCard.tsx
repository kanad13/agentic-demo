import type { ReactNode } from 'react';
import { TONE_STYLES, type Tone } from '../../styles/tokens';

export interface KpiCardProps {
  label: string;
  value: string;
  sublabel?: string;
  tone?: Tone;
  icon?: ReactNode;
}

export function KpiCard({ label, value, sublabel, tone = 'neutral', icon }: KpiCardProps) {
  const style = TONE_STYLES[tone];
  return (
    <div
      className={`rounded-xl border border-slate-200 border-t-2 ${style.accentBorder} bg-white p-5 shadow-xs`}
    >
      <div className="flex items-start justify-between gap-3">
        <p className="text-xs font-medium tracking-wide text-slate-500 uppercase">{label}</p>
        {icon ? (
          <div
            className={`flex h-8 w-8 shrink-0 items-center justify-center rounded-lg ${style.iconBg} ${style.iconText}`}
          >
            {icon}
          </div>
        ) : null}
      </div>
      <p className="mt-2 text-2xl font-semibold tracking-tight text-slate-900 tabular-nums">
        {value}
      </p>
      {sublabel ? <p className="mt-1 text-xs text-slate-500 tabular-nums">{sublabel}</p> : null}
    </div>
  );
}
