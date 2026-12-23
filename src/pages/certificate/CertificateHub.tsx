// O'quvchining sahifasi: hozir topshirsa qancha oladi, bugun nima qilsa ko'proq ball qo'shiladi, qismlar va sinov imtihoni.
import { Link } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import type { TFunction } from 'i18next'
import { ArrowRight, Check } from 'lucide-react'
import { AppShell } from '@/components/layout/AppShell'
import { Cosmos } from '@/components/layout/Cosmos'
import { Topbar } from '@/components/layout/Topbar'
import { comingSessions, day, daysTo, FormatTable, ScoreCalc, sessionState, Sessions, SKILL_NAME } from '@/components/multilevel/facts'
import { ScoreCurve } from '@/components/multilevel/ScoreCurve'
import { Bar } from '@/components/path/parts'
import { GUIDE, PRACTICE } from '@/data/multilevel'
import type { Tag } from '@/data/multilevel/types'
import { getLang } from '@/i18n'
import { cn } from '@/lib/cn'
import { isObjective, levelOf, NEEDED, partGoal, SKILLS, TARGETS, type Certificate, type PartState, type Task } from '@/lib/multilevel'
import { mockPath, partPath, stepId, taskPath, useCertificate, usePlan } from '@/lib/multilevelHooks'
import { setCert, useCertState } from '@/store/multilevel'
import { useSteps } from '@/store/steps'

const MINUTES = [15, 30, 45, 60]
const num = (n: number, digits = 1) => n.toFixed(digits).replace('.', getLang() === 'en' ? '.' : ',')
export const partName = (id: PartState['id']) => GUIDE[id][getLang()][0]

export function taskText(t: TFunction, task: Task): [title: string, why: string] {
  if (task.kind === 'mistakes') return [t('cert.task.mistakes', { n: task.count }), `${SKILL_NAME[task.group.id[0] === 'l' ? 'listening' : 'reading']}: ${partName(task.group.id)}`]
  if (task.kind === 'words') return [t('cert.task.words', { n: task.count }), t('cert.task.wordsWhy')]
  const name = `${SKILL_NAME[isObjective(task.id) ? (task.id[0] === 'l' ? 'listening' : 'reading') : task.id[0] === 'w' ? 'writing' : 'speaking']}: ${partName(task.id)}`
  return [name, task.kind === 'more' ? t('cert.task.more', { type: t(`practice.text.type.${task.like}`) }) : t('cert.task.gain', { n: num(task.gain) })]
}

export function CertificateHub() {
  const { t } = useTranslation()
  const cert = useCertificate()
  return (
    <>
      <Cosmos />
      <AppShell>
        <Topbar variant="banner" bannerEmoji="🎓" bannerTitle={t('cert.title')} bannerSubtitle={t('cert.sub')} />
        <div className="min-h-0 flex-1 overflow-auto pb-24 lg:pb-6">
          <div className="mx-auto flex w-full max-w-5xl flex-col gap-5">
            <div className="grid gap-5 lg:grid-cols-[minmax(0,1.25fr)_minmax(0,1fr)]">
              <Forecast cert={cert} />
              <Today cert={cert} />
            </div>
            <Parts cert={cert} />
            <div className="grid gap-5 lg:grid-cols-2"><MockCard /><Reasons /></div>
            <section className="glass-panel shrink-0 p-5 sm:p-6">
              <h2 className="text-lg font-bold text-white">{t('cert.datesTitle')}</h2>
              <div className="mt-1"><Sessions /></div>
              <details className="mt-4 border-t border-white/10 pt-4">
                <summary className="w-fit cursor-pointer font-bold text-white">{t('cert.formatTitle')}</summary>
                <p className="mt-3 text-[15px] leading-relaxed text-slate-300">{t('cert.how')}</p>
                <div className="mt-2"><FormatTable /></div>
              </details>
              <details className="mt-4 border-t border-white/10 pt-4">
                <summary className="w-fit cursor-pointer font-bold text-white">{t('cert.calcTitle')}</summary>
                <div className="mt-4 max-w-2xl"><ScoreCalc wide start={cert.skills.map(s => Math.round(s.score))} /></div>
              </details>
              <p className="mt-5 text-[13px] leading-relaxed text-slate-400">{t('cert.limits')} {t('cert.sources')}</p>
            </section>
          </div>
        </div>
      </AppShell>
    </>
  )
}

function Choice<T extends string | number>({ label, options, value, name, onPick }: { label: string; options: readonly T[]; value: T; name: (o: T) => string; onPick: (o: T) => void }) {
  return (
    <div role="group" aria-label={label} className="flex flex-wrap items-center gap-x-3 gap-y-2">
      <span className="text-sm text-slate-300">{label}</span>
      <div className="flex flex-wrap gap-1">
        {options.map(o => (
          <button key={o} type="button" aria-pressed={o === value} onClick={() => onPick(o)}
            className={cn('h-9 min-w-10 rounded-lg px-3 text-sm font-bold transition', o === value ? 'bg-white text-slate-900' : 'bg-white/[0.07] text-slate-200 hover:bg-white/15')}>{name(o)}</button>
        ))}
      </div>
    </div>
  )
}

function Forecast({ cert }: { cert: Certificate }) {
  const { t } = useTranslation()
  const { target, session } = useCertState(), chance = Math.round(cert.chance[target] * 100), level = levelOf(cert.total)
  const sessions = comingSessions(), chosen = sessions.find(s => s.id === session)
  const low = Math.max(0, Math.round(cert.total - 1.28 * cert.sd)), high = Math.min(75, Math.round(cert.total + 1.28 * cert.sd))
  // To'lovdan oldingi maslahat: dalil yetarli bo'lsagina.
  const advice = cert.known < 4 ? 'unknown' : chance >= 70 ? 'go' : chance >= 35 ? 'maybe' : 'wait'
  return (
    <section className="crystal-card shrink-0 p-5 sm:p-7" data-testid="cert-forecast">
      <div className="relative z-10">
        <h2 className="text-2xl font-extrabold leading-tight text-white text-balance sm:text-3xl">{t(cert.known ? 'cert.chance' : 'cert.chanceFirst', { level: target, n: chance })}</h2>
        <p className="mt-2 text-[15px] leading-relaxed text-slate-300">{t(level ? 'cert.nowLevel' : 'cert.nowNone', { a: low, b: high, level, need: NEEDED[target], goal: target })}</p>
        <div className="mt-3"><ScoreCurve mean={cert.total} sd={cert.sd} target={target} /></div>
        <div className="mt-4 flex flex-col gap-3 border-t border-white/10 pt-4">
          <Choice label={t('cert.target')} options={TARGETS} value={target} name={o => o} onPick={o => setCert({ target: o })} />
          {sessions.length > 0 && <Choice label={t('cert.when')} options={['', ...sessions.map(s => s.id)]} value={chosen?.id ?? ''} name={o => { const s = sessions.find(x => x.id === o); return s ? day(s.exam[0]) : t('cert.whenNone') }} onPick={o => setCert({ session: o || null })} />}
        </div>
        <p className="mt-4 text-[15px] leading-relaxed text-slate-200" data-testid="cert-advice">
          {chosen && <b className="text-white">{t('cert.daysLeft', { n: daysTo(chosen.exam[0]) })} </b>}
          {t(`cert.advice.${advice}`, { level: target, date: chosen && sessionState(chosen) !== 'closed' ? day(chosen.register[1]) : '' })}
          {advice === 'wait' && target !== 'B1' && cert.chance.B1 >= 0.6 && ` ${t('cert.adviceB1', { n: Math.round(cert.chance.B1 * 100) })}`}
          {chosen && sessionState(chosen) === 'closed' && ` ${t('cert.regClosed')}`}
        </p>
      </div>
    </section>
  )
}

function Today({ cert }: { cert: Certificate }) {
  const { t } = useTranslation()
  const { minutes } = useCertState(), plan = usePlan(cert), finished = plan.spent >= minutes - 4
  return (
    <section className="glass-panel flex shrink-0 flex-col p-5 sm:p-6" data-testid="cert-plan">
      <h2 className="text-lg font-bold text-white">{t('cert.todayTitle')}</h2>
      <p className="mt-1 text-sm leading-relaxed text-slate-300">{finished ? t('cert.planDone') : t('cert.planHow')}</p>
      <div className="mt-3 flex items-center gap-3"><Bar value={Math.min(plan.spent, minutes)} total={minutes} className="flex-1" /><span className="whitespace-nowrap text-sm tabular-nums text-slate-300">{t('cert.spent', { a: plan.spent, b: minutes })}</span></div>
      <ol className="mt-4 flex flex-col gap-2">
        {plan.tasks.map((task, i) => {
          const [title, why] = taskText(t, task)
          return (
            <li key={i}>
              <Link to={taskPath(task)} className={cn('flex items-center gap-3 rounded-xl px-3.5 py-3 transition', i ? 'bg-white/[0.05] hover:bg-white/10' : 'bg-cosmic-mint/15 hover:bg-cosmic-mint/25')}>
                <span className="min-w-0 flex-1"><span className="block text-[15px] font-bold leading-snug text-white">{title}</span><span className="block text-[13px] leading-snug text-slate-300">{why}</span></span>
                <span className="whitespace-nowrap text-sm tabular-nums text-slate-200">{t('cert.min', { n: task.minutes })}</span>
                <ArrowRight aria-hidden className={cn('h-4 w-4 shrink-0', i ? 'text-slate-400' : 'text-cosmic-mint')} strokeWidth={2.6} />
              </Link>
            </li>
          )
        })}
        {!plan.tasks.length && <li className="text-sm leading-relaxed text-slate-300">{t('cert.planEmpty')}</li>}
      </ol>
      <div className="mt-auto pt-5"><Choice label={t('cert.perDay')} options={MINUTES} value={minutes} name={o => t('cert.min', { n: o })} onPick={o => setCert({ minutes: o })} /></div>
    </section>
  )
}

function Parts({ cert }: { cert: Certificate }) {
  const { t } = useTranslation()
  const results = useSteps(s => s.results), { target } = useCertState()
  const best = new Set([...cert.parts].filter(p => p.gain >= 0.05).sort((a, b) => b.gain - a.gain).slice(0, 3).map(p => p.id))
  return (
    <section className="glass-panel shrink-0 p-5 sm:p-6" data-testid="cert-parts">
      <h2 className="text-lg font-bold text-white">{t('cert.partsTitle')}</h2>
      <p className="mt-1 max-w-[70ch] text-[15px] leading-relaxed text-slate-300">{t('cert.partsHow', { level: target })}</p>
      <div className="mt-5 grid gap-x-8 gap-y-7 md:grid-cols-2">
        {SKILLS.map(skill => {
          const own = cert.skills.find(s => s.skill === skill)!
          return (
            <div key={skill} className="min-w-0">
              <h3 className="flex items-baseline justify-between gap-3 border-b border-white/15 pb-2 text-[17px] font-extrabold text-white">
                {SKILL_NAME[skill]}<span className="text-[15px] font-semibold tabular-nums text-slate-300">{t('cert.of75', { n: Math.round(own.score) })}</span>
              </h3>
              <ul>
                {cert.parts.filter(p => p.skill === skill).map(p => {
                  const done = results[stepId(PRACTICE, p.id)], scale = isObjective(p.id) ? 1 : 2
                  return (
                    <li key={p.id} className="border-b border-white/[0.07] last:border-0">
                      <Link to={partPath(PRACTICE, p.id)} className="-mx-2 grid grid-cols-[minmax(0,1fr)_auto] items-center gap-x-4 rounded-lg px-2 py-2.5 transition hover:bg-white/[0.06]">
                        <span className="min-w-0">
                          <span className="flex items-center gap-1.5 text-[15px] font-semibold leading-snug text-white">{partName(p.id)}{done && <Check aria-label={t('cert.done')} className="h-4 w-4 shrink-0 text-cosmic-mint" strokeWidth={3} />}</span>
                          <span className="block text-[13px] text-slate-400">{done ? t('cert.lastScore', { a: num(done.correct / scale, done.correct % scale ? 1 : 0), b: done.total / scale }) : t('cert.notTried')} {t('cert.needHere', { level: target, n: num(partGoal(p.id, target), partGoal(p.id, target) % 1 ? 1 : 0), b: p.max })}</span>
                        </span>
                        <span className={cn('whitespace-nowrap text-right text-[15px] font-bold tabular-nums', best.has(p.id) ? 'text-[#ffd166]' : p.gain >= 0.05 ? 'text-slate-200' : 'text-slate-500')}>{p.gain >= 0.05 ? `+${num(p.gain)}` : t('cert.enough')}</span>
                      </Link>
                    </li>
                  )
                })}
              </ul>
            </div>
          )
        })}
      </div>
    </section>
  )
}

function MockCard() {
  const { t } = useTranslation()
  const { mock } = useCertState(), taken = SKILLS.filter(s => mock[s]), total = SKILLS.reduce((n, s) => n + (mock[s]?.score ?? 0), 0) / 4
  return (
    <section className="glass-panel shrink-0 p-5 sm:p-6" data-testid="cert-mock">
      <h2 className="text-lg font-bold text-white">{t('cert.mockTitle')}</h2>
      <p className="mt-1 text-[15px] leading-relaxed text-slate-300">{taken.length === 4 ? t('cert.mockTotal', { n: Math.round(total), level: levelOf(Math.round(total)) ?? '—' }) : t('cert.mockHow')}</p>
      <ul className="mt-4 grid grid-cols-2 gap-2">
        {SKILLS.map((s, i) => (
          <li key={s}>
            <Link to={mockPath(s)} className="flex h-full flex-col rounded-xl bg-white/[0.06] px-3.5 py-3 transition hover:bg-white/[0.12]">
              <span className="text-[15px] font-bold text-white">{SKILL_NAME[s]}</span>
              <span className="text-[13px] text-slate-300">{mock[s] ? t('cert.of75', { n: Math.round(mock[s]!.score) }) : t('cert.min', { n: [45, 60, 60, 15][i] })}</span>
            </Link>
          </li>
        ))}
      </ul>
    </section>
  )
}

/** Xatolar sababi: savol nimani tekshirgani bo'yicha. */
function Reasons() {
  const { t } = useTranslation()
  const { tags } = useCertState()
  const rows = (Object.entries(tags) as [Tag, [number, number]][]).filter(([, [w, n]]) => n >= 3 && w > 0).map(([tag, [w, n]]) => ({ tag, w, n, share: (w + 0.5) / (n + 2) })).sort((a, b) => b.share - a.share).slice(0, 3)
  return (
    <section className="glass-panel shrink-0 p-5 sm:p-6" data-testid="cert-reasons">
      <h2 className="text-lg font-bold text-white">{t('cert.reasonsTitle')}</h2>
      {rows.length ? (
        <ul className="mt-3 flex flex-col gap-4">
          {rows.map(r => (
            <li key={r.tag}>
              <p className="flex items-baseline justify-between gap-3 text-[15px] font-bold text-white">{t(`cert.tag.${r.tag}`)}<span className="whitespace-nowrap text-sm font-semibold tabular-nums text-slate-300">{t('cert.wrongOf', { a: r.w, b: r.n })}</span></p>
              <p className="mt-0.5 text-sm leading-relaxed text-slate-300">{t(`cert.tagTip.${r.tag}`)}</p>
            </li>
          ))}
        </ul>
      ) : <p className="mt-1 text-[15px] leading-relaxed text-slate-300">{t('cert.reasonsEmpty')}</p>}
    </section>
  )
}
