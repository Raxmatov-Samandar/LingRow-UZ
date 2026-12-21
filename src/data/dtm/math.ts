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

/** 1-bo'lim rejasi; darsi tayyor bo'lmagan mavzu "tez orada" bilan chiqadi. */
export const MATH_SECTION_1: string[] = [
  'Natural sonlar ustida arifmetik amallar',
  "Bo'linish alomatlari. Tub ko'paytuvchilar. EKUB va EKUK",
  'Oddiy kasrlar ustida amallar',
  "O'nli kasrlar",
  "Oddiy va o'nli kasrlar birgalikda",
  "Cheksiz o'nli davriy kasrlar",
  'Musbat va manfiy sonlar ustida amallar',
  'Ifodalarni shakl almashtirish',
  "Bir o'zgaruvchili chiziqli tenglama",
  'Daraja va uning xossalari',
  'Birhadlar',
  "Ko'phadlarning yig'indisi va ayirmasi",
  "Ko'phad bilan birhadning ko'paytmasi",
  "Ko'phadni ko'paytuvchilarga ajratish",
  "Ko'phadlarning ko'paytmasi",
  "Yig'indi va ayirmaning kvadrati",
  "Yig'indi va ayirmaning kubi",
  'Kvadratlar ayirmasi',
  "Kublarning yig'indisi va ayirmasi",
  'Butun ifodalarni shakl almashtirish',
]

export const MATH_TOPICS = section1.topics as unknown as MathTopic[]
export const mathTopic = (n: number) => MATH_TOPICS.find(tp => tp.n === n)
