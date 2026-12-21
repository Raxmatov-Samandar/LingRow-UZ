// DTM fan darslari (ingliz tili, ona tili) uchun umumiy tuzilma.
import type { BankQuestion } from './english'

export type LessonBlock =
  | { t: 'h' | 'p' | 'w'; x: string }
  | { t: 'l'; items: string[] }
  | { t: 'tb'; head: string[]; rows: string[][] }

export interface LessonExample { q: string; steps: string[]; answer: string }
export interface LessonPassage { title: string; text: string }
/** Matnli mavzularda har matnga o'z savollari; boshqalarida bitta guruh. */
export interface LessonGroup { passage?: LessonPassage; questions: BankQuestion[] }
export interface LessonTopic {
  id: string
  theory: LessonBlock[]
  examples: LessonExample[]
  groups: LessonGroup[]
}

export const topicQuestions = (tp: LessonTopic) => tp.groups.flatMap(g => g.questions)
