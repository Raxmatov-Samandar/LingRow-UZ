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
