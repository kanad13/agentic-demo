import { useEffect, useState } from 'react';

/**
 * Fetch a cleaned JSON artifact emitted by the DE pipeline under `web/public/data/`.
 * Appends a no-cache header so reloads reflect fresh pipeline outputs immediately.
 */
export async function loadJsonData<T>(filename: string): Promise<T> {
  const normalized = filename.replace(/^\/+/, '');
  const url = normalized.startsWith('data/') ? `/${normalized}` : `/data/${normalized}`;
  const res = await fetch(url, { cache: 'no-store' });
  if (!res.ok) {
    throw new Error(`Failed to load ${url} (HTTP ${res.status})`);
  }
  return (await res.json()) as T;
}

export interface AsyncDataState<T> {
  data: T | null;
  loading: boolean;
  error: string | null;
}

/**
 * Convenience React hook for fetching one or more pipeline JSON files in parallel.
 */
export function useDashboardData<T>(loader: () => Promise<T>, deps: readonly unknown[] = []): AsyncDataState<T> {
  const [state, setState] = useState<AsyncDataState<T>>({
    data: null,
    loading: true,
    error: null,
  });

  useEffect(() => {
    let active = true;
    setState({ data: null, loading: true, error: null });
    loader()
      .then((data) => {
        if (active) {
          setState({ data, loading: false, error: null });
        }
      })
      .catch((err: unknown) => {
        if (active) {
          const message = err instanceof Error ? err.message : 'Unknown data loading error';
          setState({ data: null, loading: false, error: message });
        }
      });
    return () => {
      active = false;
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, deps);

  return state;
}
