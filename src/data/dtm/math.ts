// =============================================================================
// DTM Matematika — mavzuma-mavzu darslar: qoida, yechilgan misollar, 10 ta test.
// Ma'lumot: src/data/dtm/math/<bo'lim>.json — generator scripts/math/make_math.py
// (javoblar va sonli tengliklarni o'zi hisoblab tekshiradi).
// =============================================================================
import section1 from './math/1.json'
import section2 from './math/2.json'
import section3 from './math/3.json'
import section4 from './math/4.json'
import section7 from './math/7.json'
const section5 = import.meta.glob('./math/5.json', { eager: true, import: 'default' })

export type MathBlock =
  | { t: 'h' | 'p' | 'w' | 'f'; x: string }
  | { t: 'l'; items: string[] }
  | { t: 'tb'; head: string[]; rows: string[][] }
  | MathGraphBlock
  | MathCircleBlock

/** Funksiya grafiklari: nuqtalar generatorda hisoblangan, `dots` — belgilab ko'rsatiladigan nuqtalar,
 *  `pts` dagi null — grafik uziladigan joy, `asym` — vertikal asimptotalar,
 *  `pi` — x o'qining birligi π/2 (hamma x lar shu birlikda),
 *  `fill` — birinchi chiziq bilan ikkinchisi (yoki Ox) orasidagi bo'yalgan qism chegaralari. */
export interface MathGraphBlock {
  t: 'g'
  xr: [number, number]
  yr: [number, number]
  lines: { x: string; pts: ([number, number] | null)[] }[]
  dots: [number, number][]
  asym?: number[]
  pi?: boolean
  fill?: [number, number]
}

/** Birlik aylana: [gradus, yozuv]. */
export interface MathCircleBlock { t: 'c'; pts: [number, string][] }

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

export const MATH_SECTIONS = [section1, section2, section3, section4, ...Object.values(section5), section7] as unknown as { section: number; topics: MathTopic[] }[]
export const MATH_TOPICS = MATH_SECTIONS.flatMap(s => s.topics)
export const mathTopic = (n: number) => MATH_TOPICS.find(tp => tp.n === n)
