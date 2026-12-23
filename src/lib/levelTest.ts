// Ochiq daraja testi (/daraja-testi, /ru/test-urovnya, /en/level-test): akkauntsiz ishlanadi, natija shu qurilmada turadi
// va ro'yxatdan o'tilganda akkauntga o'tadi (daraja, zaif mavzular, savollar tarixi).
import { useEffect } from 'react'
import { create } from 'zustand'
import { persist } from 'zustand/middleware'
import seo from '@/data/seo.json'
import type { Lang } from '@/i18n'
import { useMemory } from '@/lib/adaptive'
import { levelTestStats } from '@/lib/api'
import { useAuth } from '@/store/auth'
import type { LessonLevel } from '@/types'

export const LEVEL_NAMES = ['A1', 'A2', 'B1', 'B2', 'C1'] as const
export type LevelName = (typeof LEVEL_NAMES)[number]
/** O'tilgan bosqichlar soni (0–5) → daraja. 0 — hali A1 ham emas, lekin o'qish A1 dan boshlanadi. */
export const levelName = (passed: number): LevelName => LEVEL_NAMES[Math.max(0, passed - 1)]
export const lessonLevel = (passed: number): LessonLevel => (passed >= 4 ? 'advanced' : passed >= 2 ? 'intermediate' : passed >= 1 ? 'elementary' : 'beginner')
export const parseLevel = (s: string | undefined): LevelName | null => LEVEL_NAMES.find(l => l.toLowerCase() === s?.toLowerCase()) ?? null

export const LANGS: Lang[] = ['uz', 'ru', 'en']
export const testPath = (lang: Lang, level?: LevelName) => `${seo.levelTest[lang].path}${level ? `/${level.toLowerCase()}` : ''}`
export const pathLang = (pathname: string): Lang => LANGS.find(l => l !== 'uz' && pathname.startsWith(`/${l}/`)) ?? 'uz'
export const shareUrl = (lang: Lang, level: LevelName) => seo.site + testPath(lang, level)
export const shareText = (lang: Lang, level: LevelName) => seo.levelTest[lang].shareTitle.replace('{level}', level)
export const shareImage = (lang: Lang, level: LevelName) => `/og/daraja-${level.toLowerCase()}-${lang}.jpg`

export interface Mistake { id: string; prompt: string; options: string[]; answer: string; picked?: string; explanation: string }
export interface LevelResult {
  passed: number
  /** Har daraja ehtimoli: [A1 gacha, A1, …, C1]. */
  shares: number[]
  correct: number; total: number
  /** Xato qilingan mavzular, pastki darajadagisi birinchi. */
  weak: string[]
  mistakes: Mistake[]
  at: number
  /** Natija qo'shilgan akkaunt. */
  owner?: string
}
interface State { result: LevelResult | null; save: (r: LevelResult) => void; clear: () => void }
export const useLevelTest = create<State>()(persist(set => ({
  result: null,
  save: result => set({ result }),
  clear: () => set({ result: null }),
}), { name: 'lr-level-test' }))

/** Qo'shni daraja ham chorakdan ko'p ehtimol bilan mumkin bo'lsa — "ikki daraja oralig'ida". */
export function between({ passed, shares }: LevelResult): LevelName | null {
  if (!passed) return null
  const next = [passed - 1, passed + 1].filter(i => i >= 1 && i <= 5).sort((a, b) => shares[b] - shares[a])[0]
  return shares[next] >= 0.25 ? levelName(next) : null
}

export type LevelEvent = 'shared_visit' | 'start' | 'finish' | 'share' | 'signup'
/** Faqat umumiy son (kun, til, daraja) — kimligi yozilmaydi. */
export const countLevelTest = (event: LevelEvent, lang: Lang, level?: LevelName) => { void levelTestStats.count(event, lang, level).catch(() => {}) }

const FRESH = 30 * 86_400_000
/** Yangi akkaunt (yoki darajasi hali belgilanmagani) shu qurilmadagi test natijasini oladi. */
export function useAdoptLevelTest(lang: Lang) {
  const user = useAuth(s => s.user), needs = useAuth(s => s.needsOnboarding), level = useAuth(s => s.onboarding.level), setLevel = useAuth(s => s.setLevel)
  const result = useLevelTest(s => s.result), save = useLevelTest(s => s.save)
  useEffect(() => {
    if (!user || user.role === 'parent' || !result || result.owner || (!needs && level) || Date.now() - result.at > FRESH) return
    const { byUser, merge } = useMemory.getState()
    if (byUser.guest) {
      merge(user.id, byUser.guest)
      useMemory.setState(s => ({ byUser: { ...s.byUser, guest: {} } }))
    }
    save({ ...result, owner: user.id })
    // Ro'yxatdan endi o'tgan bo'lsa, darajani savollar oynasida o'zi tasdiqlaydi.
    if (!needs) setLevel(lessonLevel(result.passed))
    countLevelTest('signup', lang, levelName(result.passed))
  }, [user, needs, level, result, save, setLevel, lang])
}
