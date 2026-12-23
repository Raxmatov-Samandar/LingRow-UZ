// Daraja imtihonini qayta topshirish (ilovadagi retakeExam bilan bir xil qoida): talab hammaga bir xil — o'sha
// mavzular, o'sha son; savollar esa boshqa. Grammatika — har mavzudan parallel mashq, lug'at — darajaning shu
// o'quvchi eng ko'p unutgan so'zlaridan. O'qish matni bitta, u o'zgarmaydi.
import { adaptiveOrder, exerciseKey, type History } from '@/lib/adaptive'
import { sameSense } from '@/lib/sameSense'
import { shuffle, type ChoiceQuestion } from '@/lib/shuffle'
import type { LessonLevel } from '@/types'
import evidence from '@/data/path/evidence.json'

/** Imtihonning 15 ta grammatika savoli qaysi mavzudan. */
const TOPICS: Record<LessonLevel, string[]> = evidence.exam

interface Lesson {
  exercises: ({ type: 'choice'; q: string; options: string[]; answer: number; explain: string } | { type: 'input' })[]
  words: [en: string, ipa: string, uz: string, ru: string][]
}
/** `item` — savolning o'z kaliti: qayta topshirishda o'rniga dars mashqi qo'yilgan bo'lsa. */
export type ExamQuestion = ChoiceQuestion & { word?: string; item?: string }
interface Section { id: 'grammar' | 'vocab' | 'reading'; questions: ExamQuestion[] }

const FILES = import.meta.glob<{ default: Record<string, Lesson> }>('/src/data/path/lessons/*.json')

/** `ask` — lug'at savolining matni, `ru` — ruscha interfeys (ma'no ruscha beriladi). */
export async function retakeExam<S extends Section, E extends { sections: S[] }>(
  level: LessonLevel, exam: E, history: History, ask: (word: string) => string, ru: boolean,
): Promise<E> {
  const lessons = (await FILES[`/src/data/path/lessons/${level}.json`]()).default
  const used = new Set<string>()
  const parallel = (q: ExamQuestion, i: number): ExamQuestion => {
    const free = (lessons[TOPICS[level][i]]?.exercises ?? []).flatMap(e => (e.type === 'choice' && e.options.length >= 3 && !used.has(e.q) ? [e] : []))
    if (!free.length) return q
    const e = free[Math.floor(Math.random() * free.length)]
    used.add(e.q)
    return { id: q.id, prompt: e.q, options: e.options, correctIndex: e.answer, explanation: e.explain, item: exerciseKey(TOPICS[level][i], e.q) }
  }
  const meaning = (w: Lesson['words'][number]) => (ru && w[3]) || w[2]
  const words = [...new Map(Object.values(lessons).flatMap(l => l.words).map(w => [w[0], w])).values()]
  const vocab = (old: ExamQuestion[]): ExamQuestion[] => adaptiveOrder(words, w => w[0], history).slice(0, old.length).map((w, i) => {
    const right = meaning(w)
    const others = words.filter(o => o[0] !== w[0] && !sameSense(o[2], w[2]) && !sameSense(o[3], w[3]))
    const wrong = [...new Set(shuffle(others).map(meaning))].slice(0, 3)
    return { id: old[i].id, prompt: ask(w[0]), options: [right, ...wrong], correctIndex: 0, explanation: `${w[0]} — ${right}`, word: w[0] }
  })
  return { ...exam, sections: exam.sections.map(s => ({ ...s, questions: s.id === 'grammar' ? s.questions.map(parallel) : s.id === 'vocab' ? vocab(s.questions) : s.questions })) }
}
