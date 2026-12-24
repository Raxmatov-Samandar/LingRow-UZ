import { useState, type FormEvent } from 'react'
import { useMutation, useQueryClient } from '@tanstack/react-query'
import { useTranslation } from 'react-i18next'
import { tutor } from '@/lib/api'
import { formatCode, isFullCode, longDate, planKey, plans } from '@/lib/plan'

/** Entry of a one-time tariff code. Used on the learner's Tariff page and on the parent's payment page. */
export function CodeBox({ help }: { help: string }) {
  const { t } = useTranslation(), qc = useQueryClient()
  const [code, setCode] = useState('')
  const redeem = useMutation({
    mutationFn: () => plans.redeem(code),
    onSuccess: r => {
      if (r.status !== 'ok') return
      setCode('')
      tutor.reset()   // the tutor may have been resting because of the free allowance
      void qc.invalidateQueries({ queryKey: ['plan'] })
    },
  })
  const submit = (e: FormEvent) => { e.preventDefault(); if (isFullCode(code) && !redeem.isPending) redeem.mutate() }
  const result = redeem.data
  return (
    <form onSubmit={submit} className="glass-panel flex flex-col p-5 sm:p-6">
      <h2 className="text-xl font-extrabold text-white">{t('plan.haveCode')}</h2>
      <p id="code-help" className="mt-1 text-sm leading-relaxed text-slate-300">{help}</p>
      <label htmlFor="access-code" className="sr-only">{t('plan.code')}</label>
      <input id="access-code" value={code} onChange={e => { setCode(formatCode(e.target.value)); redeem.reset() }} aria-describedby="code-help" placeholder="LR-XXXXX-XXXXX" autoComplete="off" autoCapitalize="characters" spellCheck={false}
             className="mt-4 h-14 w-full rounded-xl border border-white/20 bg-black/25 px-4 text-xl font-bold tracking-wider text-white outline-none placeholder:text-slate-500 focus:border-cosmic-mint" />
      <button type="submit" className="btn-mint mt-3 w-full disabled:opacity-50" disabled={!isFullCode(code) || redeem.isPending}>{t(redeem.isPending ? 'plan.checking' : 'plan.open')}</button>
      <div aria-live="polite" className="mt-3 text-sm font-semibold">
        {redeem.isError && <p className="text-rose-300">{t('plan.netError')}</p>}
        {result && (result.status === 'ok'
          ? <p className="text-cosmic-mint">{t('plan.done', { plan: t(planKey(result.plan!)), date: longDate(result.until!) })}</p>
          : <p className="text-rose-300">{t(`plan.st_${result.status}`)}</p>)}
      </div>
    </form>
  )
}
