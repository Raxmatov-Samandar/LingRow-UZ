// =============================================================================
// DTM kunlik isish: har mashqda 10 ta aralash savol (3 matematika, 3 ingliz tili,
// 2 ona tili, 2 tarix). `round` — mashq raqami: bir raqam doim bir xil savollarni
// beradi, savollar bank tugamaguncha takrorlanmaydi.
// =============================================================================
import { BANK, toItem, type DtmItem, type DtmSubject } from './bank'
import { shuffle } from './history'

const PER: [DtmSubject, number][] = [['math', 3], ['english', 3], ['native', 2], ['history', 2]]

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

export function dailySet(round: number): DtmItem[] {
  return shuffle(PER.flatMap(([subject, per]) => {
    const items = BANK[subject]
    const sets = Math.floor(items.length / per)
    const at = (round % sets) * per
    return permute(items, Math.floor(round / sets)).slice(at, at + per)
  })).map(toItem)
}
