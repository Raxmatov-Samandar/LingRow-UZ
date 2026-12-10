// =============================================================================
// Foydalanuvchi fikrlari — ochiq sahifa /r/:id (QR shu yerga olib keladi).
// Jadval va get_review(): supabase/migrations/0034_app_reviews.sql. Fikr ilovada yoziladi.
// =============================================================================
import { supabase } from '@/lib/supabase'
import { isMockMode } from '@/lib/api'

export interface PublicReview {
  id: string
  name: string
  avatar_url: string | null
  rating: number
  body: string
  created_at: string
  /** Shu foydalanuvchining ko'rinadigan fikrlari soni. */
  reviews: number
}

export const SITE = 'https://ling-row.uz'
export const reviewUrl = (id: string) => `${SITE}/r/${id}`

const MOCK: PublicReview = {
  id: 'demo',
  name: 'Aziz',
  avatar_url: null,
  rating: 5,
  body:
    "LingRow bilan har kuni 20 daqiqa shug'ullanib, uch oyda IELTS'dan 6.5 oldim. Darslar qisqa, AI esa yozganlarimni darhol tekshiradi.\n\nQulay, tushunarli va rostdan natija beradi.",
  created_at: new Date().toISOString(),
  reviews: 1,
}

export async function getReview(id: string): Promise<PublicReview | null> {
  if (isMockMode || !supabase) return id === 'demo' ? MOCK : null
  if (!/^[0-9a-f-]{36}$/i.test(id)) return null
  const { data, error } = await supabase.rpc('get_review', { p_id: id })
  if (error) throw error
  return (data as PublicReview | null) ?? null
}

// ---------------------------------------------------------------------------
// Dev Panel → Fikrlar: hamma fikrlar (RLS: is_dev_admin), yashirish / o'chirish.
// ---------------------------------------------------------------------------
export interface AdminReviewRow {
  id: string
  user_id: string
  rating: number
  body: string
  hidden: boolean
  created_at: string
  name: string | null
}

const MOCK_ADMIN: AdminReviewRow[] = [
  { id: 'demo', user_id: 'demo', rating: 5, body: MOCK.body, hidden: false, created_at: MOCK.created_at, name: 'Aziz' },
]

export const reviewsAdmin = {
  async list(): Promise<AdminReviewRow[]> {
    if (isMockMode || !supabase) return MOCK_ADMIN.map(r => ({ ...r }))
    // migratsiya 0035: ism profiles'dan (RLS adminga bermaydi), faqat is_dev_admin()
    const { data, error } = await supabase.rpc('admin_list_reviews')
    if (error) throw error
    return (data ?? []) as AdminReviewRow[]
  },
  async setHidden(id: string, hidden: boolean) {
    if (isMockMode || !supabase) {
      const r = MOCK_ADMIN.find(x => x.id === id)
      if (r) r.hidden = hidden
      return
    }
    const { error } = await supabase.from('app_reviews').update({ hidden }).eq('id', id)
    if (error) throw error
  },
  async remove(id: string) {
    if (isMockMode || !supabase) {
      const i = MOCK_ADMIN.findIndex(x => x.id === id)
      if (i >= 0) MOCK_ADMIN.splice(i, 1)
      return
    }
    const { error } = await supabase.from('app_reviews').delete().eq('id', id)
    if (error) throw error
  },
}
