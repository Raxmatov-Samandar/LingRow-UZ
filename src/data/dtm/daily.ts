// =============================================================================
// DTM kunlik isish: har mashqda 10 ta aralash savol (3 matematika, 3 ingliz tili,
// 2 ona tili, 2 tarix). `round` — mashq raqami: bir raqam doim bir xil savollarni
// beradi, savollar bank tugamaguncha takrorlanmaydi.
// =============================================================================
import type { QuizItem } from '@/components/dtm/QuizRunner'
import { ENGLISH_QUESTIONS } from './english'
import { ENGLISH_TOPICS } from './englishLessons'
import { HISTORY_QUESTIONS, shuffle } from './history'
import { MATH_TOPICS } from './math'
import { NATIVE_QUESTIONS } from './native'
import { NATIVE_TOPICS } from './nativeLessons'
import type { LessonTopic } from './lesson'

export const DAILY_SUBJECTS = ['math', 'english', 'native', 'history'] as const
export type DailySubject = (typeof DAILY_SUBJECTS)[number]
export type DailyItem = QuizItem & { subject: DailySubject }

type Raw = Omit<DailyItem, 'correct'> & { answer: number }

/** Dars savollari. Matnli mavzular (o'qish, cloze) savollari matnsiz tushunarsiz, shuning uchun olinmaydi. */
function fromLessons(subject: 'english' | 'native', topics: LessonTopic[], lang: 'en' | 'uz'): Raw[] {
  return topics.filter(tp => !tp.groups[0].passage).flatMap(tp => tp.groups[0].questions.map((q): Raw => ({
    ...q, note: q.note.replaceAll('**', ''), subject, lang, answer: 0, link: `/dtm/${subject}/${tp.id}`,
  })))
}

const BANKS: { per: number; items: Raw[] }[] = [
  { per: 3, items: MATH_TOPICS.flatMap(tp => tp.questions.map((q, i): Raw => ({
    id: `${tp.id}-${i}`, subject: 'math', math: true, q: q.prompt, options: q.options, answer: q.answer, note: q.explain,
    link: `/dtm/math/${tp.n}`,
  }))) },
  { per: 3, items: [
    ...ENGLISH_QUESTIONS.map((q): Raw => ({ ...q, subject: 'english', lang: 'en', answer: 0 })),
    ...fromLessons('english', ENGLISH_TOPICS, 'en'),
  ] },
  { per: 2, items: [
    ...NATIVE_QUESTIONS.map((q): Raw => ({ ...q, subject: 'native', answer: 0 })),
    ...fromLessons('native', NATIVE_TOPICS, 'uz'),
  ] },
  { per: 2, items: HISTORY_QUESTIONS.map((q): Raw => ({ id: q.id, subject: 'history', q: q.q, options: q.options, answer: q.answer, note: q.note })) },
]

/** Urug'li aralashtirish — bir xil seed doim bir xil tartib beradi. */
function permute<T>(a: readonly T[], seed: number): T[] {
  const out = [...a]
  let s = Math.imul(seed + 1, 0x9e3779b1)
  for (let i = out.length - 1; i > 0; i--) {
    s = (s + 0x6d2b79f5) | 0
    let x = Math.imul(s ^ (s >>> 15), 1 | s)
    x = (x + Math.imul(x ^ (x >>> 7), 61 | x)) ^ x
    const j = ((x ^ (x >>> 14)) >>> 0) % (i + 1)
    ;[out[i], out[j]] = [out[j], out[i]]
  }
  return out
}

export function dailySet(round: number): DailyItem[] {
  const picked = BANKS.flatMap(({ per, items }) => {
    const sets = Math.floor(items.length / per)
    const at = (round % sets) * per
    return permute(items, Math.floor(round / sets)).slice(at, at + per)
  })
  return shuffle(picked).map(({ answer, ...q }) => {
    const order = shuffle([0, 1, 2, 3])
    return { ...q, options: order.map(i => q.options[i]), correct: order.indexOf(answer) }
  })
}
