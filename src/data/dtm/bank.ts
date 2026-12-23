// =============================================================================
// DTM umumiy savollar banki — to'rt fan bo'yicha. Kunlik mashq va mock shu yerdan
// oladi. Matnli savollar (o'qish, cloze) matnsiz tushunarsiz, shuning uchun yo'q.
// =============================================================================
import type { QuizItem } from '@/components/dtm/QuizRunner'
import { ENGLISH_QUESTIONS } from './english'
import { ENGLISH_TOPICS } from './englishLessons'
import { HISTORY_QUESTIONS, shuffle } from './history'
import type { LessonTopic } from './lesson'
import { MATH_TOPICS } from './math'
import { FIRST_LITERATURE, NATIVE_QUESTIONS } from './native'
import { NATIVE_TOPICS } from './nativeLessons'

export const DTM_SUBJECTS = ['math', 'english', 'native', 'history'] as const
export type DtmSubject = (typeof DTM_SUBJECTS)[number]
/** `topic` — mavzular modelidagi nomi (lib/dtmModel.ts). */
export type DtmItem = QuizItem & { subject: DtmSubject; topic?: string }
/** `core` — majburiy blokka mos: ona tilida adabiyotsiz, tarixda faqat O'zbekiston tarixi. */
export type BankItem = Omit<DtmItem, 'correct'> & { answer: number; core: boolean }

const fromLessons = (subject: 'english' | 'native', topics: LessonTopic[], lang: 'en' | 'uz') =>
  topics.filter(tp => !tp.groups[0].passage).flatMap(tp => tp.groups[0].questions.map((q): BankItem => ({
    ...q, note: q.note.replaceAll('**', ''), subject, lang, answer: 0, core: tp.id !== 'adabiyot', topic: `${subject}-${tp.id}`, link: `/dtm/${subject}/${tp.id}`,
  })))

export const BANK: Record<DtmSubject, BankItem[]> = {
  math: MATH_TOPICS.flatMap(tp => tp.questions.map((q, i): BankItem => ({
    id: `${tp.id}-${i}`, subject: 'math', math: true, q: q.prompt, options: q.options, answer: q.answer, note: q.explain,
    core: true, topic: tp.id, link: `/dtm/math/${tp.n}`,
  }))),
  english: [
    ...ENGLISH_QUESTIONS.map((q): BankItem => ({ ...q, subject: 'english', topic: 'english-mixed', lang: 'en', answer: 0, core: true })),
    ...fromLessons('english', ENGLISH_TOPICS, 'en'),
  ],
  native: [
    ...NATIVE_QUESTIONS.map((q, i): BankItem => ({ ...q, subject: 'native', topic: i < FIRST_LITERATURE ? 'native-mixed' : 'native-adabiyot', answer: 0, core: i < FIRST_LITERATURE })),
    ...fromLessons('native', NATIVE_TOPICS, 'uz'),
  ],
  history: HISTORY_QUESTIONS.map((q): BankItem => ({
    id: q.id, subject: 'history', topic: `history-${q.topic}`, q: q.q, options: q.options, answer: q.answer, note: q.note, core: !q.topic.endsWith('World'),
  })),
}

/** Variantlarni aralashtirib, ekranga tayyorlaydi. */
export function toItem({ answer, core: _core, ...q }: BankItem): DtmItem {
  const order = shuffle([0, 1, 2, 3])
  return { ...q, options: order.map(i => q.options[i]), correct: order.indexOf(answer) }
}

export type SubjectTally = Partial<Record<DtmSubject, { correct: number; total: number }>>

/** Fanlar bo'yicha hisob — natija ekrani va "Mening progressim" uchun. */
export function tally(items: readonly { subject: DtmSubject }[], right: readonly boolean[]): SubjectTally {
  const out: SubjectTally = {}
  items.forEach(({ subject }, i) => {
    const cur = out[subject] ?? { correct: 0, total: 0 }
    out[subject] = { correct: cur.correct + (right[i] ? 1 : 0), total: cur.total + 1 }
  })
  return out
}
