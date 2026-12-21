// Bittalab beriladigan test: javob tanlangach darhol to'g'ri javob va izoh chiqadi.
import { useState } from 'react'
import { Link } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { MathText } from '@/components/ui/MathText'

export interface QuizItem {
  id: string
  q: string
  options: string[]
  correct: number
  note?: string
  /** Savol tili (standart — o'zbekcha). Izoh doim o'zbekcha. */
  lang?: 'uz' | 'en'
  /** Matnda $formula$ bor. */
  math?: boolean
  /** Xato javobda ko'rsatiladigan dars. */
  link?: string
}

/** `onFinish` ga har savolning to'g'ri-noto'g'riligi beriladi. */
export function QuizRunner<T extends QuizItem>({ items, label, onFinish }: {
  items: T[]
  label?: (item: T) => string
  onFinish: (right: boolean[]) => void
}) {
  const { t } = useTranslation()
  const [right, setRight] = useState<boolean[]>([])
  const [picked, setPicked] = useState<number | null>(null)
  const idx = picked === null ? right.length : right.length - 1
  const cur = items[idx]
  const last = idx + 1 >= items.length
  const text = (s: string) => (cur.math ? <MathText>{s}</MathText> : s)

  const choose = (i: number) => {
    if (picked !== null) return
    setPicked(i)
    setRight([...right, i === cur.correct])
  }
  const next = () => {
    if (last) onFinish(right)
    else setPicked(null)
  }

  return (
    <div className="glass-panel w-full max-w-2xl p-6">
      <div className="flex items-center justify-between gap-3 text-xs text-slate-400">
        <span>{t('dtm.history.test.progress', { n: idx + 1, total: items.length })}</span>
        {label && <span className="rounded-full border border-cosmic-mint/30 bg-cosmic-mint/15 px-2.5 py-0.5 font-bold text-cosmic-mint">{label(cur)}</span>}
        <span>{t('dtm.history.test.score', { n: right.filter(Boolean).length })}</span>
      </div>
      <div className="mt-2 h-1.5 rounded-full bg-white/8 overflow-hidden">
        <div className="h-full bg-gradient-to-r from-cosmic-mint to-cosmic-sky transition-all"
             style={{ width: `${(right.length / items.length) * 100}%` }} />
      </div>
      <h2 lang={cur.lang ?? 'uz'} className={`mt-5 text-lg font-bold text-white ${cur.math ? 'leading-10' : 'leading-snug'}`}>{text(cur.q)}</h2>
      <div lang={cur.lang ?? 'uz'} className="mt-4 flex flex-col gap-2.5">
        {cur.options.map((o, i) => {
          const state = picked === null ? 'border-white/12 bg-white/[0.04] hover:bg-white/[0.08]'
            : i === cur.correct ? 'border-emerald-400 bg-emerald-500/25'
            : i === picked ? 'border-rose-400 bg-rose-500/25' : 'border-white/12 bg-white/[0.04] opacity-50'
          return (
            <button key={i} onClick={() => choose(i)} disabled={picked !== null}
                    className={`text-left rounded-xl border px-4 py-3 text-sm text-white transition active:scale-[0.99] ${state}`}>
              <span className="mr-2 font-bold text-slate-400">{'ABCD'[i]})</span>{text(o)}
            </button>
          )
        })}
      </div>
      {picked !== null && (
        <div className="mt-4 flex flex-col gap-3">
          <p aria-live="polite" className={`text-sm font-bold ${picked === cur.correct ? 'text-emerald-300' : 'text-rose-300'}`}>
            {picked === cur.correct ? t('dtm.history.test.correct')
              : <>{t('dtm.history.test.wrong', { a: '' })}{text(cur.options[cur.correct])}</>}
          </p>
          {cur.note && <p lang="uz" className={`text-slate-300 ${cur.math ? 'text-sm leading-10' : 'text-[12.5px] leading-relaxed'}`}>{text(cur.note)}</p>}
          <div className="flex items-center justify-end gap-4">
            {cur.link && picked !== cur.correct && (
              <Link to={cur.link} target="_blank" className="text-xs text-cosmic-sky hover:text-white">{t('dtm.daily.lesson')}</Link>
            )}
            <button onClick={next} className="btn-mint">
              {last ? t('dtm.history.test.finish') : t('dtm.history.test.next')}
            </button>
          </div>
        </div>
      )}
    </div>
  )
}
