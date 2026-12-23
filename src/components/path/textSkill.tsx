// Reading va Listening uchun moslashuv: matndagi notanish so'zlar, savol turlari bo'yicha zaif joy, band prognozi.
import { useState } from 'react'
import { useQuery } from '@tanstack/react-query'
import { useTranslation } from 'react-i18next'
import { ArrowRight, BookOpen, Check, Headphones, Plus } from 'lucide-react'
import { ruFor } from '@/data/vocabulary/ru'
import { getLang } from '@/i18n'
import { historyNow, remember } from '@/lib/adaptive'
import { cn } from '@/lib/cn'
import type { IeltsPart } from '@/lib/ieltsBand'
import { useDoneShare, useHistory } from '@/lib/path/useLearner'
import { bandForecast, typeRows, type TextType } from '@/lib/textSkill'
import { textWords } from '@/lib/textWords'
import { useAuth } from '@/store/auth'

type Tone = 'dark' | 'paper'

/** Matndagi notanish so'zlar tarjimasi bilan; bitta tugma bilan takrorlashga qo'shiladi. */
export function NewWords({ id, text, title, tone = 'dark', max = 8 }: { id: string; text: string; title: string; tone?: Tone; max?: number }) {
  const { t } = useTranslation()
  const level = useAuth(s => s.onboarding.level), share = useDoneShare()
  const { data } = useQuery({ queryKey: ['text-words', id, level], queryFn: () => textWords(text, level, share, historyNow()), staleTime: Infinity })
  const [added, setAdded] = useState(false)
  const words = data?.unknown.slice(0, max) ?? [], paper = tone === 'paper'
  if (!words.length) return null
  const meaning = (en: string, uz: string) => (getLang() === 'ru' && ruFor(en)) || uz
  return (
    <section lang={getLang()} data-testid="new-words" className={cn('rounded-xl border p-3.5', paper ? 'border-slate-300 bg-white/70' : 'border-white/12 bg-white/[0.04]')}>
      <p className={cn('flex flex-wrap items-baseline justify-between gap-x-3 text-[13px] font-bold', paper ? 'text-slate-900' : 'text-white')}>
        {title}
        <span className={cn('text-xs font-normal', paper ? 'text-slate-600' : 'text-slate-400')}>{t('practice.familiar', { n: Math.round(data!.coverage * 100) })}</span>
      </p>
      <ul className="mt-2 flex flex-wrap gap-1.5">
        {words.map(w => (
          <li key={w.en} className={cn('rounded-lg px-2.5 py-1 text-[12.5px]', paper ? 'bg-slate-900/[0.06] text-slate-700' : 'bg-white/[0.07] text-slate-300')}>
            <b lang="en" className={paper ? 'text-slate-900' : 'text-white'}>{w.en}</b> — {meaning(w.en, w.uz)}
          </li>
        ))}
      </ul>
      {/* Bilmagan so'z sifatida qo'shiladi: birinchi takror ertaga. */}
      <button type="button" disabled={added} onClick={() => { remember(Object.fromEntries(words.map(w => [w.en, false]))); setAdded(true) }}
        className={cn('mt-3 inline-flex items-center gap-1.5 rounded-lg border px-3 py-1.5 text-xs font-bold transition active:scale-[0.97] disabled:opacity-70',
          paper ? 'border-slate-400 text-slate-800 hover:bg-slate-900/[0.05]' : 'border-white/15 text-slate-100 hover:bg-white/10')}>
        {added ? <Check aria-hidden className="h-3.5 w-3.5" /> : <Plus aria-hidden className="h-3.5 w-3.5" />}
        {added ? t('practice.text.added') : t('practice.addWords', { n: words.length })}
      </button>
    </section>
  )
}

export interface TypeResult { type: TextType; right: number; total: number }
/** IELTS testidan keyin: savol turlari bo'yicha natija, zaif turga maslahat va shu tur ko'p bo'lgan keyingi bo'lim. */
export function TypeReview({ part, module, results, next }: {
  part: IeltsPart; module: 'AC' | 'GT'; results: TypeResult[]
  next: (type: TextType) => { label: string; count: number; go: () => void } | null
}) {
  const { t } = useTranslation()
  const history = useHistory(), weak = typeRows(history, part, module).find(r => r.weak), forecast = bandForecast(history, part, module)
  const go = weak ? next(weak.type) : null
  if (!results.length) return null
  return (
    <section lang={getLang()} data-testid="type-review" className="rounded-2xl border border-slate-300 bg-white/70 p-4 text-[13px] text-slate-800">
      <h3 className="text-sm font-bold text-slate-900">{t('practice.text.byType')}</h3>
      <ul className="mt-2 flex flex-col gap-1.5">
        {results.map(r => (
          <li key={r.type} className="flex items-baseline justify-between gap-3">
            <span className={cn(weak?.type === r.type && 'font-bold text-rose-700')}>{t(`practice.text.type.${r.type}`)}</span>
            <span className="shrink-0 font-bold tabular-nums text-slate-900">{r.right}/{r.total}</span>
          </li>
        ))}
      </ul>
      {forecast.reliable && <p className="mt-3 border-t border-slate-300 pt-3">{t('practice.text.range', { a: forecast.low.toFixed(1), b: forecast.high.toFixed(1) })}</p>}
      {weak && (
        <div className="mt-3 border-t border-slate-300 pt-3">
          <p><b className="text-slate-900">{t('practice.text.weakType', { type: t(`practice.text.type.${weak.type}`) })}</b> {t(`practice.text.tip.${weak.type}`)}</p>
          {go && (
            <button type="button" onClick={go.go} className="mt-3 inline-flex items-center gap-1.5 rounded-lg bg-blue-600 px-3.5 py-2 text-xs font-bold text-white transition hover:bg-blue-700 active:scale-[0.97]">
              {t('practice.text.trainType', { label: go.label, n: go.count })} <ArrowRight aria-hidden className="h-3.5 w-3.5" />
            </button>
          )}
        </div>
      )}
    </section>
  )
}

/** IELTS bosqichi sahifasida: Reading va Listening bo'yicha band prognozi. */
export function IeltsForecast() {
  const { t } = useTranslation()
  const history = useHistory(), level = useAuth(s => s.onboarding.level), target = useAuth(s => s.onboarding.bandTarget)
  return (
    <div className="grid shrink-0 gap-3 sm:grid-cols-2" data-testid="ielts-forecast">
      {(['reading', 'listening'] as const).map(part => {
        const f = bandForecast(history, part, 'AC', level), weak = typeRows(history, part).find(r => r.weak), Icon = part === 'reading' ? BookOpen : Headphones
        return (
          <section key={part} className="glass-panel p-4">
            <p className="flex items-center justify-between gap-3">
              <span className="flex items-center gap-2 text-sm font-bold text-white"><Icon aria-hidden className="h-4 w-4 text-cosmic-mint" />{part === 'reading' ? 'Reading' : 'Listening'}</span>
              {f.reliable && <span className={cn('text-xl font-extrabold tabular-nums', !target || f.band >= target ? 'text-cosmic-mint' : 'text-amber-300')}>{f.low === f.high ? f.low.toFixed(1) : `${f.low.toFixed(1)}–${f.high.toFixed(1)}`}</span>}
            </p>
            <p className="mt-1.5 text-[13px] leading-relaxed text-slate-300">
              {!f.reliable ? t('practice.text.needTest')
                : weak ? <><b className="text-slate-100">{t('practice.text.weakType', { type: t(`practice.text.type.${weak.type}`) })}</b> {t(`practice.text.tip.${weak.type}`)}</>
                : target ? t('practice.text.goal', { n: target.toFixed(1) }) : t('practice.text.even')}
            </p>
          </section>
        )
      })}
    </div>
  )
}
