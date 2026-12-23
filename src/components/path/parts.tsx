// O'quv yo'lining umumiy bo'laklari: bosh sahifa, Darslar, Testlar va DTM bir xil ko'rinadi.
import { Link } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import type { TFunction } from 'i18next'
import {
  Archive, ArrowRight, BookOpen, BookText, Check, CirclePlay, GraduationCap, Headphones, Lock, Mic, PenLine, Target,
  type LucideIcon,
} from 'lucide-react'
import { cn } from '@/lib/cn'
import { countSteps, stepAfter, type NextStep, type Stage, type StageId, type Step, type StepKind, type Unit } from '@/lib/path/types'
import { useLevelsPath } from '@/lib/path/usePath'

const ICONS: Record<StepKind, LucideIcon> = {
  lesson: BookOpen, video: CirclePlay, topic: BookOpen,
  reading: BookText, listening: Headphones, writing: PenLine, speaking: Mic,
  test: Target, past: Archive, mock: Target, exam: GraduationCap,
}

export function StepIcon({ kind, className }: { kind: StepKind; className?: string }) {
  const Icon = ICONS[kind]
  return <Icon aria-hidden className={cn('w-4 h-4 shrink-0', className)} />
}

export const stageName = (t: TFunction, stage: Pick<Stage, 'id'>) => t(`path.stage.${stage.id}`)
export const stepName = (t: TFunction, step: Step) => (step.titleKey ? t(step.titleKey) : step.title ?? t(`path.kind.${step.kind}`))
export const unitName = (t: TFunction, unit: Unit) =>
  [unit.titleKey && t(unit.titleKey, { n: unit.titleN }), unit.title].filter(Boolean).join(' · ')

/** Kontent nomlari (mavzu, blok) o'zbekcha; i18n kalitidan kelgani — interfeys tilida. */
const langOf = (x: { titleKey?: string }) => (x.titleKey ? undefined : 'uz')

export function Bar({ value, total, className }: { value: number; total: number; className?: string }) {
  return (
    <div className={cn('h-1.5 rounded-full bg-white/10 overflow-hidden', className)}>
      <div className="h-full rounded-full bg-gradient-to-r from-cosmic-mint to-cosmic-sky transition-[width] duration-500"
           style={{ width: `${total ? (value / total) * 100 : 0}%` }} />
    </div>
  )
}

/** "Davom eting": kirgan odam bir bosishda to'xtagan joyidan davom etadi. */
export function ContinueCard({ next, compact }: { next: NextStep; compact?: boolean }) {
  const { t } = useTranslation()
  const { stage, unit, step } = next
  const started = stage.units.some(u => u.steps.some(s => s.result))
  const locked = step.kind === 'exam' && !stage.exam?.unlocked
  return (
    <section data-testid="continue" className={cn('crystal-card relative', compact ? 'p-4 sm:p-5' : 'p-5 sm:p-7')}>
      <span className="refract" />
      <div className="relative z-10 flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
        <div className="min-w-0">
          <p className="text-xs font-bold text-cosmic-mint">
            {started ? t('path.continue') : t('path.start')} · {stageName(t, stage)}
          </p>
          <h2 lang={unit ? langOf(unit) : undefined} className={cn('mt-1.5 font-extrabold text-white text-balance', compact ? 'text-lg' : 'text-2xl sm:text-3xl')}>
            {unit ? (unit.n ? t('path.unitN', { n: unit.n }) + ': ' : '') + unitName(t, unit) : stepName(t, step)}
          </h2>
          <p className="mt-2 flex items-center gap-2 text-sm text-slate-300">
            <StepIcon kind={step.kind} className="text-cosmic-sky" />
            <span className="min-w-0"><b className="font-semibold text-white">{t(`path.kind.${step.kind}`)}</b>
              {unit && (step.title || step.titleKey) && <span lang={langOf(step)}> · {stepName(t, step)}</span>}</span>
          </p>
        </div>
        {!locked && (
          <Link to={step.to} className="btn-mint shrink-0 whitespace-nowrap">
            {started ? t('path.continueBtn') : t('path.startBtn')} <ArrowRight className="w-4 h-4" strokeWidth={2.6} />
          </Link>
        )}
      </div>
      <div className="relative z-10 mt-4 flex items-center gap-3">
        <Bar value={stage.doneUnits} total={stage.totalUnits} className="flex-1" />
        <span className="text-xs text-slate-300 whitespace-nowrap">{t('path.unitsDone', { c: stage.doneUnits, n: stage.totalUnits })}</span>
      </div>
    </section>
  )
}

/** Mashq tugagach: navbatdagi qadamga havola. */
export function NextUp({ next, tone = 'dark' }: { next: NextStep | null; tone?: 'dark' | 'paper' }) {
  const { t } = useTranslation()
  if (!next || (next.step.kind === 'exam' && !next.stage.exam?.unlocked)) return null
  const { unit, step } = next
  // Raqamli blokda blok nomi yetadi; kitob yoki DTM bo'limida qaysi test/mavzu ekani ham kerak.
  const label = unit?.n ? unitName(t, unit) : [unit && unitName(t, unit), (step.title || step.titleKey) && stepName(t, step)].filter(Boolean).join(' · ')
  return (
    <Link to={step.to} data-testid="next-step"
          className={cn('flex items-center gap-3 rounded-xl px-4 py-3 transition active:scale-[0.99]',
            tone === 'dark' ? 'border border-cosmic-mint/40 bg-cosmic-mint/10 hover:bg-cosmic-mint/20 text-white'
                            : 'bg-blue-600 hover:bg-blue-700 text-white')}>
      <StepIcon kind={step.kind} />
      <span className="min-w-0 flex-1">
        <span className="block text-xs opacity-80">{t('path.nextStep')}</span>
        <span className="block text-sm font-bold truncate">
          {t(`path.kind.${step.kind}`)}{label && <span lang={unit && langOf(unit)}> · {label}</span>}
        </span>
      </span>
      <ArrowRight className="w-4 h-4 shrink-0" strokeWidth={2.6} />
    </Link>
  )
}

/** Darajalar yo'lidagi qadam tugagach (video, blok testi, IELTS testi) navbatdagisini o'zi topadi. */
export function PathNext({ stageId, stepId, tone }: { stageId: StageId; stepId: string; tone?: 'dark' | 'paper' }) {
  const { stages, loading } = useLevelsPath()
  const stage = stages.find(s => s.id === stageId)
  return stage && !loading ? <NextUp next={stepAfter(stage, stepId)} tone={tone} /> : null
}

const MARK = {
  done: 'border-cosmic-mint bg-cosmic-mint text-slate-900',
  current: 'border-cosmic-mint bg-cosmic-mint/15 text-cosmic-mint shadow-[0_0_0_4px_rgba(126,247,211,0.15)]',
  open: 'border-white/30 bg-white/5 text-slate-200',
  locked: 'border-white/15 bg-white/[0.03] text-slate-500',
} as const

export function Mark({ state, children }: { state: keyof typeof MARK; children: React.ReactNode }) {
  return (
    <span className={cn('relative z-10 grid place-items-center w-9 h-9 rounded-full border-2 text-sm font-bold shrink-0', MARK[state])}>
      {state === 'done' ? <Check aria-hidden className="w-4 h-4" strokeWidth={3} /> : state === 'locked' ? <Lock aria-hidden className="w-3.5 h-3.5" /> : children}
    </span>
  )
}

/** Bosh sahifadagi yo'l xaritasi: bosqichlar tartibda, bir chiziqqa ulangan. */
export function StageMap({ stages, linked = true }: { stages: Stage[]; linked?: boolean }) {
  const { t } = useTranslation()
  return (
    <ol className="flex flex-col">
      {stages.map((stage, i) => {
        const learn = countSteps(stage, 'learn')
        const test = countSteps(stage, 'test')
        return (
          <li key={stage.id} className="relative flex gap-3 sm:gap-4 pb-3 last:pb-0">
            {linked && i < stages.length - 1 && (
              <span aria-hidden className={cn('absolute left-[17px] top-9 bottom-0 w-0.5', stage.state === 'done' ? 'bg-cosmic-mint/70' : 'bg-white/15')} />
            )}
            <div className="pt-3"><Mark state={stage.state}>{i + 1}</Mark></div>
            <Link to={`/${learn.total ? 'learn' : 'tests'}/${stage.id}`} data-testid={`stage-${stage.id}`} aria-current={stage.state === 'current' ? 'step' : undefined}
                  className={cn('min-w-0 flex-1 rounded-2xl border px-4 py-3 transition active:scale-[0.995]',
                    stage.state === 'current' ? 'border-cosmic-mint/50 bg-cosmic-mint/[0.08] hover:bg-cosmic-mint/[0.12]'
                      : 'border-white/10 bg-white/[0.03] hover:bg-white/[0.07]')}>
              <span className="flex flex-wrap items-baseline justify-between gap-x-3">
                <span className={cn('text-base font-bold', stage.state === 'locked' ? 'text-slate-300' : 'text-white')}>{stageName(t, stage)}</span>
                <span className="text-xs text-slate-400">{t(`path.state.${stage.state}`)}</span>
              </span>
              {stage.goal && <span lang="uz" className="mt-0.5 block text-xs text-slate-400 line-clamp-1">{stage.goal}</span>}
              <span className="mt-2.5 grid gap-x-5 gap-y-1.5 sm:grid-cols-2">
                {([['path.lessons', learn], ['path.tests', test]] as const).filter(([, c]) => c.total > 0).map(([key, c]) => (
                  <span key={key} className="flex items-center gap-2 text-xs text-slate-300">
                    <span className="w-16 shrink-0">{t(key)}</span>
                    <Bar value={c.done} total={c.total} className="flex-1" />
                    <span className="tabular-nums whitespace-nowrap">{c.done}/{c.total}</span>
                  </span>
                ))}
              </span>
            </Link>
          </li>
        )
      })}
    </ol>
  )
}

/** Bitta dars yoki test: holati va natijasi bilan. */
export function StepLink({ step, locked, next }: { step: Step; locked: boolean; next: boolean }) {
  const { t } = useTranslation()
  const label = step.title || step.titleKey
  const status = step.done
    ? (step.result ? `${step.result.correct}/${step.result.total}` : t('path.doneShort'))
    : step.result ? t('path.retry', { c: step.result.correct, n: step.result.total }) : t(`path.kind.${step.kind}`)
  const body = (
    <>
      {step.done ? <Check aria-hidden className="w-4 h-4 shrink-0 text-cosmic-mint" strokeWidth={3} />
        : <StepIcon kind={step.kind} className={locked ? 'text-slate-500' : 'text-cosmic-sky'} />}
      <span lang={langOf(step)} className="min-w-0 flex-1 text-sm font-medium">{label ? stepName(t, step) : t(`path.kind.${step.kind}`)}</span>
      {(label || step.result) && <span className={cn('shrink-0 text-xs', step.result && !step.done ? 'text-amber-300' : 'text-slate-400')}>{status}</span>}
    </>
  )
  const box = 'flex items-center gap-2.5 rounded-xl border px-3 py-2.5 text-left'
  if (locked) return <span className={cn(box, 'border-white/8 text-slate-400')}>{body}</span>
  return (
    <Link to={step.to} data-testid={`step-${step.id}`}
          className={cn(box, 'text-white transition active:scale-[0.99]',
            step.done ? 'border-cosmic-mint/30 bg-cosmic-mint/[0.07] hover:bg-cosmic-mint/[0.12]'
              : next ? 'border-cosmic-mint/60 bg-white/[0.06] hover:bg-white/10' : 'border-white/12 bg-white/[0.03] hover:bg-white/[0.08]')}>
      {body}
    </Link>
  )
}
