// Bitta bosqich sahifasi: "Darslar" va "Testlar" — bir yo'lning ikki ko'rinishi (/learn, /tests).
import type { ReactNode } from 'react'
import { Link } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { ArrowRight, Check, ChevronDown, GraduationCap, Lock } from 'lucide-react'
import { Cosmos } from '@/components/layout/Cosmos'
import { AppShell } from '@/components/layout/AppShell'
import { Topbar } from '@/components/layout/Topbar'
import { cn } from '@/lib/cn'
import { countSteps, nextInStage, type Stage, type Unit } from '@/lib/path/types'
import { ContinueCard, Mark, StepLink, stageName, unitName } from './parts'

export type Part = 'learn' | 'test'
const BASE: Record<Part, string> = { learn: '/learn', test: '/tests' }
/** Shundan ko'p qadamli birlik yig'ilib turadi (DTM bo'limlarida 50 tagacha mavzu bor). */
const INLINE_STEPS = 6

interface Props {
  part: Part
  stage: Stage
  stages: Stage[]
  loading?: boolean
  error?: boolean
  /** Bosqichlar ro'yxatidan oldingi / keyingi qo'shimcha bo'lim. */
  top?: ReactNode
  bottom?: ReactNode
}

export function StageView({ part, stage, stages, loading, error, top, bottom }: Props) {
  const { t } = useTranslation()
  const locked = stage.state === 'locked'
  const next = locked ? null : nextInStage(stage)
  const units = stage.units.filter(u => u.steps.some(s => s.part === part))
  const main = units.filter(u => !u.extra)
  const extra = units.filter(u => u.extra)
  const previous = stages[stages.indexOf(stage) - 1]
  const row = (u: Unit, i: number) => <UnitRow key={u.id} unit={u} index={i + 1} part={part} locked={locked} nextStep={next?.step.id} open={next?.unit?.id === u.id} />

  return (
    <>
      <Cosmos />
      <AppShell>
        <Topbar variant="banner" bannerEmoji={part === 'learn' ? '📚' : '🎯'}
                bannerTitle={t(part === 'learn' ? 'path.lessons' : 'path.tests')}
                bannerSubtitle={t(`path.hint.${stage.id === 'ielts' ? 'ielts' : stage.exam ? 'levels' : 'dtm'}.${part}`)} />
        <div className="flex-1 min-h-0 overflow-auto flex flex-col gap-4 pb-4 lg:pb-28">
          <nav aria-label={t('path.stages')} className="flex flex-wrap gap-2">
            {stages.map(s => (
              <Link key={s.id} to={`${BASE[part]}/${s.id}`} aria-current={s.id === stage.id ? 'page' : undefined}
                    className={cn('flex items-center gap-1.5 rounded-full border px-4 py-2 text-sm transition active:scale-[0.97]',
                      s.id === stage.id ? 'border-cosmic-mint/60 bg-cosmic-mint/15 text-white font-semibold'
                        : 'border-white/12 bg-white/[0.03] text-slate-300 hover:bg-white/[0.08]')}>
                {s.state === 'done' && <Check aria-hidden className="w-3.5 h-3.5 text-cosmic-mint" strokeWidth={3} />}
                {s.state === 'locked' && <Lock aria-hidden className="w-3 h-3" />}
                {stageName(t, s)}
              </Link>
            ))}
          </nav>

          {top}

          <section className="glass-panel shrink-0 p-4 sm:p-6">
            <div className="flex flex-wrap items-start justify-between gap-3">
              <div className="min-w-0 max-w-[62ch]">
                <h1 className="text-xl sm:text-2xl font-extrabold text-white">{stageName(t, stage)}</h1>
                {stage.goal && <p lang="uz" className="mt-1 text-sm text-slate-300">{stage.goal}</p>}
              </div>
              <div role="group" aria-label={t('path.view')} className="flex rounded-xl border border-white/12 bg-white/[0.03] p-1">
                {(['learn', 'test'] as const).map(p => {
                  const c = countSteps(stage, p)
                  return c.total > 0 && (
                    <Link key={p} to={`${BASE[p]}/${stage.id}`} aria-current={p === part ? 'page' : undefined}
                          className={cn('rounded-lg px-3.5 py-1.5 text-sm transition', p === part ? 'bg-white/15 text-white font-semibold' : 'text-slate-300 hover:text-white')}>
                      {t(p === 'learn' ? 'path.lessons' : 'path.tests')} <span className="tabular-nums text-xs opacity-75">{c.done}/{c.total}</span>
                    </Link>
                  )
                })}
              </div>
            </div>

            {error && <p role="status" className="mt-4 text-sm text-amber-300">{t('path.loadError')}</p>}
            {stage.early && <p className="mt-4 text-sm text-slate-300">{t('path.ieltsEarly')}</p>}
            {locked && (
              <div data-testid="locked" className="mt-4 flex flex-col gap-3 rounded-2xl border border-white/12 bg-white/[0.04] p-4 sm:flex-row sm:items-center sm:justify-between">
                <p className="flex items-start gap-2.5 text-sm text-slate-200">
                  <Lock aria-hidden className="mt-0.5 w-4 h-4 shrink-0 text-slate-400" />
                  {t('path.lockedHint', { stage: previous ? stageName(t, previous) : '' })}
                </p>
                <Link to="/placement" className="btn-ghost shrink-0 whitespace-nowrap">{t('path.placementBtn')}</Link>
              </div>
            )}
            {next && !loading && <div className="mt-4"><ContinueCard next={next} compact /></div>}

            <ol className={cn('mt-5 flex flex-col', loading && 'opacity-60')} aria-busy={loading}>{main.map(row)}</ol>
            {stage.exam && part === 'test' && <ExamCard stage={stage} locked={locked} />}
            {!units.length && !loading && <p className="text-sm text-slate-300">{t('path.empty')}</p>}
          </section>

          {extra.length > 0 && (
            <section className="glass-panel shrink-0 p-4 sm:p-6">
              <h2 className="text-base font-bold text-white">{t('path.extra')}</h2>
              <p className="mt-1 mb-4 text-sm text-slate-400">{t('path.extraHint')}</p>
              <ol className="flex flex-col">{extra.map(row)}</ol>
            </section>
          )}
          {bottom}
        </div>
      </AppShell>
    </>
  )
}

function UnitRow({ unit, index, part, locked, nextStep, open }: { unit: Unit; index: number; part: Part; locked: boolean; nextStep?: string; open: boolean }) {
  const { t } = useTranslation()
  const steps = unit.steps.filter(s => s.part === part)
  const done = steps.filter(s => s.done).length
  const all = done === steps.length
  const long = steps.length > INLINE_STEPS
  const heading = (
    <span className="min-w-0 flex-1">
      {unit.n && <span className="block text-xs text-slate-400">{t('path.unitN', { n: unit.n })}</span>}
      <span lang={unit.titleKey && !unit.title ? undefined : 'uz'} className={cn('block text-[15px] font-bold', locked ? 'text-slate-300' : 'text-white')}>{unitName(t, unit)}</span>
      {unit.sub && part === 'learn' && <span lang="uz" className="mt-0.5 block text-xs text-slate-400">{unit.sub}</span>}
    </span>
  )
  const list = (
    <div className="grid gap-2 sm:grid-cols-2">
      {steps.map(s => <StepLink key={s.id} step={s} locked={locked} next={s.id === nextStep} />)}
    </div>
  )
  return (
    <li className="group/unit relative flex gap-3 sm:gap-4 pb-5 last:pb-0" data-testid={`unit-${unit.id}`}>
      <span aria-hidden className={cn('absolute left-[17px] top-9 bottom-0 w-0.5 group-last/unit:hidden', all ? 'bg-cosmic-mint/60' : 'bg-white/12')} />
      <Mark state={locked ? 'locked' : all ? 'done' : open ? 'current' : 'open'}>{unit.n ?? index}</Mark>
      <div className="min-w-0 flex-1 pt-0.5">
        {long ? (
          <details open={open}>
            <summary className="flex cursor-pointer list-none items-center gap-3 rounded-lg [&::-webkit-details-marker]:hidden">
              {heading}
              <span className="text-xs text-slate-300 tabular-nums">{done}/{steps.length}</span>
              <ChevronDown aria-hidden className="w-4 h-4 shrink-0 text-slate-400 transition-transform [details[open]_&]:rotate-180" />
            </summary>
            <div className="mt-3">{list}</div>
          </details>
        ) : <>{heading}<div className="mt-2.5">{list}</div></>}
      </div>
    </li>
  )
}

function ExamCard({ stage, locked }: { stage: Stage; locked: boolean }) {
  const { t } = useTranslation()
  const exam = stage.exam!
  const { step } = exam
  const ready = exam.unlocked && !locked
  return (
    <div data-testid="exam-card" className={cn('mt-6 flex flex-col gap-3 rounded-2xl border p-4 sm:flex-row sm:items-center',
      step.done ? 'border-cosmic-mint/50 bg-cosmic-mint/10' : ready ? 'border-cosmic-mint/60 bg-white/[0.06]' : 'border-white/12 bg-white/[0.03]')}>
      <span className="grid place-items-center w-11 h-11 shrink-0 rounded-xl bg-white/10 text-cosmic-mint"><GraduationCap aria-hidden className="w-6 h-6" /></span>
      <div className="min-w-0 flex-1">
        <h2 className="text-base font-bold text-white">{t('path.examTitle', { stage: stageName(t, stage) })}</h2>
        <p className="mt-0.5 text-sm text-slate-300">
          {step.done && step.result ? t('path.examPassed', { c: step.result.correct, n: step.result.total })
            : ready ? t('path.examReady')
            : t('path.examLocked', { c: Math.min(stage.doneUnits, exam.needed), n: exam.needed })}
        </p>
      </div>
      {ready && <Link to={step.to} className={cn(step.done ? 'btn-ghost' : 'btn-mint', 'shrink-0')}>
        {t(step.done ? 'path.examAgain' : 'path.examStart')} {!step.done && <ArrowRight className="w-4 h-4" strokeWidth={2.6} />}
      </Link>}
    </div>
  )
}
