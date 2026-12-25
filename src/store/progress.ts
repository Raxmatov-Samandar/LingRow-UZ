// =============================================================================
// XP va saqlangan so'zlar — hisobniki: ilova va hamma brauzer bitta sonni ko'radi (word_memory, 0041).
//   - `#xp:<qurilma>` — shu qurilmada yig'ilgan XP (4-o'rinda). Jami XP — hamma qurilmalar yig'indisi,
//     shuning uchun internetsiz ikki joyda ishlansa ham hech biri yo'qolmaydi va ikki marta sanalmaydi;
//   - `#saved:<so'z>` — 1 saqlangan, 0 olib tashlangan; oxirgi o'zgarish qoladi.
// Ilovadagi nusxasi: lib/data/account_rows.dart — qoidani o'zgartirsangiz ikkalasida o'zgartiring.
// =============================================================================
import { historyNow, saveMemory, XP_PREFIX, type History, type Memory } from '@/lib/adaptive'

const SAVED = '#saved:'
const DEVICE_KEY = 'lr-xp-device'

function device(): string {
  let id = localStorage.getItem(DEVICE_KEY)
  if (!id) {
    id = Array.from(crypto.getRandomValues(new Uint8Array(6)), b => b.toString(16).padStart(2, '0')).join('')
    localStorage.setItem(DEVICE_KEY, id)
  }
  return id
}

/** Vaqt doim oldinga yuradi: bir lahzadagi ikki o'zgarishning ikkinchisi ham yoziladi. */
const row = (value: number, before?: Memory): Memory => [1, 1, Math.max(Date.now(), (before?.[2] ?? 0) + 1), value, 0]

export function addXp(n: number) {
  if (n <= 0) return
  const key = XP_PREFIX + device(), before = historyNow()[key]
  saveMemory({ [key]: row((before?.[3] ?? 0) + Math.round(n), before) })
}

/** DTM mavzusi birinchi marta o'tilganda (75%). */
export const TOPIC_XP = 20

export function xpOf(history: History): number {
  let sum = 0
  for (const k in history) if (k.startsWith(XP_PREFIX)) sum += history[k][3]
  return sum
}

export function savedWordsOf(history: History): Set<string> {
  const out = new Set<string>()
  for (const k in history) if (k.startsWith(SAVED) && history[k][3] > 0) out.add(k.slice(SAVED.length))
  return out
}

export function setSavedWord(word: string, on: boolean) {
  const key = SAVED + word
  if (key.length <= 80) saveMemory({ [key]: row(on ? 1 : 0, historyNow()[key]) })
}

/** Ilgari XP brauzerniki edi (`lr-progress`): birinchi kirgan hisobga bir marta o'tadi. */
export function claimOldXp() {
  const raw = localStorage.getItem('lr-progress')
  if (!raw) return
  localStorage.removeItem('lr-progress')
  try {
    const { state, version } = JSON.parse(raw) as { state?: { xp?: number }; version?: number }
    // 1-versiyagacha har hisob 965 namunaviy XP bilan boshlanardi.
    addXp((state?.xp ?? 0) - (version ? 0 : 965))
  } catch { /* buzilgan yozuv */ }
}
