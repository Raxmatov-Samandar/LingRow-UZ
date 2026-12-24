import type { Usage } from '@/lib/plan'

/** "Used today / allowed today" with a bar. */
export function UsageMeter({ label, usage }: { label: string; usage: Usage }) {
  const part = Math.min(1, usage.used / Math.max(1, usage.limit))
  return (
    <div>
      <p className="flex justify-between gap-3 text-sm text-slate-200"><span className="min-w-0">{label}</span><b className="shrink-0 tabular-nums text-white">{usage.used} / {usage.limit}</b></p>
      <div role="progressbar" aria-label={label} aria-valuemin={0} aria-valuemax={usage.limit} aria-valuenow={usage.used} className="mt-1.5 h-2 overflow-hidden rounded-full bg-white/10">
        <div className={`h-full rounded-full ${part >= 1 ? 'bg-amber-300' : 'bg-cosmic-mint'}`} style={{ width: `${part * 100}%` }} />
      </div>
    </div>
  )
}
