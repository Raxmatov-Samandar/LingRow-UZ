// =============================================================================
// DTM kunlik isish: har mashqda 10 ta aralash savol, o'quvchiga moslab. Har fandan kamida
// bittasi bor, qolgan 6 tasi ko'proq xato qilinayotgan fanlarga ketadi (tarix bo'lmasa
// 3 matematika, 3 ingliz tili, 2 ona tili, 2 tarix). Fan ichida avval xato qilingan va
// vaqti kelgan savollar qaytadi, qolgani — hali ko'rilmaganlari, zaif mavzulardan ko'proq.
// =============================================================================
import { adaptiveOrder, itemKey, type History } from '@/lib/adaptive'
import { BANK, DTM_SUBJECTS, toItem, type DtmItem, type DtmSubject } from './bank'
import { shuffle } from './history'
import { topicBoost } from '@/lib/dtmModel'

const EXTRA: Record<DtmSubject, number> = { math: 2, english: 2, native: 1, history: 1 }
const TOTAL = 10

/** Fanlar bo'yicha savollar soni: ulush = odatiy og'irlik × xato ulushi (eng katta qoldiq usuli). */
export function dailyShares(history: History): Record<DtmSubject, number> {
  const weight = DTM_SUBJECTS.map(s => {
    let reps = 0, lapses = 0
    for (const q of BANK[s]) {
      const m = history[itemKey('dtm', q.id)]
      if (m) { reps += m[3]; lapses += m[4] }
    }
    return EXTRA[s] * (lapses + 2) / (reps + 6)
  })
  const sum = weight.reduce((a, b) => a + b, 0), free = TOTAL - DTM_SUBJECTS.length
  const raw = weight.map(w => w / sum * free), n = raw.map(Math.floor)
  const rest = raw.map((r, i) => [r - n[i], i]).sort((a, b) => b[0] - a[0])
  for (let k = 0; n.reduce((a, b) => a + b, 0) < free; k++) n[rest[k][1]]++
  return Object.fromEntries(DTM_SUBJECTS.map((s, i) => [s, n[i] + 1])) as Record<DtmSubject, number>
}

export function dailySet(history: History): DtmItem[] {
  const n = dailyShares(history)
  return shuffle(DTM_SUBJECTS.flatMap(s => adaptiveOrder(BANK[s], q => itemKey('dtm', q.id), history, undefined, q => topicBoost(history, q.topic)).slice(0, n[s]))).map(toItem)
}
