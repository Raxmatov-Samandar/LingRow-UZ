// Listening / Reading qismi: matn, xarita yoki variantlar ro'yxati chapda, savollar o'ngda. Mashqda ham, sinovda ham shu.
import { Fragment } from 'react'
import { useTranslation } from 'react-i18next'
import type { MapData } from '@/data/multilevel/types'
import { cn } from '@/lib/cn'
import { isRight, nearMiss, type ReadyItem, type ReadyPart } from '@/lib/multilevel'

interface Props {
  part: ReadyPart
  answers: Record<number, string>
  onAnswer: (n: number, value: string) => void
  checked?: boolean
  /** Faqat shu savollar (xatolar ustida ishlash); qolganlarining javobi ko'rsatib qo'yiladi. */
  only?: number[]
  /** Hozir o'qilayotgan audio bo'lagidagi savollar. */
  live?: number[]
}
const TFN = [['T', 'True'], ['F', 'False'], ['N', 'Not given']] as const
const isTfn = (i: ReadyItem, part: ReadyPart) => !part.bank && !i.o && /^[TFN]$/.test(i.a[0])

export function ObjectiveView({ part, answers, onAnswer, checked, only, live }: Props) {
  const inNotes = new Set([...(part.notes ?? '').matchAll(/\{(\d+)\}/g)].map(m => Number(m[1])))
  const items = part.items.filter(i => !only || only.includes(i.n)), wide = !!(part.text || part.map)
  const shared = { answers, onAnswer, checked }
  const notes = part.notes && <Notes part={part} only={only} {...shared} />
  const bank = part.bank && !part.map && (
    <ol className="rounded-xl border border-slate-300 bg-white/60 p-3.5 text-[14.5px] leading-relaxed text-slate-800">
      {part.bank.map(b => <li key={b.k} className={cn('flex gap-2.5 py-0.5', !checked && Object.values(answers).includes(b.k) && 'text-slate-500')}><b className="w-4 shrink-0">{b.k}</b>{b.t}</li>)}
    </ol>
  )
  // E'lon va xatboshilar: javob matnning o'zida tanlanadi, variantlar yonida turadi.
  if (part.bank && part.text?.some(p => p.label)) return (
    <div lang="en" className="grid gap-5 lg:grid-cols-[minmax(0,1.25fr)_minmax(0,1fr)]">
      <div className="flex min-w-0 flex-col gap-3">
        {part.title && <h2 className="text-xl font-extrabold text-slate-900">{part.title}</h2>}
        {part.text.map(p => { const i = items.find(x => x.n === Number(p.label)); return i && <Question key={i.n} item={{ ...i, q: p.t }} part={part} {...shared} /> })}
      </div>
      <div className="order-first min-w-0 lg:order-none"><div className="lg:sticky lg:top-20">{bank}</div></div>
    </div>
  )
  return (
    <div lang="en" className={cn('grid gap-5', wide && 'lg:grid-cols-[minmax(0,1.05fr)_minmax(0,1fr)]')}>
      {wide && (
        <div className={cn('min-w-0 text-[15.5px] leading-[1.7] text-slate-800', part.map && 'lg:sticky lg:top-4 lg:self-start')}>
          {part.title && <h2 className="mb-3 text-xl font-extrabold text-slate-900">{part.title}</h2>}
          {part.map && <TownMap map={part.map} />}
          {part.text?.map((p, i) => <p key={i} className="mb-3.5"><sup className="mr-1 font-bold text-slate-500">{i + 1}</sup>{p.t}</p>)}
        </div>
      )}
      <div className="flex min-w-0 flex-col gap-3">
        {!wide && part.title && <h2 className="text-xl font-extrabold text-slate-900">{part.title}</h2>}
        {bank}
        {notes}
        {items.map(i => (inNotes.has(i.n) ? (checked && <Explain key={i.n} item={i} given={answers[i.n]} framed />) : <Question key={i.n} item={i} part={part} live={live?.includes(i.n)} {...shared} />))}
      </div>
    </div>
  )
}

function Question({ item: i, part, answers, onAnswer, checked, live }: { item: ReadyItem; part: ReadyPart; live?: boolean } & Pick<Props, 'answers' | 'onAnswer' | 'checked'>) {
  const { t } = useTranslation()
  const value = answers[i.n], right = checked && isRight(i, value)
  const letters = part.map ? part.map.marks.map(m => m[0]) : part.bank?.map(b => b.k)
  const chips: readonly (readonly [string, string])[] | undefined = isTfn(i, part) ? TFN : letters?.map(k => [k, k] as const)
  const [before, after] = i.q.split('___')
  const tone = (key: string) => (checked && i.a.includes(key) ? 'border-emerald-700 bg-emerald-600 text-white'
    : value === key ? (checked ? 'border-rose-600 bg-rose-500 text-white' : 'border-blue-700 bg-blue-600 text-white') : 'border-slate-300 bg-white text-slate-800 enabled:hover:bg-slate-100')
  return (
    <fieldset data-testid="question" className={cn('min-w-0 rounded-xl border p-3.5 transition', !checked ? (live ? 'border-blue-600 bg-white/90' : 'border-slate-300 bg-white/60') : right ? 'border-emerald-500/60 bg-emerald-500/10' : 'border-rose-500/60 bg-rose-500/10')}>
      <legend className="sr-only">{t('path.answerN', { n: i.n })}</legend>
      <div className={cn(i.q && 'mb-2.5', 'text-[15px] leading-7 text-slate-800', !i.q && 'float-left mr-3 leading-10')}>
        <b className="mr-2 text-slate-900">{i.n}.</b>
        {after === undefined ? i.q : <>{before}<Gap n={i.n} value={value} onAnswer={onAnswer} checked={checked} right={right} />{after}</>}
      </div>
      {i.o ? (
        <div className="grid gap-1.5">
          {i.o.map(o => <button key={o} type="button" disabled={checked} aria-pressed={value === o} onClick={() => onAnswer(i.n, o)} className={cn('min-h-10 rounded-lg border px-3 py-2 text-left text-[14.5px] transition disabled:cursor-default', tone(o))}>{o}</button>)}
        </div>
      ) : chips && (
        <>
          {/* Telefonda variantlar ro'yxati uzoqda qoladi — tanlov to'liq matni bilan. */}
          {part.bank && !part.map && !checked && (
            <select value={value ?? ''} onChange={e => onAnswer(i.n, e.target.value)} aria-label={t('path.answerN', { n: i.n })} className="h-11 w-full rounded-lg border border-slate-400 bg-white px-3 text-[15px] text-slate-900 outline-none focus:border-blue-600 lg:hidden">
              <option value="">{t('cert.choose')}</option>
              {part.bank.map(b => <option key={b.k} value={b.k}>{b.k}. {b.t}</option>)}
            </select>
          )}
          <div className={cn('flex flex-wrap gap-1.5', part.bank && !part.map && !checked && 'hidden lg:flex')}>
            {chips.map(([k, label]) => <button key={k} type="button" disabled={checked} aria-pressed={value === k} onClick={() => onAnswer(i.n, k)} className={cn('rounded-lg border text-sm font-bold transition disabled:cursor-default', label.length > 1 ? 'h-10 px-3.5' : chips.length > 8 ? 'h-9 w-9' : 'h-10 w-10', tone(k))}>{label}</button>)}
          </div>
        </>
      )}
      {checked && <Explain item={i} given={value} />}
    </fieldset>
  )
}

const Gap = ({ n, value, onAnswer, checked, right }: { n: number; value?: string; onAnswer: Props['onAnswer']; checked?: boolean; right?: boolean }) => {
  const { t } = useTranslation()
  return <input className={cn('mx-1.5 h-9 w-36 rounded-md border bg-white px-2.5 text-[15px] font-semibold text-slate-900 outline-none focus:border-blue-600 focus:ring-2 focus:ring-blue-600/25', !checked ? 'border-slate-400' : right ? 'border-emerald-600' : 'border-rose-500')}
    disabled={checked} value={value ?? ''} onChange={e => onAnswer(n, e.target.value)} aria-label={t('path.answerN', { n })} maxLength={40} autoComplete="off" autoCapitalize="off" autoCorrect="off" spellCheck={false} />
}

/** Konspekt: bo'sh joylar matn ichida. */
function Notes({ part, answers, onAnswer, checked, only }: { part: ReadyPart } & Pick<Props, 'answers' | 'onAnswer' | 'checked' | 'only'>) {
  const byN = new Map(part.items.map(i => [i.n, i]))
  return (
    <div className="rounded-xl border border-slate-300 bg-white/60 p-4 text-[15.5px] leading-[2.3] text-slate-800">
      {part.notes!.split('\n').map((p, k) => (
        <p key={k} className={cn(k > 0 && 'mt-2')}>
          {p.split(/\{(\d+)\}/).map((s, j) => {
            if (j % 2 === 0) return <Fragment key={j}>{s}</Fragment>
            const i = byN.get(Number(s))!
            return only && !only.includes(i.n) ? <b key={j}>{i.a[0]}</b>
              : <span key={j} className="whitespace-nowrap"><b className="text-[13px] text-slate-500">{i.n}</b><Gap n={i.n} value={answers[i.n]} onAnswer={onAnswer} checked={checked} right={checked && isRight(i, answers[i.n])} /></span>
          })}
        </p>
      ))}
    </div>
  )
}

function Explain({ item: i, given, framed }: { item: ReadyItem; given?: string; framed?: boolean }) {
  const { t } = useTranslation()
  const right = isRight(i, given), typed = !i.o && !/^[A-Z]$/.test(i.a[0])
  return (
    <p className={cn('text-[13.5px] leading-relaxed text-slate-700', framed ? cn('rounded-xl border p-3', right ? 'border-emerald-500/60 bg-emerald-500/10' : 'border-rose-500/60 bg-rose-500/10') : 'clear-both pt-2')}>
      {framed && <b className="mr-1.5 text-slate-900">{i.n}.</b>}
      {typed && <b className="mr-1.5 text-emerald-800">{i.a[0]}</b>}
      {!right && typed && given && nearMiss(given, i.a) && <b className="mr-1.5 text-rose-700">{t('cert.nearMiss')}</b>}
      <span lang="uz">{i.why}</span>
    </p>
  )
}

function TownMap({ map }: { map: MapData }) {
  const { t } = useTranslation()
  return (
    <svg viewBox="0 0 400 290" role="img" aria-label={t('cert.map')} className="mb-3 block w-full rounded-xl border border-slate-300 bg-[#e6efd9]">
      {map.roads.map(([x, y, w, h], i) => <rect key={i} x={x} y={y} width={w} height={h} fill="#fff" />)}
      {map.lake && <ellipse cx={map.lake[0]} cy={map.lake[1]} rx={map.lake[2]} ry={map.lake[3]} fill="#a9d3ee" />}
      {map.marks.map(([k, x, y]) => <g key={k}><rect x={x - 15} y={y - 13} width={30} height={26} rx={5} fill="#fdf6e3" stroke="#7c6f57" /><text x={x} y={y + 5.5} textAnchor="middle" fontSize={16} fontWeight={800} fill="#1e293b">{k}</text></g>)}
      {map.names.map(([s, x, y]) => <text key={s} x={x} y={y} textAnchor="middle" fontSize={12.5} fontWeight={700} fill="#334155" stroke="#ffffffcc" strokeWidth={3} paintOrder="stroke">{s}</text>)}
    </svg>
  )
}
