// Ochiq fikr sahifasi /r/:id — ilovadagi fikr posteridagi QR shu yerga olib keladi.
// Posterdagi tugmalar: yurak (akkauntsiz), izoh (pastdagi bo'limga), ulashish.
import { useCallback, useEffect, useRef, useState } from 'react'
import { Link, useParams } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { Cosmos } from '@/components/layout/Cosmos'
import { ReviewPoster } from '@/components/review/ReviewPoster'
import { useAuth } from '@/store/auth'
import {
  COMMENT_MAX, getReview, reviewSocial, reviewUrl,
  type PublicReview, type ReviewComment, type ReviewSocial,
} from '@/lib/reviews'

export function ReviewPage() {
  const { id = '' } = useParams()
  const { t } = useTranslation()
  const user = useAuth(s => s.user)
  const [review, setReview] = useState<PublicReview | null | undefined>(undefined)
  const [social, setSocial] = useState<ReviewSocial>({ likes: 0, liked: false, comments: 0 })
  const [comments, setComments] = useState<ReviewComment[]>([])
  const [text, setText] = useState('')
  const [busy, setBusy] = useState(false)
  const [note, setNote] = useState<string | null>(null)
  const commentsRef = useRef<HTMLElement>(null)
  const inputRef = useRef<HTMLTextAreaElement>(null)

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

  const goComments = () => {
    commentsRef.current?.scrollIntoView({ behavior: 'smooth', block: 'start' })
    if (user) window.setTimeout(() => inputRef.current?.focus({ preventScroll: true }), 400)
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

  const send = async () => {
    const body = text.trim()
    if (!body || !user) return
    setBusy(true)
    try {
      await reviewSocial.addComment(id, body, user.name ?? '')
      setText('')
      setSocial(s => ({ ...s, comments: s.comments + 1 }))
      loadComments()
    } catch (e) {
      const msg = (e as { message?: string })?.message ?? ''
      flash(msg.includes('too_many') ? t('review.tooManyComments') : t('review.actionFailed'))
    } finally {
      setBusy(false)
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
                  onComment: goComments,
                  onShare: share,
                  labels: { like: t('review.like'), comment: t('review.comment'), share: t('review.share') },
                }}
              />
            </div>

            <section ref={commentsRef} className="glass-panel w-full p-5 scroll-mt-6">
              <h2 className="text-base font-bold text-white">{t('review.comments', { count: social.comments })}</h2>
              {comments.length === 0 ? (
                <p className="text-xs text-slate-400 mt-2">{t('review.noComments')}</p>
              ) : (
                <ul className="mt-3 flex flex-col gap-3">
                  {comments.map(c => (
                    <li key={c.id} className="flex gap-3">
                      <span className="grid h-8 w-8 shrink-0 place-items-center rounded-full bg-gradient-to-b from-sky-400 to-blue-600 text-xs font-bold text-white">
                        {c.name[0]?.toUpperCase()}
                      </span>
                      <div className="min-w-0 flex-1">
                        <div className="flex items-center gap-2 text-[12px]">
                          <span className="font-semibold text-white">{c.name}</span>
                          <span className="text-slate-500">{new Date(c.created_at).toLocaleDateString('ru-RU')}</span>
                          {c.mine && (
                            <button onClick={() => remove(c)} className="ml-auto text-slate-500 hover:text-rose-300" aria-label={t('common.delete')}>✕</button>
                          )}
                        </div>
                        <p className="text-sm text-slate-200 whitespace-pre-line break-words">{c.body}</p>
                      </div>
                    </li>
                  ))}
                </ul>
              )}

              {user ? (
                <div className="mt-4">
                  <textarea
                    ref={inputRef}
                    value={text}
                    onChange={e => setText(e.target.value.slice(0, COMMENT_MAX))}
                    rows={2}
                    placeholder={t('review.commentPlaceholder')}
                    className="w-full rounded-xl bg-white/5 border border-white/10 p-3 text-sm text-white placeholder:text-slate-500 focus:outline-none focus:border-cosmic-mint/50"
                  />
                  <div className="mt-2 flex items-center justify-between">
                    <span className="text-[11px] text-slate-500">{text.length}/{COMMENT_MAX}</span>
                    <button onClick={send} disabled={!text.trim() || busy} className="btn-primary !py-2 !text-sm disabled:opacity-40">
                      {t('review.send')}
                    </button>
                  </div>
                </div>
              ) : (
                <Link to={`/login?next=${encodeURIComponent(`/r/${id}`)}`} className="btn-ghost mt-4 inline-flex !text-sm">
                  {t('review.signInToComment')}
                </Link>
              )}
            </section>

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
