// =============================================================================
// Android app waitlist — public sign-up (/app) and the Dev Panel list.
// Table and join_waitlist(): supabase/migrations/0028_app_waitlist.sql, badge: 0029
// =============================================================================
import { supabase } from '@/lib/supabase'
import { isMockMode } from '@/lib/api'

export const WAITLIST_GOALS = ['ielts', 'dtm', 'general'] as const
export type WaitlistGoal = (typeof WAITLIST_GOALS)[number]

export interface WaitlistRow {
  id: string
  email: string
  name: string
  goal: WaitlistGoal
  wants_test: boolean
  lang: string
  source: string | null
  invited_at: string | null
  /** One of the first 100 places. */
  founding: boolean
  /** When the person got the "Birinchi a'zo" badge in the app. */
  badge_at: string | null
  created_at: string
}

export const isEmail = (s: string) => /^[^@\s,;<>"]+@[^@\s,;<>"]+\.[^@\s,;<>".]{2,}$/.test(s.trim())

const MOCK_KEY = 'lingrow-mock-waitlist'
const mockRows = (): WaitlistRow[] => JSON.parse(localStorage.getItem(MOCK_KEY) ?? '[]')
const saveMock = (rows: WaitlistRow[]) => localStorage.setItem(MOCK_KEY, JSON.stringify(rows))

export const waitlist = {
  async join(v: { name: string; email: string; goal: WaitlistGoal; wantsTest: boolean; lang: string; source: string | null }) {
    if (isMockMode) {
      const email = v.email.trim().toLowerCase()
      const rows = mockRows()
      const old = rows.find(r => r.email === email)
      saveMock(old
        ? rows.map(r => (r === old ? { ...r, wants_test: r.wants_test || v.wantsTest } : r))
        : [{
            id: crypto.randomUUID(), email, name: v.name.trim(), goal: v.goal, wants_test: v.wantsTest,
            lang: v.lang, source: v.source, invited_at: null,
            founding: rows.filter(r => r.founding).length < 100, badge_at: null, created_at: new Date().toISOString(),
          }, ...rows])
      return
    }
    const { error } = await supabase!.rpc('join_waitlist', {
      p_name: v.name, p_email: v.email, p_goal: v.goal,
      p_wants_test: v.wantsTest, p_lang: v.lang, p_source: v.source,
    })
    if (error) throw error
  },

  /** Admin only (RLS). */
  async list(): Promise<WaitlistRow[]> {
    if (isMockMode) return mockRows()
    const { data, error } = await supabase!.from('app_waitlist').select('*').order('created_at', { ascending: false })
    if (error) throw error
    return data ?? []
  },

  async setInvited(ids: string[], invited: boolean) {
    const invited_at = invited ? new Date().toISOString() : null
    if (isMockMode) return saveMock(mockRows().map(r => (ids.includes(r.id) ? { ...r, invited_at } : r)))
    const { error } = await supabase!.from('app_waitlist').update({ invited_at }).in('id', ids)
    if (error) throw error
  },

  async remove(id: string) {
    if (isMockMode) return saveMock(mockRows().filter(r => r.id !== id))
    const { error } = await supabase!.from('app_waitlist').delete().eq('id', id)
    if (error) throw error
  },
}
