import { Database, Layers, ShieldCheck, TrendingUp } from 'lucide-react';
import { ChartCard, DashboardShell, KpiCard } from './components/ui';

export default function App() {
  return (
    <DashboardShell
      title="Workspace Shell Ready"
      subtitle="Awaiting Data Engineering pipeline output and parallel Frontend dashboard builds."
      branchName="main"
      statusLabel="Baseline Shell"
      statusTone="neutral"
    >
      <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
        <KpiCard
          label="Data Pipeline"
          value="Pending"
          sublabel="Run pipeline/clean_data.py"
          tone="neutral"
          icon={<Database className="h-4 w-4" />}
        />
        <KpiCard
          label="Quality View"
          value="feat/ui-quality"
          sublabel="FE-1 worktree target"
          tone="warning"
          icon={<ShieldCheck className="h-4 w-4" />}
        />
        <KpiCard
          label="Executive View"
          value="feat/ui-executive"
          sublabel="FE-2 worktree target"
          tone="primary"
          icon={<TrendingUp className="h-4 w-4" />}
        />
        <KpiCard
          label="Operations View"
          value="feat/ui-operations"
          sublabel="FE-3 worktree target"
          tone="success"
          icon={<Layers className="h-4 w-4" />}
        />
      </div>
      <ChartCard
        title="Baseline Shell Verification"
        subtitle="Shared UI kit, Tailwind styles, and Recharts dependencies are pre-installed."
      >
        <p className="text-sm text-slate-600">
          Replace this baseline view inside each isolated Git worktree using the shared components
          in <code>src/components/ui/</code> and the Data Engineering contract in{' '}
          <code>src/types/dataContract.ts</code>.
        </p>
      </ChartCard>
    </DashboardShell>
  );
}
