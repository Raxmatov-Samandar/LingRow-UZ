// =============================================================================
// Yagona o'quv yo'li (docs/oquv-oqimi.md). Hamma bo'lim bir xil tuzilmada:
//   Yo'l → bosqich (daraja / IELTS / DTM fani) → birlik (blok / test / bo'lim) → qadam.
// Quruvchilar (levels.ts, dtm.ts) shu tuzilmani beradi, ekranlar faqat shuni chizadi.
// =============================================================================
import type { LessonLevel } from '@/types'

export type StepKind =
  | 'lesson' | 'video' | 'topic'                          // darslar
  | 'reading' | 'listening' | 'writing' | 'speaking'      // testlar
  | 'test' | 'past' | 'mock' | 'exam'

export interface Result { correct: number; total: number }

export interface Step {
  id: string
  kind: StepKind
  /** "Darslar" yoki "Testlar" bo'limida ko'rinadi. */
  part: 'learn' | 'test'
  to: string
  /** Kontent nomi; bo'lmasa ekranda `path.step.<kind>` yoziladi. */
  title?: string
  /** title o'rniga i18n kaliti. */
  titleKey?: string
  done: boolean
  result?: Result
  /** Birlik yopilishi uchun shart (standart — ha). */
  optional?: boolean
}

export interface Unit {
  id: string
  n?: number
  title?: string
  titleKey?: string
  titleN?: number
  sub?: string
  steps: Step[]
  done: boolean
  /** Qo'shimcha material: hisobga va "keyingi qadam"ga kirmaydi. */
  extra?: boolean
}

export type StageId = LessonLevel | 'ielts' | 'math' | 'native' | 'history' | 'english'

/** done — tugagan; current — hozirgi; open — ochiq (takrorlash yoki parallel fan); locked — hali yopiq. */
export type StageState = 'done' | 'current' | 'open' | 'locked'

export interface Exam {
  step: Step
  /** Imtihon ochilishi uchun yopilishi kerak bo'lgan birliklar soni. */
  needed: number
  unlocked: boolean
}

export interface Stage {
  id: StageId
  cefr?: string
  goal?: string
  units: Unit[]
  exam?: Exam
  state: StageState
  doneUnits: number
  totalUnits: number
  /** Bosqich ochiq, lekin hali erta (IELTS — B1 dan tavsiya etiladi). */
  early?: boolean
}

export interface NextStep { stage: Stage; unit?: Unit; step: Step }

/** Bir xil qoidalar hamma bosqichga: birlik shart qadamlari o'tilganda yopiladi. */
export const unitDone = (steps: Step[]) => {
  const need = steps.filter(s => !s.optional)
  return need.length > 0 && need.every(s => s.done)
}

export function makeStage(s: Omit<Stage, 'doneUnits' | 'totalUnits'>): Stage {
  const core = s.units.filter(u => !u.extra)
  return { ...s, totalUnits: core.length, doneUnits: core.filter(u => u.done).length }
}

/** Hali qilinmagan qadam. Ixtiyoriy qadam bir marta urinib ko'rilgan bo'lsa, oqimni to'xtatmaydi. */
const isPending = (s: Step) => !s.done && !(s.optional && s.result)

/** Bosqichdagi birinchi tugallanmagan qadam: birliklar tartibda, oxirida imtihon. */
export function nextInStage(stage: Stage): NextStep | null {
  for (const unit of stage.units) {
    if (unit.done || unit.extra) continue
    const step = unit.steps.find(isPending)
    if (step) return { stage, unit, step }
  }
  return stage.exam && !stage.exam.step.done ? { stage, step: stage.exam.step } : null
}

/** Hozirgi qadamdan keyingisi: avval shu birlikda, keyin bosqichdagi birinchi tugallanmagani. */
export function stepAfter(stage: Stage, stepId: string): NextStep | null {
  const unit = stage.units.find(u => u.steps.some(s => s.id === stepId))
  if (unit) {
    const at = unit.steps.findIndex(s => s.id === stepId)
    const step = unit.steps.slice(at + 1).find(isPending)
    if (step) return { stage, unit, step }
  }
  const next = nextInStage(stage)
  return next?.step.id === stepId ? null : next
}

export const countSteps = (stage: Stage, part: 'learn' | 'test') => {
  const steps = stage.units.filter(u => !u.extra).flatMap(u => u.steps).filter(s => s.part === part)
  return { done: steps.filter(s => s.done).length, total: steps.length }
}

/** Navbatdagi bir nechta qadam (bosh sahifadagi "Keyingi qadamlar"). */
export function upcoming(stage: Stage, limit: number): NextStep[] {
  const out: NextStep[] = []
  for (const unit of stage.units) {
    if (unit.done || unit.extra) continue
    for (const step of unit.steps) {
      if (isPending(step)) out.push({ stage, unit, step })
      if (out.length === limit) return out
    }
  }
  return stage.exam && !stage.exam.step.done ? [...out, { stage, step: stage.exam.step }] : out
}
