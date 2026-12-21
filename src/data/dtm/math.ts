// =============================================================================
// DTM Matematika — mavzuma-mavzu darslar: qoida, yechilgan misollar, 10 ta test.
// Ma'lumot: src/data/dtm/math/<bo'lim>.json — generator scripts/math/make_math.py
// (javoblar va sonli tengliklarni o'zi hisoblab tekshiradi).
// =============================================================================
import section1 from './math/1.json'

export type MathBlock =
  | { t: 'h' | 'p' | 'w' | 'f'; x: string }
  | { t: 'l'; items: string[] }
  | { t: 'tb'; head: string[]; rows: string[][] }

export interface MathExample { prompt: string; steps: string[]; answer: string }
export interface MathQuestion { prompt: string; options: string[]; answer: number; explain: string }
export interface MathTopic {
  id: string
  n: number
  title: string
  theory: MathBlock[]
  examples: MathExample[]
  questions: MathQuestion[]
}

/** Butun kurs rejasidagi mavzular soni. */
export const MATH_PLANNED = 107

export const MATH_TOPICS = section1.topics as unknown as MathTopic[]
export const mathTopic = (n: number) => MATH_TOPICS.find(tp => tp.n === n)
