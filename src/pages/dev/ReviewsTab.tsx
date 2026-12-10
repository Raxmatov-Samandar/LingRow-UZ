// Dev Panel → Fikrlar: ilovada yozilgan fikrlar (app_reviews, migratsiya 0034).
// "Yashirish" fikrni ochiq sahifadan (/r/:id) olib tashlaydi, lekin bazada qoladi.
import { useCallback, useEffect, useState } from 'react'
import { useTranslation } from 'react-i18next'
import { cn } from '@/lib/cn'
import { reviewsAdmin, reviewUrl, type AdminReviewRow } from '@/lib/reviews'
import { ReviewCommentsList } from '@/pages/dev/ReviewCommentsList'

const columns = '110px 70px minmax(280px,3fr) 90px 190px'
const FILTERS = [0, 5, 4, 3, 2, 1] as const

export function ReviewsTab() {
  const { t } = useTranslation()
  const [rows, setRows] = useState<AdminReviewRow[] | null>(null)
  const [error, setError] = useState<string | null>(null)
  const [stars, setStars] = useState<number>(0)
  const [view, setView] = useState<'reviews' | 'comments'>('reviews')

  const run = useCallback(async (action?: () => Promise<unknown>) => {
    try {
      await action?.()
      setRows(await reviewsAdmin.list())
      setError(null)
    } catch (e) {
      setError((e as { message?: string })?.message ?? String(e))
    }
  }, [])
  useEffect(() => { void run() }, [run])

  const all = rows ?? []
  const avg = all.length ? (all.reduce((s, r) => s + r.rating, 0) / all.length).toFixed(1) : '—'
  const shown = stars ? all.filter(r => r.rating === stars) : all

  return (
    <div className="glass-panel p-5">
      <h3 className="text-lg font-bold text-white">{t('dev.reviews.title')}</h3>
      <p className="text-xs text-slate-400 mt-1 leading-relaxed">{t('dev.reviews.sub')}</p>
      <div className="flex gap-2 mt-4">
        {(['reviews', 'comments'] as const).map(v => (
          <button key={v} onClick={() => setView(v)}
                  className={cn('px-3 py-1.5 rounded-full text-xs font-bold border',
                    view === v ? 'border-cosmic-mint/45 text-cosmic-mint bg-cosmic-mint/10' : 'border-white/15 text-slate-300')}>
            {t(`dev.reviews.view.${v}`)}
          </button>
        ))}
      </div>
      {view === 'comments' && <ReviewCommentsList />}
      {view === 'reviews' && error && <p className="text-xs text-amber-300 bg-amber-500/10 border border-amber-500/30 rounded-lg p-2.5 mt-3 break-all">{error}</p>}
      {view === 'reviews' && rows && (
        <>
          <div className="flex flex-wrap items-center gap-2 mt-4">
            <span className="text-sm text-white mr-2">
              {t('dev.reviews.counts', { all: all.length, avg, hidden: all.filter(r => r.hidden).length })}
            </span>
            {FILTERS.map(n => (
              <button key={n} onClick={() => setStars(n)}
                      className={cn('px-2.5 py-1 rounded-full border text-[11px] font-bold',
                        stars === n ? 'border-cosmic-mint/45 text-cosmic-mint' : 'border-white/15 text-slate-300')}>
                {n ? `${n}★` : t('dev.reviews.all')}
              </button>
            ))}
            <button onClick={() => void run()} className="btn-ghost !text-xs">{t('dev.reviews.refresh')}</button>
          </div>
          {shown.length === 0 ? (
            <p className="text-xs text-slate-400 italic mt-4">{t('dev.reviews.empty')}</p>
          ) : (
            <div className="overflow-x-auto mt-4">
              <div className="min-w-[800px] flex flex-col gap-1">
                <div className="grid gap-2 text-[10px] uppercase tracking-wide text-slate-500 px-2 pb-2 border-b border-white/5" style={{ gridTemplateColumns: columns }}>
                  {(['name', 'rating', 'text', 'date', 'actions'] as const).map(k => <span key={k}>{t(`dev.reviews.cols.${k}`)}</span>)}
                </div>
                {shown.map(r => (
                  <div key={r.id} className={cn('grid items-start gap-2 px-2 py-2 text-[12px] text-slate-200 rounded-lg hover:bg-white/[0.04]', r.hidden && 'opacity-50')}
                       style={{ gridTemplateColumns: columns }}>
                    <span className="text-white break-words">{r.name || '—'}</span>
                    <span className="text-lime-300 font-bold">{'★'.repeat(r.rating)}</span>
                    <span className="whitespace-pre-line break-words">{r.body}</span>
                    <span>{new Date(r.created_at).toLocaleDateString('ru-RU')}</span>
                    <span className="flex flex-wrap gap-2">
                      <a href={reviewUrl(r.id)} target="_blank" rel="noreferrer"
                         className="px-2 py-0.5 rounded-full border border-white/15 text-slate-300 text-[11px] font-bold hover:text-white">
                        {t('dev.reviews.open')}
                      </a>
                      <button onClick={() => run(() => reviewsAdmin.setHidden(r.id, !r.hidden))}
                              className={cn('px-2 py-0.5 rounded-full border text-[11px] font-bold', r.hidden ? 'border-amber-400/45 text-amber-300' : 'border-cosmic-mint/45 text-cosmic-mint')}>
                        {t(r.hidden ? 'dev.reviews.hidden' : 'dev.reviews.visible')}
                      </button>
                      <button onClick={() => { if (window.confirm(t('dev.reviews.confirmDelete'))) void run(() => reviewsAdmin.remove(r.id)) }}
                              aria-label={t('common.delete')} className="text-rose-300 hover:text-rose-200 px-1">✕</button>
                    </span>
                  </div>
                ))}
              </div>
            </div>
          )}
        </>
      )}
    </div>
  )
}
