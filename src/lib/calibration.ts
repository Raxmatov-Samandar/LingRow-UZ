// Savol qiyinligi (migratsiya 0044). Har savolga birinchi javob va model kutgan ehtimol serverga yoziladi; u yerda
// savol kutilganidan qancha qiyin (+) yoki oson (−) ekani hisoblanadi va shu yerda mavzular modeliga qo'llanadi.
// Javob kam bo'lsa tuzatish nol — hammasi avvalgidek ishlaydi. Ilovadagi nusxasi: lib/data/calibration.dart.
import { useEffect } from 'react'
import { create } from 'zustand'
import { persist } from 'zustand/middleware'
import { calibrationApi } from '@/lib/api'
import { useAuth } from '@/store/auth'

type Rows = Record<string, [ok: 0 | 1, expected: number]>
interface State {
  /** Hali yuborilmagan javoblar, akkaunt bo'yicha. */
  pending: Record<string, Rows>
  harder: Record<string, number>
  /** Tuzatishlar oxirgi marta qachon olingan. */
  at: number
}
const DAY = 86_400_000, CHUNK = 200, KEEP = 1000

export const useCalibration = create<State>()(persist((): State => ({ pending: {}, harder: {}, at: 0 }), { name: 'lr-calibration' }))

/** Ehtimolni qiyinlikka qarab siljitish: `harder` — logit, musbat bo'lsa to'g'ri javob ehtimoli kamayadi. */
export const tilt = (p: number, harder: number) => (!harder || p <= 0 || p >= 1 ? p : 1 / (1 + Math.exp(harder - Math.log(p / (1 - p)))))
export const harderBy = (item: string | undefined) => (item && useCalibration.getState().harder[item]) || 0

export function noteAnswer(item: string, ok: boolean, expected: number) {
  const user = useAuth.getState().user?.id
  if (!user || item.length > 80) return
  useCalibration.setState(s => {
    const own = s.pending[user] ?? {}
    if (own[item] || Object.keys(own).length >= KEEP) return s
    return { pending: { ...s.pending, [user]: { ...own, [item]: [ok ? 1 : 0, Math.round(expected * 1000) / 1000] } } }
  })
}

async function flush(user: string) {
  for (;;) {
    const rows = Object.entries(useCalibration.getState().pending[user] ?? {}).slice(0, CHUNK)
    if (!rows.length) return
    await calibrationApi.save(Object.fromEntries(rows))
    useCalibration.setState(s => ({ pending: { ...s.pending, [user]: Object.fromEntries(Object.entries(s.pending[user] ?? {}).filter(([k]) => !rows.some(r => r[0] === k))) } }))
  }
}

export function useCalibrationSync() {
  const user = useAuth(s => s.user?.id)
  useEffect(() => {
    if (!user) return
    let timer = 0
    const send = () => { window.clearTimeout(timer); timer = window.setTimeout(() => { flush(user).catch(() => { /* internet yoki migratsiya yo'q — keyinroq */ }) }, 5000) }
    const { at } = useCalibration.getState()
    if (Date.now() - at > DAY) calibrationApi.difficulty().then(harder => { if (harder) useCalibration.setState({ harder, at: Date.now() }) }).catch(() => {})
    send()
    const off = useCalibration.subscribe((s, old) => { if (s.pending[user] !== old.pending[user]) send() })
    window.addEventListener('online', send)
    return () => { window.clearTimeout(timer); off(); window.removeEventListener('online', send) }
  }, [user])
}
