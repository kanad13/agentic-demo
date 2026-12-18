/**
 * Semantic design tokens shared across all Northstar Commerce dashboards.
 * Importing from this module guarantees consistent color language across
 * parallel frontend worktrees.
 */

export type Tone = 'neutral' | 'primary' | 'success' | 'warning' | 'danger';

export const CHART_COLORS = {
  primary: '#2563eb',
  success: '#059669',
  warning: '#d97706',
  danger: '#dc2626',
  neutral: '#475569',
  grid: '#e2e8f0',
  axisText: '#64748b',
} as const;

export const SERIES_PALETTE = [
  '#2563eb', // Blue 600
  '#0891b2', // Cyan 600
  '#059669', // Emerald 600
  '#d97706', // Amber 600
  '#7c3aed', // Violet 600
] as const;

export const TONE_STYLES: Record<
  Tone,
  { badge: string; accentBorder: string; iconBg: string; iconText: string }
> = {
  neutral: {
    badge: 'bg-slate-100 text-slate-700 border-slate-200',
    accentBorder: 'border-t-slate-400',
    iconBg: 'bg-slate-100',
    iconText: 'text-slate-600',
  },
  primary: {
    badge: 'bg-blue-50 text-blue-700 border-blue-200',
    accentBorder: 'border-t-blue-600',
    iconBg: 'bg-blue-50',
    iconText: 'text-blue-600',
  },
  success: {
    badge: 'bg-emerald-50 text-emerald-700 border-emerald-200',
    accentBorder: 'border-t-emerald-600',
    iconBg: 'bg-emerald-50',
    iconText: 'text-emerald-600',
  },
  warning: {
    badge: 'bg-amber-50 text-amber-800 border-amber-200',
    accentBorder: 'border-t-amber-500',
    iconBg: 'bg-amber-50',
    iconText: 'text-amber-600',
  },
  danger: {
    badge: 'bg-rose-50 text-rose-700 border-rose-200',
    accentBorder: 'border-t-rose-600',
    iconBg: 'bg-rose-50',
    iconText: 'text-rose-600',
  },
};
