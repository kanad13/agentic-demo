import type { ReactNode } from 'react';
import { TONE_STYLES, type Tone } from '../../styles/tokens';

export interface BadgeProps {
  children: ReactNode;
  tone?: Tone;
  className?: string;
}

export function Badge({ children, tone = 'neutral', className = '' }: BadgeProps) {
  return (
    <span
      className={`inline-flex items-center gap-1 whitespace-nowrap rounded-full border px-2.5 py-0.5 text-xs font-medium ${TONE_STYLES[tone].badge} ${className}`}
    >
      {children}
    </span>
  );
}
