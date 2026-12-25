// Savollar tarixini akkaunt bilan birlashtiradi (word_memory, migratsiya 0041). Internet yoki migratsiya bo'lmasa jim ishlaydi.
import { useEffect } from 'react'
import { itemMemory } from '@/lib/api'
import { useMemory, type Memory } from '@/lib/adaptive'
import { useAuth } from '@/store/auth'
import { claimOldXp } from '@/store/progress'

const CHUNK = 400

function startSync(user: string): () => void {
  let stopped = false, timer = 0
  let known: Record<string, Memory> | null = null

  const push = async () => {
    if (stopped || !known) return
    const remote = known
    const fresh = Object.entries(useMemory.getState().byUser[user] ?? {})
      .filter(([k, m]) => k.length <= 80 && (!remote[k] || m[2] > remote[k][2])).slice(0, CHUNK)
    if (!fresh.length) return
    await itemMemory.save(Object.fromEntries(fresh))
    for (const [k, m] of fresh) remote[k] = m
    if (fresh.length === CHUNK) await push()
  }
  const schedule = () => {
    window.clearTimeout(timer)
    timer = window.setTimeout(() => { push().catch(() => { /* keyingi javobda qayta urinadi */ }) }, 2500)
  }
  const pull = async () => {
    const rows = await itemMemory.getAll()
    if (stopped || !rows) return
    known = { ...rows }
    useMemory.getState().merge(user, rows)
    schedule()
  }
  const retry = () => { if (known) schedule(); else pull().catch(() => {}) }

  claimOldXp()
  pull().catch(() => {})
  const off = useMemory.subscribe(schedule)
  window.addEventListener('online', retry)
  return () => { stopped = true; window.clearTimeout(timer); off(); window.removeEventListener('online', retry) }
}

export function useMemorySync() {
  const user = useAuth(s => s.user?.id)
  useEffect(() => (user ? startSync(user) : undefined), [user])
}
