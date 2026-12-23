// Milliy sertifikat (Multilevel) varianti. Format BMBA test tafsilotidan (gov.uz/uzbmb, 2025–2026): Listening 6 qism / 35 savol,
// Reading 5 qism / 35 savol, Writing 3 topshiriq, Speaking 8 savol. Matn va savollar — LingRow'niki.

/** Savol nimani tekshiradi — xatolar shu bo'yicha guruhlanadi. */
export type Tag = 'paraphrase' | 'distractor' | 'inference' | 'gist' | 'detail' | 'spelling' | 'linking' | 'notgiven'
export interface Item {
  n: number
  /** Savol yoki gap; bo'sh joy — `___`. Moslashtirishda — so'zlovchi yoki joy nomi. */
  q: string
  /** Variantlar, birinchisi to'g'ri (ekranda aralashtiriladi). Bo'lmasa — yozma javob yoki `bank` dan tanlash. */
  o?: string[]
  /** Yozma javobning qabul qilinadigan shakllari yoki bankdagi harf yoki T / F / N. */
  a?: string[]
  why: string
  tag: Tag
}
export interface Line { s: 'A' | 'B'; t: string }
/** Xarita: yo'llar [x, y, w, h], belgilar [harf, x, y], tayyor nomlar [matn, x, y]. */
export interface MapData { roads: [number, number, number, number][]; marks: [string, number, number][]; names: [string, number, number][]; lake?: [number, number, number, number] }
export interface ObjectivePart {
  /** Har biri ikki marta eshittiriladi. */
  audio?: { items: number[]; lines: Line[] }[]
  title?: string
  /** Paragraflar; `label` — sarlavha topiladigan xatboshi yoki e'lon raqami. */
  text?: { label?: string; t: string }[]
  bank?: { k: string; t: string }[]
  map?: MapData
  /** Bo'sh joylar bitta yaxlit konspektda: `{31}` — savol o'rni. */
  notes?: string
  items: Item[]
}
export interface WritingTask { prompt: string; model: string; phrases: string[] }
export interface Variant {
  id: string
  l1: ObjectivePart; l2: ObjectivePart; l3: ObjectivePart; l4: ObjectivePart; l5: ObjectivePart; l6: ObjectivePart
  r1: ObjectivePart; r2: ObjectivePart; r3: ObjectivePart; r4: ObjectivePart; r5: ObjectivePart
  writing: { email: string; w1: WritingTask; w2: WritingTask; w3: WritingTask }
  speaking: {
    s1: string[]
    s2: { pictures: [src: string, alt: string][]; questions: string[] }
    s3: string[]
    s4: { topic: string; for: string[]; against: string[] }
  }
}
