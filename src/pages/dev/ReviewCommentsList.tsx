// Dev Panel → Reviews → Izohlar: /r/:id sahifalariga yozilgan izohlar (0036/0037).
import { useCallback, useEffect, useState } from 'react'
import { useTranslation } from 'react-i18next'
import { cn } from '@/lib/cn'
import { commentsAdmin, reviewUrl, type AdminCommentRow } from '@/lib/reviews'

const columns = '110px minmax(220px,2fr) minmax(180px,1.4fr) 90px 190px'

export function ReviewCommentsList() {
  const { t } = useTranslation()
  const [rows, setRows] = useState<AdminCommentRow[] | null>(null)
  const [error, setError] = useState<string | null>(null)

  const run = useCallback(async (action?: () => Promise<unknown>) => {
    try {
      await action?.()
      setRows(await commentsAdmin.list())
      setError(null)
    } catch (e) {
      setError((e as { message?: string })?.message ?? String(e))
    }
  }, [])
  useEffect(() => { void run() }, [run])

  const all = rows ?? []
  return (
    <div>
      {error && <p className="text-xs text-amber-300 bg-amber-500/10 border border-amber-500/30 rounded-lg p-2.5 mt-3 break-all">{error}</p>}
      {rows && (
        <>
          <div className="flex flex-wrap items-center gap-2 mt-4">
            <span className="text-sm text-white mr-2">{t('dev.reviews.commentCounts', { all: all.length, hidden: all.filter(r => r.hidden).length })}</span>
            <button onClick={() => void run()} className="btn-ghost !text-xs">{t('dev.reviews.refresh')}</button>
          </div>
          {all.length === 0 ? (
            <p className="text-xs text-slate-400 italic mt-4">{t('dev.reviews.noComments')}</p>
          ) : (
            <div className="overflow-x-auto mt-4">
              <div className="min-w-[820px] flex flex-col gap-1">
                <div className="grid gap-2 text-[10px] uppercase tracking-wide text-slate-500 px-2 pb-2 border-b border-white/5" style={{ gridTemplateColumns: columns }}>
                  {(['name', 'comment', 'review', 'date', 'actions'] as const).map(k => <span key={k}>{t(`dev.reviews.cols.${k}`)}</span>)}
                </div>
                {all.map(r => (
                  <div key={r.id} className={cn('grid items-start gap-2 px-2 py-2 text-[12px] text-slate-200 rounded-lg hover:bg-white/[0.04]', r.hidden && 'opacity-50')}
                       style={{ gridTemplateColumns: columns }}>
                    <span className="text-white break-words">{r.name || '—'}</span>
                    <span className="whitespace-pre-line break-words">{r.body}</span>
                    <span className="text-slate-400 line-clamp-2 break-words">{r.review_body}</span>
                    <span>{new Date(r.created_at).toLocaleDateString('ru-RU')}</span>
                    <span className="flex flex-wrap gap-2">
                      <a href={reviewUrl(r.review_id)} target="_blank" rel="noreferrer"
                         className="px-2 py-0.5 rounded-full border border-white/15 text-slate-300 text-[11px] font-bold hover:text-white">
                        {t('dev.reviews.open')}
                      </a>
                      <button onClick={() => run(() => commentsAdmin.setHidden(r.id, !r.hidden))}
                              className={cn('px-2 py-0.5 rounded-full border text-[11px] font-bold', r.hidden ? 'border-amber-400/45 text-amber-300' : 'border-cosmic-mint/45 text-cosmic-mint')}>
                        {t(r.hidden ? 'dev.reviews.hidden' : 'dev.reviews.visible')}
                      </button>
                      <button onClick={() => { if (window.confirm(t('dev.reviews.confirmDeleteComment'))) void run(() => commentsAdmin.remove(r.id)) }}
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
