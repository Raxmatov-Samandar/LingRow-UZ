// Dev Panel → Codes: create one-time tariff codes, copy them, see who used them.
import { useCallback, useEffect, useState, type FormEvent } from 'react'
import { useTranslation } from 'react-i18next'
import { cn } from '@/lib/cn'
import { codeState, formatCode, PAID_PLANS, plans, type AccessCode, type CodeState } from '@/lib/plan'
import type { Plan } from '@/types'

const columns = '170px 110px 70px minmax(120px,1fr) 110px minmax(150px,1.2fr) 100px'
const COLOR: Record<CodeState, string> = { free: 'text-cosmic-mint', used: 'text-slate-300', blocked: 'text-rose-300', expired: 'text-amber-300' }
const field = 'h-10 rounded-lg border border-white/15 bg-slate-900/70 px-3 text-sm text-white outline-none focus:border-cosmic-mint'

export function CodesTab() {
  const { t } = useTranslation()
  const [rows, setRows] = useState<AccessCode[] | null>(null), [error, setError] = useState<string | null>(null)
  const [form, setForm] = useState({ plan: 'ielts' as Plan, days: 30, count: 1, note: '', useDays: 90 })
  const [made, setMade] = useState<string[]>([]), [copied, setCopied] = useState(''), [show, setShow] = useState<CodeState | 'all'>('all'), [busy, setBusy] = useState(false)

  const run = useCallback(async (action?: () => Promise<unknown>) => {
    try { await action?.(); setRows(await plans.list()); setError(null) } catch (e) { setError((e as { message?: string })?.message ?? String(e)) }
  }, [])
  useEffect(() => { void run() }, [run])

  const create = async (e: FormEvent) => {
    e.preventDefault()
    setBusy(true)
    await run(async () => { setMade(await plans.create(form)) })
    setBusy(false)
  }
  const copy = async (key: string, codes: string[]) => { await navigator.clipboard.writeText(codes.map(formatCode).join('\n')); setCopied(key); setTimeout(() => setCopied(''), 1800) }
  const number = (key: 'days' | 'count' | 'useDays', max: number) => (
    <label className="flex flex-col gap-1 text-xs text-slate-300">{t(`dev.codes.${key}`)}
      <input type="number" required min={1} max={max} value={form[key] || ''} onChange={e => setForm(f => ({ ...f, [key]: Number(e.target.value) }))} className={cn(field, 'w-28')} />
    </label>
  )
  const shown = (rows ?? []).filter(r => show === 'all' || codeState(r) === show), day = (iso: string) => new Date(iso).toLocaleDateString('ru-RU')

  return (
    <div className="glass-panel p-5">
      <h3 className="text-lg font-bold text-white">{t('dev.codes.title')}</h3>
      <p className="mt-1 text-xs leading-relaxed text-slate-300">{t('dev.codes.sub')}</p>
      <form onSubmit={e => void create(e)} className="mt-4 flex flex-wrap items-end gap-3">
        <label className="flex flex-col gap-1 text-xs text-slate-300">{t('dev.codes.plan')}
          <select value={form.plan} onChange={e => setForm(f => ({ ...f, plan: e.target.value as Plan }))} className={field}>{PAID_PLANS.map(p => <option key={p} value={p}>{t(`ui.par.plan_${p}`)}</option>)}</select>
        </label>
        {number('days', 366)}{number('count', 200)}{number('useDays', 730)}
        <label className="flex min-w-[180px] flex-1 flex-col gap-1 text-xs text-slate-300">{t('dev.codes.note')}
          <input value={form.note} maxLength={120} placeholder={t('dev.codes.notePh')} onChange={e => setForm(f => ({ ...f, note: e.target.value }))} className={field} />
        </label>
        <button type="submit" disabled={busy} className="btn-mint h-10 !py-0 text-sm disabled:opacity-50">{t('dev.codes.create')}</button>
      </form>
      {error && <p className="mt-3 break-all rounded-lg border border-amber-500/30 bg-amber-500/10 p-2.5 text-xs text-amber-300">{error}</p>}
      {made.length > 0 && (
        <div className="mt-4 rounded-xl border border-cosmic-mint/40 bg-cosmic-mint/10 p-3" data-testid="new-codes">
          <div className="flex flex-wrap items-center gap-3"><b className="text-sm text-white">{t('dev.codes.made', { n: made.length })}</b><button type="button" onClick={() => void copy('made', made)} className="btn-ghost !text-xs">{t(copied === 'made' ? 'dev.waitlist.copied' : 'dev.codes.copyAll')}</button></div>
          <p className="mt-2 max-h-40 overflow-auto whitespace-pre-line font-mono text-sm text-white">{made.map(formatCode).join('\n')}</p>
        </div>
      )}
      {rows && (
        <>
          <div className="mt-5 flex flex-wrap gap-2" role="group" aria-label={t('dev.codes.filter')}>
            {(['all', 'free', 'used', 'expired', 'blocked'] as const).map(s => <button key={s} type="button" aria-pressed={show === s} onClick={() => setShow(s)} className={cn('rounded-full border px-3 py-1.5 text-xs font-bold', show === s ? 'border-cosmic-mint/60 bg-cosmic-mint/15 text-cosmic-mint' : 'border-white/15 text-slate-200')}>{t(`dev.codes.s_${s}`)} · {s === 'all' ? rows.length : rows.filter(r => codeState(r) === s).length}</button>)}
          </div>
          {shown.length === 0 ? <p className="mt-4 text-sm text-slate-300">{t('dev.codes.empty')}</p> : (
            <div className="mt-3 overflow-x-auto"><div className="flex min-w-[900px] flex-col gap-1">
              <div className="grid gap-2 border-b border-white/10 px-2 pb-2 text-xs text-slate-400" style={{ gridTemplateColumns: columns }}>{(['code', 'plan', 'days', 'note', 'until', 'state', 'action'] as const).map(k => <span key={k}>{t(`dev.codes.c_${k}`)}</span>)}</div>
              {shown.map(r => {
                const s = codeState(r)
                return (
                  <div key={r.id} className="grid items-center gap-2 rounded-lg px-2 py-2 text-[13px] text-slate-200 hover:bg-white/[0.04]" style={{ gridTemplateColumns: columns }}>
                    <button type="button" onClick={() => void copy(r.id, [r.code])} title={t('dev.codes.copyOne')} className="text-left font-mono text-white hover:text-cosmic-mint">{copied === r.id ? t('dev.waitlist.copied') : formatCode(r.code)}</button>
                    <span>{t(`ui.par.plan_${r.plan}`)}</span><span className="tabular-nums">{r.days}</span><span className="break-words">{r.note ?? '—'}</span><span className="tabular-nums">{day(r.use_before)}</span>
                    <span className={cn('break-all', COLOR[s])}>{t(`dev.codes.s_${s}`)}{r.redeemed_at && ` · ${day(r.redeemed_at)} · ${r.redeemed_email ?? '—'}`}</span>
                    {s === 'used' ? <span /> : <button type="button" onClick={() => void run(() => plans.block(r.id, !r.blocked_at))} className="btn-ghost !px-2 !py-1 !text-xs">{t(r.blocked_at ? 'dev.codes.unblock' : 'dev.codes.block')}</button>}
                  </div>
                )
              })}
            </div></div>
          )}
        </>
      )}
    </div>
  )
}
