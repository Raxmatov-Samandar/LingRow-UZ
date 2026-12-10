// Ochiq fikr sahifasi /r/:id — ilovadagi fikr posteridagi QR shu yerga olib keladi.
// Posterdagi tugmalar: yurak (akkauntsiz), izoh (pastdagi bo'limga), ulashish.
import { useCallback, useEffect, useRef, useState } from 'react'
import { Link, useParams } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { Cosmos } from '@/components/layout/Cosmos'
import { ReviewPoster } from '@/components/review/ReviewPoster'
import { ReviewComments } from '@/components/review/ReviewComments'
import { useAuth } from '@/store/auth'
import {
  getReview, reviewSocial, reviewUrl,
  type PublicReview, type ReviewComment, type ReviewSocial,
} from '@/lib/reviews'

export function ReviewPage() {
  const { id = '' } = useParams()
  const { t } = useTranslation()
  const user = useAuth(s => s.user)
  const [review, setReview] = useState<PublicReview | null | undefined>(undefined)
  const [social, setSocial] = useState<ReviewSocial>({ likes: 0, liked: false, comments: 0 })
  const [comments, setComments] = useState<ReviewComment[]>([])
  const [open, setOpen] = useState(false)
  const [focusKey, setFocusKey] = useState(0)
  const [note, setNote] = useState<string | null>(null)
  const commentsRef = useRef<HTMLElement>(null)

  const flash = (msg: string) => {
    setNote(msg)
    window.setTimeout(() => setNote(null), 2500)
  }

  const loadComments = useCallback(() => {
    reviewSocial.comments(id).then(setComments).catch(() => setComments([]))
  }, [id])

  useEffect(() => {
    let alive = true
    getReview(id)
      .then(r => {
        if (!alive) return
        setReview(r)
        if (r) {
          reviewSocial.get(id).then(s => alive && setSocial(s)).catch(() => {})
          loadComments()
        }
      })
      .catch(() => alive && setReview(null))
    return () => { alive = false }
  }, [id, loadComments])

  const like = async () => {
    const prev = social
    setSocial({ ...prev, liked: !prev.liked, likes: prev.likes + (prev.liked ? -1 : 1) })
    try {
      const r = await reviewSocial.toggleLike(id)
      setSocial(s => ({ ...s, ...r }))
    } catch {
      setSocial(prev)
      flash(t('review.actionFailed'))
    }
  }

  // 💬: panelni ochadi (yoki ochiq bo'lsa yopadi).
  const toggleComments = () => {
    if (open) {
      setOpen(false)
      return
    }
    setOpen(true)
    setFocusKey(k => k + 1)
    window.setTimeout(() => commentsRef.current?.scrollIntoView({ behavior: 'smooth', block: 'start' }), 50)
  }

  const share = async () => {
    const url = reviewUrl(id)
    const title = t('review.shareTitle', { name: review?.name ?? 'LingRow' })
    if (navigator.share) {
      try {
        await navigator.share({ title, text: title, url })
      } catch {
        /* foydalanuvchi bekor qildi */
      }
      return
    }
    try {
      await navigator.clipboard.writeText(url)
      flash(t('review.linkCopied'))
    } catch {
      flash(url)
    }
  }

  const send = async (body: string): Promise<boolean> => {
    if (!body.trim() || !user) return false
    try {
      await reviewSocial.addComment(id, body, user.name ?? '')
      setSocial(s => ({ ...s, comments: s.comments + 1 }))
      loadComments()
      return true
    } catch (e) {
      const msg = (e as { message?: string })?.message ?? ''
      flash(msg.includes('too_many') ? t('review.tooManyComments') : t('review.actionFailed'))
      return false
    }
  }

  const remove = async (c: ReviewComment) => {
    if (!window.confirm(t('review.confirmDeleteComment'))) return
    try {
      await reviewSocial.removeComment(id, c.id)
      setSocial(s => ({ ...s, comments: Math.max(0, s.comments - 1) }))
      loadComments()
    } catch {
      flash(t('review.actionFailed'))
    }
  }

  return (
    <>
      <Cosmos />
      <main className="mx-auto flex min-h-[100dvh] w-full max-w-[640px] flex-col items-center justify-center gap-6 px-4 py-8">
        {review === undefined && <p className="text-slate-300">{t('review.loading')}</p>}
        {review === null && (
          <div className="text-center">
            <p className="text-slate-300">{t('review.notFound')}</p>
            <Link to="/" className="btn-primary mt-6 inline-flex">{t('review.home')}</Link>
          </div>
        )}
        {review && (
          <>
            <div className="w-full overflow-hidden rounded-3xl shadow-2xl">
              <ReviewPoster
                review={review}
                url={reviewUrl(review.id)}
                reviewsLabel={t('review.count', { count: review.reviews })}
                actions={{
                  ...social,
                  onLike: like,
                  onComment: toggleComments,
                  onShare: share,
                  labels: { like: t('review.like'), comment: t('review.comment'), share: t('review.share') },
                }}
              />
            </div>

            {open && (
              <ReviewComments
                ref={commentsRef}
                reviewId={id}
                count={social.comments}
                comments={comments}
                signedIn={!!user}
                focusKey={focusKey}
                onSend={send}
                onRemove={remove}
                onClose={() => setOpen(false)}
              />
            )}

            <Link to="/app" className="btn-primary inline-flex">{t('review.cta')}</Link>
          </>
        )}
      </main>
      {note && (
        <div role="status" className="fixed bottom-6 left-1/2 -translate-x-1/2 rounded-full bg-slate-900/90 px-4 py-2 text-sm text-white shadow-lg">
          {note}
        </div>
      )}
    </>
  )
}
