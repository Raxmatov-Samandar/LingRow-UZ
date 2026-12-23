// Ingliz tili yo'li: A1 → A2 → B1–B2 → C1 (52 blok) va IELTS bosqichi.
import type { BlockResult, IeltsTestRef } from '@/lib/api'
import { findLessonQuiz } from '@/lib/lessonQuiz'
import { IELTS_SKILLS, lessonSkill, lessonTrack } from '@/lib/lessonTracks'
import type { LessonDetail, LessonLevel, OnboardingState, UserRole } from '@/types'
import curriculum from '@/data/path/curriculum.json'
import { makeStage, unitDone, type Exam, type Result, type Stage, type StageState, type Step, type StepKind, type Unit } from './types'

export interface Block { id: string; n: number; topic: string; grammar: string; outcome: string; stage?: string }
export interface Level { id: LessonLevel; cefr: string; goal: string; words: [from: number, to: number]; blocks: Block[] }

export const CURRICULUM = curriculum as Level[]
export const LEVEL_IDS = CURRICULUM.map(l => l.id)

/** Blok darsi mashqlari va video mini-testlari — ilovadagi nazorat testi kabi 70%. */
export const LESSON_PASS = 0.7
/** Daraja imtihoni: o'tish 80%, bloklarning 80%i yopilgach ochiladi (ilovadagi qoida). */
export const EXAM_PASS = 0.8
export const EXAM_UNLOCK = 0.8

export const passedAt = (share: number, r?: Result) => !!r && r.total > 0 && r.correct >= Math.ceil(share * r.total)

export const levelIndex = (level?: LessonLevel) => Math.max(0, LEVEL_IDS.indexOf(level ?? 'beginner'))
/** Amaldagi daraja: profildagisi, imtihoni o'tilgan bo'lsa — undan keyingisi (profil saqlanmay qolsa ham oqim to'xtamaydi). */
const reachedIndex = (level: LessonLevel | undefined, results: Record<string, Result>) => {
  let i = levelIndex(level)
  while (i < LEVEL_IDS.length - 1 && passedAt(EXAM_PASS, results[`exam:${LEVEL_IDS[i]}`])) i++
  return i
}
export const nextLevel = (level: LessonLevel): LessonLevel | null => LEVEL_IDS[LEVEL_IDS.indexOf(level) + 1] ?? null
export const findBlock = (blockId: string | undefined) => {
  const level = CURRICULUM.find(l => l.blocks.some(b => b.id === blockId))
  const block = level?.blocks.find(b => b.id === blockId)
  return level && block ? { level, block } : null
}

/** Mini-testi yo'q videoda natija bo'lmaydi — u qadam "ko'rildi" deb belgilanadi. */
export const videoStepId = (l: LessonDetail) => `video:${findLessonQuiz(l)?.id ?? l.id}`

/** IELTS bosqichi: kattalar roli yoki IELTS maqsadi. */
export const wantsIelts = (role?: UserRole, goal?: OnboardingState['goal']) => role === 'adult' || goal === 'ielts'

export interface LevelsInput {
  role?: UserRole
  goal?: OnboardingState['goal']
  level?: LessonLevel
  results: Record<string, Result>
  blocks: BlockResult[]
  lessons: LessonDetail[]
  ielts: IeltsTestRef[]
}

export function buildLevels(input: LevelsInput): Stage[] {
  const { results, level } = input
  const current = reachedIndex(level, results)
  const tests = new Map(input.blocks.map(r => [`${r.blockId}:${r.part}`, r]))
  const videos = new Map<string, LessonDetail[]>()
  for (const l of input.lessons) {
    if (l.mediaUrl && l.blockId && lessonTrack(l) === 'grammar') videos.set(l.blockId, [...(videos.get(l.blockId) ?? []), l])
  }

  const stages = CURRICULUM.map((lv, i): Stage => {
    const units = lv.blocks.map((b): Unit => {
      const lessonId = `lesson:${b.id}`
      const steps: Step[] = [
        { id: lessonId, kind: 'lesson', part: 'learn', to: `/learn/${lv.id}/${b.id}`, title: b.grammar, optional: true,
          done: passedAt(LESSON_PASS, results[lessonId]), result: results[lessonId] },
        ...(videos.get(b.id) ?? []).map((l): Step => {
          const id = videoStepId(l)
          return { id, kind: 'video', part: 'learn', to: `/lesson/${l.id}`, title: l.title, optional: true,
            done: passedAt(LESSON_PASS, results[id]), result: results[id] }
        }),
        ...(['reading', 'listening'] as const).map((part): Step => {
          const r = tests.get(`${b.id}:${part}`)
          return { id: `block:${b.id}:${part}`, kind: part, part: 'test', to: `/blocks/${b.id}/${part}`, done: !!r?.passed, result: r }
        }),
      ]
      return { id: b.id, n: b.n, title: b.topic, sub: b.outcome, steps, done: unitDone(steps) }
    })
    const examId = `exam:${lv.id}`
    const done = units.filter(u => u.done).length
    const needed = Math.ceil(EXAM_UNLOCK * units.length)
    const passed = passedAt(EXAM_PASS, results[examId])
    const exam: Exam = {
      needed, unlocked: passed || done >= needed,
      step: { id: examId, kind: 'exam', part: 'test', to: `/exam/${lv.id}`, done: passed, result: results[examId] },
    }
    const state: StageState = passed ? 'done' : i === current ? 'current' : i < current ? 'open' : 'locked'
    return makeStage({ id: lv.id, cefr: lv.cefr, goal: lv.goal, units, exam, state })
  })

  return wantsIelts(input.role, input.goal) ? [...stages, ieltsStage(input, current)] : stages
}

const IELTS_PARTS: Partial<Record<StepKind, number>> = { writing: 2, speaking: 3 }

/** Cambridge testlari: har kitob — bitta birlik, har test — 4 ko'nikma. B1 dan tavsiya etiladi. */
function ieltsStage({ results, lessons, ielts }: LevelsInput, current: number): Stage {
  const strategy = lessons.filter(l => l.mediaUrl && lessonTrack(l) === 'ielts')
  const units: Unit[] = IELTS_SKILLS.flatMap(skill => {
    const steps = strategy.filter(l => lessonSkill(l) === skill).map((l): Step => {
      const id = videoStepId(l)
      return { id, kind: 'video', part: 'learn', to: `/lesson/${l.id}`, title: l.title, done: passedAt(LESSON_PASS, results[id]), result: results[id] }
    })
    return steps.length ? [{ id: `ielts-${skill}`, titleKey: `lessonPage.${skill}`, steps, done: unitDone(steps) }] : []
  })
  for (const book of [...new Set(ielts.map(t => t.book))]) {
    const steps = ielts.filter(t => t.book === book).flatMap(t => (['listening', 'reading', 'writing', 'speaking'] as const).flatMap((kind): Step[] => {
      const testId = t[kind]
      if (!testId) return []
      const id = `ielts:${kind}:${testId}`
      // IELTS'da "o'tdi" yo'q: test topshirilgan bo'lsa, qadam bajarilgan. Writing va Speaking
      // qismlab topshiriladi (`<id>:1`, `<id>:2` …) — hammasi topshirilgach yopiladi.
      const parts = IELTS_PARTS[kind]
      const taken = parts ? Array.from({ length: parts }, (_, i) => results[`${id}:${i + 1}`]).filter(Boolean).length : 0
      const result = !parts ? results[id] : taken ? { correct: taken, total: parts } : undefined
      return [{ id, kind, part: 'test', to: `/${kind}?test=${testId}`, title: `Test ${t.test}`,
        done: parts ? taken === parts : !!result, result }]
    }))
    units.push({ id: book, title: book, steps, done: unitDone(steps) })
  }
  const finished = units.length > 0 && units.every(u => u.done)
  return makeStage({ id: 'ielts', units, state: finished ? 'done' : 'open', early: current < levelIndex('intermediate') })
}

/** Hozirgi bosqich; C1 imtihoni ham o'tilgan bo'lsa — C1 (undan keyin daraja yo'q). */
export const currentLevelStage = (stages: Stage[]) => stages.find(s => s.state === 'current') ?? stages[LEVEL_IDS.length - 1]
