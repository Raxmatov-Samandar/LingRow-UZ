// Milliy sertifikat: maqsad, imtihon sanasi, yozma ishlar va AI bahosi, sinov natijalari. Har akkaunt alohida, shu qurilmada
// (ball va bilim bahosi esa umumiy jadvallarda: store/steps.ts va lib/adaptive.ts orqali akkauntga yoziladi).
import { create } from 'zustand'
import { persist } from 'zustand/middleware'
import type { Tag } from '@/data/multilevel/types'
import type { MlMark } from '@/lib/api'
import type { Skill, Target } from '@/lib/multilevel'
import { useAuth } from '@/store/auth'

export interface Work { text?: string; mark?: MlMark; /** Baholangan matn — o'zgarmagan ish qayta baholanmaydi. */ marked?: string; at: number }
export interface CertState {
  target: Target
  /** Tanlangan sessiya (data/multilevel → SESSIONS). */
  session: string | null
  /** Kuniga necha daqiqa. */
  minutes: number
  /** Kalit: `v1-w2`, `v2-s3`. */
  work: Record<string, Work | undefined>
  /** Savol turi → [xato, jami]. */
  tags: Partial<Record<Tag, [wrong: number, total: number]>>
  /** Vaqtga sinov natijasi (75 dan). */
  mock: Partial<Record<Skill, { score: number; raw: number; at: number }>>
  /** Bugun bajarilgani. */
  day: { date: string; minutes: number; done: string[] }
}
export const today = () => new Date().toLocaleDateString('en-CA')
const FRESH: CertState = { target: 'B2', session: null, minutes: 30, work: {}, tags: {}, mock: {}, day: { date: '', minutes: 0, done: [] } }
interface Store { byUser: Record<string, CertState | undefined>; patch: (user: string, change: (s: CertState) => Partial<CertState>) => void }
const useStore = create<Store>()(persist(set => ({
  byUser: {},
  patch: (user, change) => set(s => { const own = { ...FRESH, ...s.byUser[user] }; return { byUser: { ...s.byUser, [user]: { ...own, ...change(own) } } } }),
}), { name: 'lr-multilevel' }))

const uid = () => useAuth.getState().user?.id ?? 'guest'
export function useCertState(): CertState {
  const user = useAuth(s => s.user?.id ?? 'guest')
  return useStore(s => s.byUser[user]) ?? FRESH
}
export const certNow = (): CertState => useStore.getState().byUser[uid()] ?? FRESH
export const setCert = (patch: Partial<CertState> | ((s: CertState) => Partial<CertState>)) => useStore.getState().patch(uid(), typeof patch === 'function' ? patch : () => patch)

export const saveWork = (id: string, work: Partial<Work>) => setCert(s => ({ work: { ...s.work, [id]: { ...s.work[id], ...work, at: Date.now() } } }))
export const countTags = (answers: { tag: Tag; ok: boolean }[]) => setCert(s => {
  const tags = { ...s.tags }
  for (const { tag, ok } of answers) { const [w, n] = tags[tag] ?? [0, 0]; tags[tag] = [w + (ok ? 0 : 1), n + 1] }
  return { tags }
})
export const addDone = (step: string, minutes: number) => setCert(s => {
  const day = s.day.date === today() ? s.day : { date: today(), minutes: 0, done: [] }
  return { day: day.done.includes(step) ? day : { ...day, minutes: day.minutes + minutes, done: [...day.done, step] } }
})
