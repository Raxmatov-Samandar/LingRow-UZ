// =============================================================================
// Android app waitlist — the Dev Panel list. Sign-up closed when the app opened
// on Google Play (2026-12-22); the rows stay for the bonus.
// Table and join_waitlist(): supabase/migrations/0028_app_waitlist.sql, badge: 0029
// =============================================================================
import { supabase } from '@/lib/supabase'
import { isMockMode } from '@/lib/api'

export interface WaitlistRow {
  id: string
  email: string
  name: string
  goal: 'ielts' | 'dtm' | 'general'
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

const MOCK_KEY = 'lingrow-mock-waitlist'
const mockRows = (): WaitlistRow[] => JSON.parse(localStorage.getItem(MOCK_KEY) ?? '[]')
const saveMock = (rows: WaitlistRow[]) => localStorage.setItem(MOCK_KEY, JSON.stringify(rows))

export const waitlist = {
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
