// Tilmo'ning AI'siz javoblari. Lug'at, bilim bazasi va model birinchi savolda yuklanadi (~1 MB, siqilgan holda ~450 KB).
import { ruFor } from '@/data/vocabulary/ru'
import type { Bilim, Model, Tilmo } from './brain'
import type { Entry } from './words'

export type { Action, Answer, Ask, Lang, Learner, Meta, Quiz, Turn } from './brain'
let brain: Promise<Tilmo> | null = null
export function loadTilmo(): Promise<Tilmo> {
  brain ??= Promise.all([import('./brain'), import('@/data/vocabulary/dictionary.json'), import('@/data/tutor/bilim.json'), import('@/data/tutor/model.json')])
    .then(([b, dict, bilim, model]) => new b.Tilmo(dict.default as Entry[], bilim.default as unknown as Bilim, model.default as unknown as Model, ruFor))
  brain.catch(() => { brain = null })
  return brain
}
