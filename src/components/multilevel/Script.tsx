// Tekshirilgandan keyin: audio matni, har bo'lagini sekinroq qayta tinglash mumkin.
import { useTranslation } from 'react-i18next'
import { Play } from 'lucide-react'
import type { Line } from '@/data/multilevel/types'

export function Script({ segments, open, play }: { segments: { items: number[]; lines: Line[] }[]; open?: boolean; play: (lines: Line[], at: number) => void }) {
  const { t } = useTranslation()
  return (
    <details className="mt-5 rounded-xl border border-slate-300 bg-white/60 p-4" open={open}>
      <summary className="cursor-pointer font-bold text-slate-900">{t('cert.script')}</summary>
      <div lang="en" className="mt-3 flex flex-col gap-4 text-[15px] leading-relaxed text-slate-800">
        {segments.map((s, i) => (
          <div key={i} className="flex gap-3">
            <button type="button" onClick={() => play(s.lines, i)} aria-label={t('cert.replay', { n: s.items.join(', ') })} className="grid h-9 w-9 shrink-0 place-items-center rounded-lg bg-blue-600 text-white hover:bg-blue-700"><Play aria-hidden className="h-3.5 w-3.5" fill="currentColor" /></button>
            <div className="min-w-0"><b className="text-[13px] text-slate-500">{s.items.length > 1 ? `${s.items[0]}–${s.items[s.items.length - 1]}` : s.items[0]}</b>{s.lines.map((l, k) => <p key={k} className="mt-0.5">{l.t}</p>)}</div>
          </div>
        ))}
      </div>
    </details>
  )
}
