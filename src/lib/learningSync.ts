// =============================================================================
// O'quv natijalarini akkaunt bilan sinxronlash (migratsiya 0040).
//   - qurilma birinchi: natija darhol localStorage'ga tushadi, server — nusxa;
//   - kirganda serverdagi natijalar qo'shiladi, har qadamda eng yaxshisi qoladi;
//   - bitta qurilmada boshqa akkaunt kirsa, avvalgisining natijalari ajratib qo'yiladi.
// Migratsiya qo'llanmagan yoki internet yo'q bo'lsa jim ishlaydi: hammasi qurilmada qoladi.
// =============================================================================
import { useEffect } from 'react'
import { learningProgress } from '@/lib/api'
import { useAuth } from '@/store/auth'
import { useDtmPast } from '@/store/dtmPast'
import { useHistorySchool } from '@/store/historySchool'
import { useEnglishLessons, useMathLessons, useNativeLessons } from '@/store/mathLessons'
import { isBetter, useSteps } from '@/store/steps'

type Rows = Record<string, { correct: number; total: number; at?: string }>

/** Serverdan kelgan natijada sana yo'q: '' — "oxirgi faol fan" tanlashda eng eski hisoblanadi. */
const dated = (rows: Rows) => Object.fromEntries(Object.entries(rows).map(([id, r]) => [id, { at: '', ...r }]))

/** Prefiks → store. '' — yo'l qadamlari (id ichida prefiksi bor: "lesson:beg-01"). */
const STORES: { prefix: string; read: () => Rows; write: (rows: Rows) => void; subscribe: (f: () => void) => () => void }[] = [
  { prefix: '', read: () => useSteps.getState().results, write: r => useSteps.setState({ results: dated(r) }), subscribe: useSteps.subscribe },
  { prefix: 'math:', read: () => useMathLessons.getState().results, write: r => useMathLessons.setState({ results: dated(r) }), subscribe: useMathLessons.subscribe },
  { prefix: 'english:', read: () => useEnglishLessons.getState().results, write: r => useEnglishLessons.setState({ results: dated(r) }), subscribe: useEnglishLessons.subscribe },
  { prefix: 'native:', read: () => useNativeLessons.getState().results, write: r => useNativeLessons.setState({ results: dated(r) }), subscribe: useNativeLessons.subscribe },
  { prefix: 'history:', read: () => useHistorySchool.getState().results, write: r => useHistorySchool.setState({ results: dated(r) }), subscribe: useHistorySchool.subscribe },
  { prefix: 'past:', read: () => useDtmPast.getState().best, write: r => useDtmPast.setState({ best: r }), subscribe: useDtmPast.subscribe },
]
const PREFIXES = STORES.map(s => s.prefix).filter(Boolean)

function readAll(): Rows {
  const all: Rows = {}
  for (const s of STORES) for (const [id, r] of Object.entries(s.read())) all[s.prefix + id] = { correct: r.correct, total: r.total, at: r.at }
  return all
}

function writeAll(rows: Rows) {
  for (const s of STORES) {
    const own = Object.entries(rows).filter(([id]) => (s.prefix ? id.startsWith(s.prefix) : !PREFIXES.some(p => id.startsWith(p))))
    s.write(Object.fromEntries(own.map(([id, r]) => [id.slice(s.prefix.length), r])))
  }
}

const OWNER_KEY = 'lr-learning-owner'
const stashKey = (userId: string) => `lr-learning:${userId}`

/** Qurilmadagi natijalar egasi almashsa, eskisini saqlab, yangisinikini tiklaydi. */
function claimDevice(userId: string) {
  const owner = localStorage.getItem(OWNER_KEY)
  if (owner === userId) return
  if (owner) {
    localStorage.setItem(stashKey(owner), JSON.stringify(readAll()))
    let own: Rows = {}
    try { own = JSON.parse(localStorage.getItem(stashKey(userId)) ?? '{}') as Rows } catch { /* buzilgan nusxa */ }
    writeAll(own)
    localStorage.removeItem(stashKey(userId))
  }
  localStorage.setItem(OWNER_KEY, userId)
}

const PUSH_DELAY = 1500
const CHUNK = 400

function startSync(userId: string): () => void {
  let stopped = false
  let timer = 0
  /** Serverda borligi ma'lum natijalar; null — hali o'qilmagan (yozilmaydi). */
  let remote: Rows | null = null

  const push = async () => {
    if (stopped || !remote) return
    const known = remote
    // Jadval shartiga mos kelmagan bitta qator butun to'plamni qaytarib yuborardi — ular tashlab ketiladi.
    const valid = ([id, r]: [string, Rows[string]]) => id.length <= 80 && r.total > 0 && r.total <= 1000 && r.correct <= r.total
    const fresh = Object.entries(readAll()).filter(e => valid(e) && isBetter(e[1], known[e[0]])).slice(0, CHUNK)
    if (!fresh.length) return
    await learningProgress.save(Object.fromEntries(fresh))
    for (const [id, r] of fresh) known[id] = r
    if (fresh.length === CHUNK) await push()
  }
  const schedule = () => {
    window.clearTimeout(timer)
    timer = window.setTimeout(() => { push().catch(() => { /* keyingi natijada qayta urinadi */ }) }, PUSH_DELAY)
  }

  const pull = async () => {
    const rows = await learningProgress.getAll()
    if (stopped || !rows) return
    remote = rows
    const local = readAll()
    if (Object.entries(rows).some(([id, r]) => isBetter(r, local[id]))) {
      const merged = { ...local }
      for (const [id, r] of Object.entries(rows)) if (isBetter(r, merged[id])) merged[id] = r
      writeAll(merged)
    }
    schedule()
  }

  claimDevice(userId)
  const retry = () => { if (remote) schedule(); else pull().catch(() => {}) }
  pull().catch(() => {})
  const offs = STORES.map(s => s.subscribe(schedule))
  window.addEventListener('online', retry)
  return () => {
    stopped = true
    window.clearTimeout(timer)
    offs.forEach(off => off())
    window.removeEventListener('online', retry)
  }
}

/** App ichida bir marta: natijalar sinxroni va profildagi yangi daraja (uni ilova ham o'zgartiradi). */
export function useLearningSync() {
  const userId = useAuth(s => s.user?.id)
  const refreshOnboarding = useAuth(s => s.refreshOnboarding)
  useEffect(() => {
    if (!userId) return
    void refreshOnboarding()
    return startSync(userId)
  }, [userId, refreshOnboarding])
}
