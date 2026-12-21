// Profil → "Fikr bildirish": baho + matn → /r/:id dagi QR'li poster. Ilovadagi
// `reviews_screen.dart` bilan bir xil cheklovlar (submit_review, migratsiya 0034).
import { useCallback, useEffect, useRef, useState } from 'react'
import { Link, useLocation, useNavigate } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { Star } from 'lucide-react'
import { cn } from '@/lib/cn'
import { myReviews, REVIEW_MAX, REVIEW_MIN, type MyReview } from '@/lib/reviews'

export function ReviewFormCard() {
  const { t } = useTranslation()
  const navigate = useNavigate()
  const [rating, setRating] = useState(5)
  const [text, setText] = useState('')
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [list, setList] = useState<MyReview[]>([])

  const load = useCallback(() => { myReviews.list().then(setList).catch(() => setList([])) }, [])
  useEffect(load, [load])

  // Yon menyudagi "Fikr bildirish" (/profile#review) shu kartaga olib keladi; qayta bosilsa ham.
  const cardRef = useRef<HTMLDivElement>(null)
  const { hash, key } = useLocation()
  useEffect(() => {
    if (hash === '#review') cardRef.current?.scrollIntoView({ block: 'start' })
  }, [hash, key])

  const len = text.trim().length
  const ok = len >= REVIEW_MIN && len <= REVIEW_MAX

  const send = async () => {
    setBusy(true)
    setError(null)
    try {
      const id = await myReviews.submit(rating, text)
      navigate(`/r/${id}`)
    } catch (e) {
      const msg = (e as { message?: string })?.message ?? ''
      setError(msg.includes('too_many') ? t('reviewForm.tooMany') : t('reviewForm.failed'))
    } finally {
      setBusy(false)
    }
  }

  const remove = async (id: string) => {
    if (!window.confirm(t('reviewForm.confirmDelete'))) return
    try {
      await myReviews.remove(id)
      load()
    } catch {
      setError(t('reviewForm.failed'))
    }
  }

  return (
    <div ref={cardRef} id="review" className="glass-panel p-5">
      <h3 className="text-lg font-bold text-white">{t('reviewForm.title')}</h3>
      <p className="text-xs text-slate-400 mt-1 leading-relaxed">{t('reviewForm.sub')}</p>

      <div className="flex items-center gap-1 mt-4" role="radiogroup" aria-label={t('reviewForm.rating')}>
        {[1, 2, 3, 4, 5].map(i => (
          <button key={i} type="button" role="radio" aria-checked={rating === i} aria-label={`${i}`}
                  onClick={() => setRating(i)} className="p-1 transition active:scale-95">
            <Star size={28} className={i <= rating ? 'fill-lime-300 text-lime-300' : 'text-lime-300/40'} />
          </button>
        ))}
      </div>

      <textarea
        value={text}
        onChange={e => setText(e.target.value.slice(0, REVIEW_MAX))}
        rows={5}
        placeholder={t('reviewForm.placeholder')}
        className="mt-3 w-full rounded-xl bg-white/5 border border-white/10 p-3 text-sm text-white placeholder:text-slate-500 focus:outline-none focus:border-cosmic-mint/50"
      />
      <div className="flex items-center justify-between text-[11px] text-slate-400 mt-1">
        <span>{len > 0 && len < REVIEW_MIN ? t('reviewForm.min', { n: REVIEW_MIN }) : ''}</span>
        <span>{len}/{REVIEW_MAX}</span>
      </div>
      {error && <p className="text-xs text-amber-300 mt-2">{error}</p>}
      <button onClick={send} disabled={!ok || busy} className="btn-primary mt-3 disabled:opacity-40">
        {busy ? t('reviewForm.sending') : t('reviewForm.submit')}
      </button>
      <p className="text-[11px] text-slate-500 mt-2">{t('reviewForm.public')}</p>

      {list.length > 0 && (
        <div className="mt-5 pt-4 border-t border-white/8">
          <h4 className="text-sm font-bold text-white">{t('reviewForm.mine')}</h4>
          <ul className="mt-2 flex flex-col gap-2">
            {list.map(r => (
              <li key={r.id} className={cn('flex items-start gap-3 text-[12px] text-slate-200', r.hidden && 'opacity-50')}>
                <span className="text-lime-300 font-bold shrink-0">{r.rating}★</span>
                <span className="flex-1 line-clamp-2 break-words">{r.body}</span>
                <Link to={`/r/${r.id}`} className="text-cosmic-mint hover:underline shrink-0">{t('reviewForm.open')}</Link>
                <button onClick={() => remove(r.id)} aria-label={t('common.delete')} className="text-rose-300 hover:text-rose-200 shrink-0">✕</button>
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  )
}
