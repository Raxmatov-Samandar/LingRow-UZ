// Dev Panel → Waitlist: people who signed up on /app. "Copy testers" gives the
// emails to paste into Play Console → Closed testing → Testers. Badge holders
// ("Birinchi a'zo") are the people who get the free month of Premium.
import { useCallback, useEffect, useState } from 'react'
import { useTranslation } from 'react-i18next'
import { cn } from '@/lib/cn'
import { waitlist, type WaitlistRow } from '@/lib/waitlist'

const columns = 'minmax(120px,1fr) minmax(200px,1.5fr) 80px 70px 90px 100px 90px 150px'

export function WaitlistTab() {
  const { t } = useTranslation()
  const [rows, setRows] = useState<WaitlistRow[] | null>(null)
  const [error, setError] = useState<string | null>(null)
  const [copied, setCopied] = useState<'testers' | 'holders' | null>(null)
  const [onlyHolders, setOnlyHolders] = useState(false)

  const run = useCallback(async (action?: () => Promise<unknown>) => {
    try {
      await action?.()
      setRows(await waitlist.list())
      setError(null)
    } catch (e) {
      setError((e as { message?: string })?.message ?? String(e))
    }
  }, [])
  useEffect(() => { void run() }, [run])

  const pending = (rows ?? []).filter(r => r.wants_test && !r.invited_at)
  const holders = (rows ?? []).filter(r => r.badge_at)
  const copy = (what: 'testers' | 'holders') => run(async () => {
    await navigator.clipboard.writeText((what === 'testers' ? pending : holders).map(r => r.email).join(', '))
    setCopied(what)
    setTimeout(() => setCopied(null), 2000)
  })
  const markAll = () => {
    if (window.confirm(t('dev.waitlist.confirmInvited', { n: pending.length }))) void run(() => waitlist.setInvited(pending.map(r => r.id), true))
  }

  return (
    <div className="glass-panel p-5">
      <h3 className="text-lg font-bold text-white">{t('dev.waitlist.title')}</h3>
      <p className="text-xs text-slate-400 mt-1 leading-relaxed">{t('dev.waitlist.sub')}</p>
      {error && <p className="text-xs text-amber-300 bg-amber-500/10 border border-amber-500/30 rounded-lg p-2.5 mt-3 break-all">{error}</p>}
      {rows && (
        <>
          <div className="flex flex-wrap items-center gap-2 mt-4">
            <span className="text-sm text-white mr-2">{t('dev.waitlist.counts', { all: rows.length, pending: pending.length })}</span>
            <button onClick={() => copy('testers')} disabled={!pending.length} className="btn-ghost !text-xs disabled:opacity-40">{t(copied === 'testers' ? 'dev.waitlist.copied' : 'dev.waitlist.copy')}</button>
            <button onClick={markAll} disabled={!pending.length} className="btn-ghost !text-xs disabled:opacity-40">{t('dev.waitlist.markAll')}</button>
          </div>
          <div className="flex flex-wrap items-center gap-2 mt-2">
            <span className="text-sm text-white mr-2">{t('dev.waitlist.places', { taken: rows.filter(r => r.founding).length, holders: holders.length })}</span>
            <button onClick={() => copy('holders')} disabled={!holders.length} className="btn-ghost !text-xs disabled:opacity-40">{t(copied === 'holders' ? 'dev.waitlist.copied' : 'dev.waitlist.copyHolders')}</button>
            <label className="flex items-center gap-2 text-xs text-slate-200 cursor-pointer">
              <input type="checkbox" className="h-4 w-4 accent-emerald-400" checked={onlyHolders} onChange={e => setOnlyHolders(e.target.checked)} />
              {t('dev.waitlist.onlyHolders')}
            </label>
          </div>
          {rows.length === 0 ? (
            <p className="text-xs text-slate-400 italic mt-4">{t('dev.waitlist.empty')}</p>
          ) : (
            <div className="overflow-x-auto mt-4">
              <div className="min-w-[960px] flex flex-col gap-1">
                <div className="grid gap-2 text-[10px] uppercase tracking-wide text-slate-500 px-2 pb-2 border-b border-white/5" style={{ gridTemplateColumns: columns }}>
                  {(['name', 'email', 'goal', 'test', 'source', 'badge', 'date', 'status'] as const).map(k => <span key={k}>{t(`dev.waitlist.cols.${k}`)}</span>)}
                </div>
                {(onlyHolders ? holders : rows).map(r => (
                  <div key={r.id} className="grid items-center gap-2 px-2 py-2 text-[12px] text-slate-200 rounded-lg hover:bg-white/[0.04]" style={{ gridTemplateColumns: columns }}>
                    <span className="text-white break-words">{r.name}</span>
                    <span className="break-all">{r.email}</span>
                    <span className="uppercase">{r.goal}</span>
                    <span>{r.wants_test ? t('common.yes') : '—'}</span>
                    <span className="break-all">{r.source ?? '—'}</span>
                    <span className={cn(r.badge_at && 'text-cosmic-mint font-bold')}>
                      {r.badge_at ? `★ ${new Date(r.badge_at).toLocaleDateString('ru-RU')}` : r.founding ? t('dev.waitlist.badgePlace') : '—'}
                    </span>
                    <span>{new Date(r.created_at).toLocaleDateString('ru-RU')}</span>
                    <span className="flex gap-2">
                      <button onClick={() => run(() => waitlist.setInvited([r.id], !r.invited_at))}
                              className={cn('px-2 py-0.5 rounded-full border text-[11px] font-bold', r.invited_at ? 'border-cosmic-mint/45 text-cosmic-mint' : 'border-white/15 text-slate-300')}>
                        {t(r.invited_at ? 'dev.waitlist.invited' : 'dev.waitlist.notInvited')}
                      </button>
                      <button onClick={() => { if (window.confirm(t('dev.waitlist.confirmDelete', { email: r.email }))) void run(() => waitlist.remove(r.id)) }}
                              aria-label={`${t('common.delete')}: ${r.email}`} className="text-rose-300 hover:text-rose-200 px-1">✕</button>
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
