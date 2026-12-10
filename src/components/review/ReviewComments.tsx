// /r/:id → izohlar paneli, poster uslubida: ko'k panjarali shisha karta, Poppins,
// ko'k avatar, oq matn, laym aksent, dumaloq shisha tugmalar.
// Panel 💬 bosilganda ochiladi va ✕ / "Bekor qilish" bilan yopiladi.
import { forwardRef, useEffect, useRef, useState } from 'react'
import { Link } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { MessageCircle, Send, Trash2, User, X } from 'lucide-react'
import { COMMENT_MAX, type ReviewComment } from '@/lib/reviews'

const LIME = '#D4F53C'
const EDGE = 'rgba(190,215,255,.4)'
const GLASS = 'rgba(150,180,240,.18)'

interface Props {
  reviewId: string
  count: number
  comments: ReviewComment[]
  signedIn: boolean
  /** Panel ochilganda yozish maydoniga fokus. */
  focusKey: number
  onSend: (text: string) => Promise<boolean>
  onRemove: (c: ReviewComment) => void
  onClose: () => void
}

export const ReviewComments = forwardRef<HTMLElement, Props>(function ReviewComments(
  { reviewId, count, comments, signedIn, focusKey, onSend, onRemove, onClose }, ref,
) {
  const { t } = useTranslation()
  const [text, setText] = useState('')
  const [busy, setBusy] = useState(false)
  const input = useRef<HTMLTextAreaElement>(null)

  useEffect(() => {
    if (signedIn && focusKey) window.setTimeout(() => input.current?.focus({ preventScroll: true }), 350)
  }, [focusKey, signedIn])

  const send = async () => {
    if (!text.trim() || busy) return
    setBusy(true)
    if (await onSend(text)) setText('')
    setBusy(false)
  }

  const cancel = () => {
    setText('')
    onClose()
  }

  return (
    <section
      ref={ref}
      className="relative w-full overflow-hidden rounded-[28px] p-5 sm:p-6 text-white scroll-mt-6"
      style={{
        fontFamily: "'Poppins', 'Inter', sans-serif",
        background: 'linear-gradient(180deg, rgba(14,30,90,.92) 0%, rgba(20,60,180,.78) 100%)',
        border: `1.5px solid ${EDGE}`,
        boxShadow: '0 20px 60px rgba(5,11,36,.55)',
      }}
    >
      <div
        className="pointer-events-none absolute inset-0 opacity-30"
        style={{
          backgroundImage: 'linear-gradient(rgba(80,130,255,.35) 1px, transparent 1px), linear-gradient(90deg, rgba(80,130,255,.35) 1px, transparent 1px)',
          backgroundSize: '40px 40px',
        }}
      />

      <div className="relative flex items-center gap-3">
        <span className="grid h-10 w-10 place-items-center rounded-full" style={{ background: GLASS, border: `1.5px solid ${EDGE}` }}>
          <MessageCircle size={20} color={LIME} />
        </span>
        <h2 className="flex-1 text-lg font-semibold">{t('review.comments', { count })}</h2>
        <button type="button" onClick={cancel} aria-label={t('review.close')}
                className="grid h-10 w-10 place-items-center rounded-full transition hover:brightness-125 active:scale-95"
                style={{ background: GLASS, border: `1.5px solid ${EDGE}` }}>
          <X size={18} />
        </button>
      </div>

      <div className="relative mt-4 flex flex-col gap-3">
        {comments.length === 0 && <p className="text-sm text-white/70">{t('review.noComments')}</p>}
        {comments.map(c => (
          <article key={c.id} className="rounded-[20px] p-4" style={{ background: 'rgba(20,40,110,.45)', border: `1px solid ${EDGE}` }}>
            <div className="flex items-center gap-3">
              <span className="grid h-10 w-10 shrink-0 place-items-center rounded-full" style={{ background: 'linear-gradient(180deg, #5EB8FF, #1E7BE6)' }}>
                <User size={24} color="#fff" fill="#fff" />
              </span>
              <div className="min-w-0 flex-1">
                <div className="text-[15px] font-semibold leading-tight">{c.name}</div>
                <div className="text-[12px] text-white/60">{new Date(c.created_at).toLocaleDateString('ru-RU')}</div>
              </div>
              {c.mine && (
                <button type="button" onClick={() => onRemove(c)} aria-label={t('common.delete')}
                        className="grid h-9 w-9 place-items-center rounded-full text-white/70 transition hover:text-rose-200 active:scale-95"
                        style={{ background: GLASS, border: `1px solid ${EDGE}` }}>
                  <Trash2 size={16} />
                </button>
              )}
            </div>
            <p className="mt-3 whitespace-pre-line break-words text-[15px] leading-relaxed text-white/90">{c.body}</p>
          </article>
        ))}
      </div>

      <div className="relative mt-4">
        {signedIn ? (
          <>
            <textarea
              ref={input}
              value={text}
              onChange={e => setText(e.target.value.slice(0, COMMENT_MAX))}
              onKeyDown={e => { if (e.key === 'Escape') cancel() }}
              rows={3}
              placeholder={t('review.commentPlaceholder')}
              className="w-full resize-none rounded-[20px] p-4 text-[15px] text-white placeholder:text-white/50 focus:outline-none"
              style={{ background: GLASS, border: `1.5px solid ${EDGE}` }}
            />
            <div className="mt-3 flex items-center gap-3">
              <span className="flex-1 text-[12px] text-white/60">{text.length}/{COMMENT_MAX}</span>
              <button type="button" onClick={cancel}
                      className="h-11 rounded-full px-5 text-sm font-semibold transition hover:brightness-125 active:scale-95"
                      style={{ background: GLASS, border: `1.5px solid ${EDGE}` }}>
                {t('review.cancel')}
              </button>
              <button type="button" onClick={send} disabled={!text.trim() || busy}
                      className="flex h-11 items-center gap-2 rounded-full px-5 text-sm font-semibold transition active:scale-95 disabled:opacity-40"
                      style={{ background: LIME, color: '#0B1530' }}>
                <Send size={16} /> {t('review.send')}
              </button>
            </div>
          </>
        ) : (
          <Link to={`/login?next=${encodeURIComponent(`/r/${reviewId}`)}`}
                className="inline-flex h-11 items-center gap-2 rounded-full px-5 text-sm font-semibold"
                style={{ background: LIME, color: '#0B1530' }}>
            {t('review.signInToComment')}
          </Link>
        )}
      </div>
    </section>
  )
})
