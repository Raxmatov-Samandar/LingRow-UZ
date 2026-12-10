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

// ---------------------------------------------------------------------------
// Saytdagi Profil → "Fikr bildirish": o'z fikrlarim, yangi fikr, o'chirish.
// ---------------------------------------------------------------------------
export interface MyReview {
  id: string
  rating: number
  body: string
  hidden: boolean
  created_at: string
}

export const REVIEW_MIN = 10
export const REVIEW_MAX = 600

const MY_MOCK_KEY = 'lingrow-mock-my-reviews'
const myMock = (): MyReview[] => JSON.parse(localStorage.getItem(MY_MOCK_KEY) ?? '[]')

export const myReviews = {
  async list(): Promise<MyReview[]> {
    if (isMockMode || !supabase) return myMock()
    const { data: u } = await supabase.auth.getUser()
    if (!u.user) return []
    const { data, error } = await supabase
      .from('app_reviews')
      .select('id, rating, body, hidden, created_at')
      .eq('user_id', u.user.id)
      .order('created_at', { ascending: false })
    if (error) throw error
    return (data ?? []) as MyReview[]
  },
  /** Server: baho 1–5, matn 10–600 belgi, kuniga 5 tagacha (xato: too_many). */
  async submit(rating: number, body: string): Promise<string> {
    const text = body.trim()
    if (isMockMode || !supabase) {
      const r: MyReview = { id: 'demo', rating, body: text, hidden: false, created_at: new Date().toISOString() }
      localStorage.setItem(MY_MOCK_KEY, JSON.stringify([r, ...myMock().filter(x => x.id !== r.id)]))
      return r.id
    }
    const { data, error } = await supabase.rpc('submit_review', { p_rating: rating, p_body: text })
    if (error) throw error
    return data as string
  },
  async remove(id: string) {
    if (isMockMode || !supabase) {
      localStorage.setItem(MY_MOCK_KEY, JSON.stringify(myMock().filter(x => x.id !== id)))
      return
    }
    const { error } = await supabase.from('app_reviews').delete().eq('id', id)
    if (error) throw error
  },
}

// ---------------------------------------------------------------------------
// /r/:id tugmalari: yurak (akkauntsiz, qurilma bo'yicha), izohlar (akkaunt bilan).
// Migratsiya 0036.
// ---------------------------------------------------------------------------
export interface ReviewSocial { likes: number; liked: boolean; comments: number }
export interface ReviewComment { id: string; name: string; body: string; created_at: string; mine: boolean }

export const COMMENT_MAX = 300

const DEVICE_KEY = 'lr-device'
export function deviceId(): string {
  let id = localStorage.getItem(DEVICE_KEY)
  if (!id || id.length < 16) {
    id = crypto.randomUUID()
    localStorage.setItem(DEVICE_KEY, id)
  }
  return id
}

const MOCK_SOCIAL_KEY = 'lingrow-mock-review-social'
type MockSocial = { liked: string[]; comments: Record<string, ReviewComment[]> }
const mockSocial = (): MockSocial => JSON.parse(localStorage.getItem(MOCK_SOCIAL_KEY) ?? '{"liked":[],"comments":{}}')
const saveSocial = (s: MockSocial) => localStorage.setItem(MOCK_SOCIAL_KEY, JSON.stringify(s))

export const reviewSocial = {
  async get(id: string): Promise<ReviewSocial> {
    if (isMockMode || !supabase) {
      const s = mockSocial()
      const liked = s.liked.includes(id)
      return { likes: 12 + (liked ? 1 : 0), liked, comments: (s.comments[id] ?? []).length }
    }
    const { data, error } = await supabase.rpc('get_review_social', { p_id: id, p_device: deviceId() })
    if (error) throw error
    return (data as ReviewSocial | null) ?? { likes: 0, liked: false, comments: 0 }
  },
  async toggleLike(id: string): Promise<{ liked: boolean; likes: number }> {
    if (isMockMode || !supabase) {
      const s = mockSocial()
      const liked = !s.liked.includes(id)
      s.liked = liked ? [...s.liked, id] : s.liked.filter(x => x !== id)
      saveSocial(s)
      return { liked, likes: 12 + (liked ? 1 : 0) }
    }
    const { data, error } = await supabase.rpc('toggle_review_like', { p_id: id, p_device: deviceId() })
    if (error) throw error
    return data as { liked: boolean; likes: number }
  },
  async comments(id: string): Promise<ReviewComment[]> {
    if (isMockMode || !supabase) return mockSocial().comments[id] ?? []
    const { data, error } = await supabase.rpc('get_review_comments', { p_id: id })
    if (error) throw error
    return (data as ReviewComment[] | null) ?? []
  },
  async addComment(id: string, body: string, name: string): Promise<void> {
    const text = body.trim()
    if (isMockMode || !supabase) {
      const s = mockSocial()
      const c: ReviewComment = { id: crypto.randomUUID(), name: name.split(/\s+/)[0] || 'LingRow', body: text, created_at: new Date().toISOString(), mine: true }
      s.comments[id] = [...(s.comments[id] ?? []), c]
      saveSocial(s)
      return
    }
    const { error } = await supabase.rpc('add_review_comment', { p_id: id, p_body: text })
    if (error) throw error
  },
  async removeComment(reviewId: string, commentId: string): Promise<void> {
    if (isMockMode || !supabase) {
      const s = mockSocial()
      s.comments[reviewId] = (s.comments[reviewId] ?? []).filter(c => c.id !== commentId)
      saveSocial(s)
      return
    }
    const { error } = await supabase.from('review_comments').delete().eq('id', commentId)
    if (error) throw error
  },
}

// ---------------------------------------------------------------------------
// Dev Panel → Reviews → Izohlar (migratsiya 0037).
// ---------------------------------------------------------------------------
export interface AdminCommentRow {
  id: string
  review_id: string
  review_body: string
  name: string | null
  body: string
  hidden: boolean
  created_at: string
}

const MOCK_COMMENTS: AdminCommentRow[] = [
  { id: 'c1', review_id: 'demo', review_body: MOCK.body, name: 'Dilnoza', body: "Zo'r natija, tabriklayman!", hidden: false, created_at: MOCK.created_at },
]

export const commentsAdmin = {
  async list(): Promise<AdminCommentRow[]> {
    if (isMockMode || !supabase) return MOCK_COMMENTS.map(r => ({ ...r }))
    const { data, error } = await supabase.rpc('admin_list_review_comments')
    if (error) throw error
    return (data ?? []) as AdminCommentRow[]
  },
  async setHidden(id: string, hidden: boolean) {
    if (isMockMode || !supabase) {
      const r = MOCK_COMMENTS.find(x => x.id === id)
      if (r) r.hidden = hidden
      return
    }
    const { error } = await supabase.from('review_comments').update({ hidden }).eq('id', id)
    if (error) throw error
  },
  async remove(id: string) {
    if (isMockMode || !supabase) {
      const i = MOCK_COMMENTS.findIndex(x => x.id === id)
      if (i >= 0) MOCK_COMMENTS.splice(i, 1)
      return
    }
    const { error } = await supabase.from('review_comments').delete().eq('id', id)
    if (error) throw error
  },
}
