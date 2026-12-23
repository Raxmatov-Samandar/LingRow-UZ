// Ball kalkulyatori, 2027-yil sanalari va format jadvali: ochiq sahifada ham, ichkarida ham.
import { useState } from 'react'
import { useTranslation } from 'react-i18next'
import { ExternalLink } from 'lucide-react'
import { FEE, SESSIONS, type Session } from '@/data/multilevel'
import { getLang } from '@/i18n'
import { cn } from '@/lib/cn'
import { levelOf, NEEDED, SKILLS, TARGETS, type Skill } from '@/lib/multilevel'
import { today } from '@/store/multilevel'

export const SKILL_NAME: Record<Skill, string> = { listening: 'Listening', reading: 'Reading', writing: 'Writing', speaking: 'Speaking' }
// Chrome'da o'zbekcha oy nomlari yo'q ("M01" chiqadi).
const UZ_MONTHS = ['yanvar', 'fevral', 'mart', 'aprel', 'may', 'iyun', 'iyul', 'avgust', 'sentabr', 'oktabr', 'noyabr', 'dekabr']
export const day = (iso: string) => (getLang() === 'uz' ? `${Number(iso.slice(8))}-${UZ_MONTHS[Number(iso.slice(5, 7)) - 1]}`
  : new Intl.DateTimeFormat(getLang() === 'ru' ? 'ru-RU' : 'en-GB', { day: 'numeric', month: 'long' }).format(new Date(`${iso}T12:00:00`)))
export const daysTo = (iso: string) => Math.round((Date.parse(`${iso}T12:00:00`) - Date.parse(`${today()}T12:00:00`)) / 86_400_000)
export const sessionState = (s: Session): 'soon' | 'open' | 'closed' => (daysTo(s.register[1]) < 0 ? 'closed' : daysTo(s.register[0]) > 0 ? 'soon' : 'open')
/** Hali imtihoni boshlanmagan sessiyalar. */
export const comingSessions = () => SESSIONS.filter(s => daysTo(s.exam[0]) > 0)

export function ScoreCalc({ start = [44, 40, 34, 38], wide }: { start?: number[]; wide?: boolean }) {
  const { t } = useTranslation()
  const [scores, setScores] = useState(start)
  const total = Math.round(scores.reduce((a, b) => a + b, 0) / 4), level = levelOf(total), next = TARGETS.find(l => NEEDED[l] > total)
  // Yaxlitlash rasmiy qoidada ochiq yozilmagan: keyingi daraja uchun butun ball yetishi hisoblanadi.
  const missing = next ? NEEDED[next] * 4 - scores.reduce((a, b) => a + b, 0) : 0
  return (
    <div className={cn('grid gap-x-10 gap-y-6', wide && 'items-center md:grid-cols-[minmax(0,1.2fr)_minmax(0,1fr)]')} data-testid="score-calc">
      <div className={cn('flex flex-col gap-3', !wide && 'order-last')}>
        {SKILLS.map((s, i) => (
          <label key={s} className="grid grid-cols-[84px_minmax(0,1fr)_34px] items-center gap-3 text-[15px] font-bold text-white">
            {SKILL_NAME[s]}
            <input type="range" min={0} max={75} value={scores[i]} onChange={e => setScores(scores.map((x, k) => (k === i ? Number(e.target.value) : x)))} className="h-8 w-full accent-cosmic-mint" />
            <output className="text-right tabular-nums">{scores[i]}</output>
          </label>
        ))}
      </div>
      <div aria-live="polite">
        <div className="text-[15px] text-slate-300">{t('cert.calcTotal')}</div>
        <div className="mt-1 text-6xl font-extrabold leading-none tracking-tight text-white tabular-nums">{total}<span className={cn('ml-4', level ? 'text-[#ffd166]' : 'text-slate-400')}>{level ?? '—'}</span></div>
        <div className="mt-3 min-h-12 text-[15px] leading-relaxed text-slate-300">
          {!level && `${t('cert.calcNone')} `}{next ? t('cert.calcNext', { level: next, one: Math.max(1, missing), all: Math.max(1, Math.ceil(missing / 4)) }) : t('cert.calcTop')}
        </div>
      </div>
    </div>
  )
}

export function Sessions() {
  const { t } = useTranslation()
  const list = comingSessions()
  return (
    <div>
      {list.length ? (
        <ul className="divide-y divide-white/10">
          {list.map(s => {
            const state = sessionState(s)
            return (
              <li key={s.id} className="flex flex-wrap items-baseline justify-between gap-x-6 gap-y-1 py-3">
                <span className="text-[17px] font-bold text-white">{day(s.exam[0])} – {day(s.exam[1])}</span>
                <span className={cn('text-[15px]', state === 'open' ? 'font-semibold text-cosmic-mint' : 'text-slate-300')}>
                  {t(`cert.reg.${state}`, { a: day(s.register[0]), b: day(s.register[1]) })}
                </span>
              </li>
            )
          })}
        </ul>
      ) : <p className="text-[15px] text-slate-300">{t('cert.noSessions')}</p>}
      <p className="mt-3 text-[15px] leading-relaxed text-slate-300">{t('cert.fee', { sum: FEE })}</p>
      <a href="https://my.gov.uz" target="_blank" rel="noreferrer" className="mt-3 inline-flex items-center gap-1.5 font-bold text-cosmic-mint underline underline-offset-4">my.gov.uz <ExternalLink aria-hidden className="h-4 w-4" /></a>
    </div>
  )
}

const FORMAT: [Skill, number, number, number][] = [['listening', 45, 6, 35], ['reading', 60, 5, 35], ['writing', 60, 3, 3], ['speaking', 15, 4, 8]]
export function FormatTable() {
  const { t } = useTranslation()
  return (
    <dl className="divide-y divide-white/10">
      {FORMAT.map(([s, min, parts, n]) => (
        <div key={s} className="grid gap-x-6 gap-y-1 py-3.5 sm:grid-cols-[120px_minmax(0,1fr)]">
          <dt className="text-[17px] font-bold text-white">{SKILL_NAME[s]}</dt>
          <dd className="text-[15px] leading-relaxed text-slate-300"><b className="font-bold text-white">{t(`cert.formatLine.${s === 'writing' ? 'writing' : 'other'}`, { min, parts, n })}</b> {t(`cert.format.${s}`)}</dd>
        </div>
      ))}
    </dl>
  )
}
