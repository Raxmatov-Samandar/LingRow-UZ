// Maqola o'quvchiga qanchalik mos (ilovadagi lib/data/article_fit.dart bilan bir xil qoida): matn so'zlarining 95 foizi
// tanish bo'lsa, qolgani gapdan tushuniladi. So'zlar ro'yxati oldindan hisoblangan: data/path/articles.json.
import profiles from '@/data/path/articles.json'
import { isDue, recall, type History, type Memory } from '@/lib/adaptive'
import { CURRICULUM, levelIndex } from '@/lib/path/levels'
import type { LessonLevel } from '@/types'

type Profile = { x: number; w: [word: string, count: number, rank: number, level: number][] }
const PROFILES = profiles as unknown as Record<string, Profile | undefined>

/** So'zni bilish ehtimoli: o'z tarixi bo'lsa — undan, aks holda daraja va so'zning ko'p ishlatilishiga qarab (`taught` — qaysi daraja mavzusidan). */
export function wordKnown(m: Memory | undefined, rank: number, taught: number, level: LessonLevel | undefined, doneShare: number, now: number): number {
  if (m) return Math.max(0.5, recall(m, now))
  const at = levelIndex(level), [from, to] = CURRICULUM[at].words, size = from + (to - from) * Math.max(0.25, doneShare)
  return Math.max(taught >= 0 && taught < at ? 0.92 : 0, 1 / (1 + Math.exp((rank - size * 1.15) / (size * 0.2))))
}

export interface ArticleFit { coverage: number; review: string[]; score: number }

/** `doneShare` — hozirgi darajaning yopilgan bloklari ulushi. O'z maqolasi (profil yo'q) — null. */
export function articleFit(id: string, level: LessonLevel | undefined, doneShare: number, history: History, read: boolean, now = Date.now()): ArticleFit | null {
  const a = PROFILES[id]
  if (!a) return null
  let total = a.x, sum = a.x * 0.2
  const review: string[] = []
  for (const [w, n, rank, taught] of a.w) {
    const m = history[w]
    const p = wordKnown(m, rank, taught, level, doneShare, now)
    total += n
    sum += n * p
    if (m && isDue(m, now)) review.push(w)
  }
  const coverage = total ? sum / total : 1, gap = coverage - 0.95
  return { coverage, review, score: -Math.abs(gap) * (gap < 0 ? 1.6 : 1) + 0.006 * Math.min(5, review.length) - (read ? 1 : 0) }
}
