import { AlertTriangle, Loader2 } from 'lucide-react';

export function LoadingState({ message = 'Loading cleaned analytics data...' }: { message?: string }) {
  return (
    <div className="flex flex-col items-center justify-center gap-3 rounded-xl border border-slate-200 bg-white py-16 text-slate-500 shadow-xs">
      <Loader2 className="h-6 w-6 animate-spin text-blue-600" />
      <p className="text-sm font-medium">{message}</p>
    </div>
  );
}

export function ErrorState({ message }: { message: string }) {
  return (
    <div className="flex items-start gap-3 rounded-xl border border-rose-200 bg-rose-50 p-5 text-rose-800">
      <AlertTriangle className="mt-0.5 h-5 w-5 shrink-0 text-rose-600" />
      <div>
        <h2 className="text-sm font-semibold">Unable to load dashboard dataset</h2>
        <p className="mt-1 text-sm text-rose-700">{message}</p>
        <p className="mt-2 text-xs text-rose-600">
          Confirm the Data Engineering pipeline generated JSON outputs in <code>web/public/data/</code>.
        </p>
      </div>
    </div>
  );
}
