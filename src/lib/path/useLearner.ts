// O'quvchining hozirgi holati: zaif mavzular, takrorlanadigan so'zlar, unga mos maqola. Hammasi umumiy tarixdan.
import { useMemo } from 'react'
import evidence from '@/data/path/evidence.json'
import { isDue, recall, useMemory, type History } from '@/lib/adaptive'
import { articleFit, type ArticleFit } from '@/lib/articleFit'
import { dueSlips } from '@/lib/practice'
import { weakSpots, type WeakSpot } from '@/lib/skills'
import { CURRICULUM, findBlock, levelIndex } from '@/lib/path/levels'
import { useActivity } from '@/store/activity'
import { useAuth } from '@/store/auth'
import { useSteps } from '@/store/steps'
import type { LessonLevel } from '@/types'

const NONE: History = {}
export const useHistory = (): History => {
  const user = useAuth(s => s.user?.id ?? 'guest')
  return useMemory(s => s.byUser[user]) ?? NONE
}

const EXTRA: Record<string, string[] | undefined> = evidence.extra
/** Mavzu nomi (dars nomlari o'zbekcha); saytda yo'q mavzu — null (masalan, ilovadagi talaffuz darslari). */
export const lessonTitle = (id: string) => findBlock(id)?.block.grammar ?? EXTRA[id]?.[0] ?? null

export function dueWords(history: History, now = Date.now()): string[] {
  return Object.entries(history).filter(([k, m]) => !k.startsWith('#') && isDue(m, now))
    .sort((a, b) => recall(a[1], now) - recall(b[1], now)).map(([k]) => k)
}

export interface Learner { weak: (WeakSpot & { title: string })[]; slips: number; words: string[] }
export function useLearner(): Learner {
  const history = useHistory()
  return useMemo(() => ({
    weak: weakSpots(history).flatMap(w => { const title = lessonTitle(w.lesson); return title ? [{ ...w, title }] : [] }),
    slips: dueSlips(history),
    words: dueWords(history),
  }), [history])
}

/** Hozirgi darajaning o'tilgan bloklari ulushi: so'z boyligini baholashda ishlatiladi. */
export function useDoneShare(): number {
  const level = useAuth(s => s.onboarding.level), results = useSteps(s => s.results)
  const blocks = CURRICULUM[levelIndex(level)].blocks
  return blocks.filter(b => results[`lesson:${b.id}`]).length / blocks.length
}

/** Maqolalarning shu o'quvchiga mosligi. */
export function useArticleFit(): (id: string) => ArticleFit | null {
  const history = useHistory()
  const level = useAuth(s => s.onboarding.level) as LessonLevel | undefined
  const events = useActivity(s => s.events)
  const share = useDoneShare()
  return useMemo(() => {
    const read = new Set(events.filter(e => e.kind === 'article_read').map(e => e.meta?.id))
    const cache = new Map<string, ArticleFit | null>()
    return id => { if (!cache.has(id)) cache.set(id, articleFit(id, level, share, history, read.has(id))); return cache.get(id)! }
  }, [history, level, events, share])
}

/** Tilmo (AI) uchun eslatma: javob daraja va zaif joylarga moslanadi. Ism va boshqa shaxsiy ma'lumot yo'q. */
export function learnerNote(level: string | undefined, { weak, words }: Learner): string {
  if (!level && !weak.length && !words.length) return ''
  return `[Learner profile — use it silently to pick level, examples and practice; never quote it. Level: ${level ?? 'unknown'}.`
    + (weak.length ? ` Weak grammar topics: ${weak.slice(0, 3).map(w => w.title).join('; ')}.` : '')
    + (words.length ? ` Words being forgotten (reuse them naturally): ${words.slice(0, 6).join(', ')}.` : '') + ']'
}
