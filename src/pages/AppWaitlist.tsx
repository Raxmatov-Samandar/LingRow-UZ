// =============================================================================
// /app — public page for the Android app: what it does + waitlist form.
// ?from=telegram (any short word) is stored, to see which post brought people.
// =============================================================================
import { useEffect, useState, type FormEvent } from 'react'
import { Link, useSearchParams } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { BookOpen, CircleCheck, Languages, Mic } from 'lucide-react'
import { Cosmos } from '@/components/layout/Cosmos'
import { LandingFooter } from '@/components/layout/LandingFooter'
import { LanguageSwitcher } from '@/components/ui/LanguageSwitcher'
import { cn } from '@/lib/cn'
import { isEmail, waitlist, WAITLIST_GOALS, type WaitlistGoal } from '@/lib/waitlist'

const SHOTS = ['level', 'home', 'quiz'] as const
const FEATURES = [['lessons', BookOpen], ['words', Languages], ['ai', Mic]] as const

export function AppWaitlist() {
  const { t } = useTranslation()

  useEffect(() => {
    const old = document.title
    document.title = t('waitlist.title')
    return () => { document.title = old }
  }, [t])

  return (
    <>
      <Cosmos />
      <div className="h-[100dvh] overflow-y-auto overflow-x-hidden px-4 sm:px-6 py-5">
        <div className="mx-auto max-w-6xl">
          <div className="flex items-center justify-between">
            <Link to="/" className="flex items-center gap-2.5 font-extrabold text-white">
              <img src="/logo.png" alt="" className="h-9 w-auto" />LingRow
            </Link>
            <LanguageSwitcher />
          </div>

          <main className="mt-8 lg:mt-12 grid grid-cols-1 lg:grid-cols-[1.1fr_1fr] gap-10 lg:gap-14 items-center">
            <div className="min-w-0">
              <p className="text-xs font-bold uppercase tracking-[0.16em] text-cosmic-mint">{t('waitlist.badge')}</p>
              <h1 className="mt-3 text-4xl md:text-5xl font-extrabold tracking-tight text-white leading-[1.1]">{t('waitlist.title')}</h1>
              <p className="mt-4 text-slate-300 leading-relaxed max-w-xl">{t('waitlist.sub')}</p>
              <ul className="mt-6 space-y-3">
                {FEATURES.map(([k, Icon]) => (
                  <li key={k} className="flex gap-3 text-sm text-slate-200">
                    <Icon size={20} className="shrink-0 text-cosmic-mint" aria-hidden />{t(`waitlist.features.${k}`)}
                  </li>
                ))}
              </ul>
              <section className="mt-6 max-w-xl rounded-2xl border border-cosmic-mint/40 bg-cosmic-mint/10 p-4 flex gap-4">
                <img src="/images/app/badge.webp" width={192} height={192} alt="" className="h-16 w-16 shrink-0" />
                <div className="min-w-0 text-sm text-slate-200">
                  <h2 className="text-base font-extrabold text-white">{t('waitlist.bonus.title')}</h2>
                  <ul className="mt-1.5 space-y-1 list-disc pl-4">
                    <li>{t('waitlist.bonus.badge')}</li>
                    <li>{t('waitlist.bonus.premium')}</li>
                  </ul>
                  <p className="mt-2 text-[13px] text-slate-300">{t('waitlist.bonus.note')}</p>
                </div>
              </section>
              <div className="mt-8 hidden lg:block"><Phones /></div>
            </div>

            <div className="min-w-0">
              <WaitlistForm />
              <p className="mt-4 text-center text-sm text-slate-300">
                {t('waitlist.siteOpen')}{' '}
                <Link to="/register" className="font-bold text-cosmic-mint hover:underline">{t('waitlist.siteLink')}</Link>
              </p>
            </div>
            <div className="lg:hidden"><Phones /></div>
          </main>
        </div>
        <LandingFooter />
      </div>
    </>
  )
}

function Phones() {
  const { t } = useTranslation()
  return (
    <div className="flex justify-center lg:justify-start gap-3 sm:gap-5">
      {SHOTS.map((s, i) => (
        <img key={s} src={`/images/app/${s}.webp`} width={540} height={1140} alt={t(`waitlist.shots.${s}`)}
             className={cn('w-[30%] max-w-[170px] h-auto rounded-[18px] border-2 border-white/20 shadow-2xl', i !== 1 && 'mt-6')} />
      ))}
    </div>
  )
}

function WaitlistForm() {
  const { t, i18n } = useTranslation()
  const [params] = useSearchParams()
  const [name, setName] = useState('')
  const [email, setEmail] = useState('')
  const [goal, setGoal] = useState<WaitlistGoal>('ielts')
  const [wantsTest, setWantsTest] = useState(false)
  const [agree, setAgree] = useState(false)
  const [trap, setTrap] = useState('') // hidden from people; bots fill it in
  const [error, setError] = useState<string | null>(null)
  const [state, setState] = useState<'form' | 'sending' | 'done'>('form')

  const submit = async (e: FormEvent) => {
    e.preventDefault()
    if (state === 'sending') return
    if (!name.trim()) return setError(t('waitlist.errors.name'))
    if (!isEmail(email)) return setError(t('waitlist.errors.email'))
    if (!agree) return setError(t('waitlist.errors.agree'))
    setError(null)
    if (trap) return setState('done')
    setState('sending')
    try {
      await waitlist.join({
        name, email, goal, wantsTest,
        lang: i18n.language.slice(0, 2),
        source: params.get('from')?.slice(0, 40) ?? null,
      })
      setState('done')
    } catch (err) {
      const msg = (err as { message?: string })?.message ?? ''
      setError(t(msg.includes('invalid_email') ? 'waitlist.errors.email' : 'waitlist.errors.server'))
      setState('form')
    }
  }

  if (state === 'done') {
    return (
      <div className="glass-panel p-7 text-center" role="status">
        <CircleCheck size={44} className="mx-auto text-cosmic-mint" aria-hidden />
        <h2 className="mt-3 text-2xl font-extrabold text-white">{t('waitlist.done.title')}</h2>
        <p className="mt-2 text-sm text-slate-300 leading-relaxed">{t(wantsTest ? 'waitlist.done.test' : 'waitlist.done.wait')}</p>
        <p className="mt-3 text-sm text-slate-300 leading-relaxed">{t('waitlist.done.bonus')}</p>
      </div>
    )
  }

  return (
    <form onSubmit={submit} noValidate className="glass-panel p-5 sm:p-7 space-y-4">
      <h2 className="text-xl font-extrabold text-white">{t('waitlist.form.title')}</h2>
      <label className="block text-sm text-slate-200">
        {t('waitlist.form.name')}
        <input className="input-glass mt-1.5" value={name} onChange={e => setName(e.target.value)} maxLength={80} autoComplete="given-name" />
      </label>
      <label className="block text-sm text-slate-200">
        {t('waitlist.form.email')}
        <input className="input-glass mt-1.5" type="email" inputMode="email" value={email} onChange={e => setEmail(e.target.value)}
               maxLength={254} autoComplete="email" placeholder="ism@gmail.com" />
      </label>
      <fieldset>
        <legend className="text-sm text-slate-200">{t('waitlist.form.goal')}</legend>
        <div className="mt-1.5 grid grid-cols-3 gap-2">
          {WAITLIST_GOALS.map(g => (
            <label key={g} className={cn(
              'grid place-items-center text-center rounded-xl border px-2 py-2.5 text-sm font-bold cursor-pointer transition active:scale-[0.97] focus-within:ring-2 focus-within:ring-cosmic-mint',
              goal === g ? 'bg-cosmic-mint/15 border-cosmic-mint/60 text-cosmic-mint' : 'border-white/15 text-slate-200 hover:bg-white/[0.05]')}>
              <input type="radio" name="goal" className="sr-only" checked={goal === g} onChange={() => setGoal(g)} />
              {t(`waitlist.goals.${g}`)}
            </label>
          ))}
        </div>
      </fieldset>
      <Check checked={wantsTest} onChange={setWantsTest}>
        <b className="text-white">{t('waitlist.form.test')}</b>
        <span className="block mt-0.5 text-slate-300 text-[13px]">{t('waitlist.form.testHint')}</span>
      </Check>
      <Check checked={agree} onChange={setAgree}>
        {t('waitlist.form.agree')}{' '}
        <Link to="/legal/privacy" target="_blank" className="text-cosmic-mint hover:underline">{t('waitlist.form.privacy')}</Link>
      </Check>
      <input className="hidden" tabIndex={-1} autoComplete="off" aria-hidden="true" name="website" value={trap} onChange={e => setTrap(e.target.value)} />
      {error && <p role="alert" className="text-sm text-rose-300">{error}</p>}
      <button type="submit" disabled={state === 'sending'} className="btn-mint w-full active:scale-[0.97] disabled:opacity-60">
        {t(state === 'sending' ? 'waitlist.form.sending' : 'waitlist.form.submit')}
      </button>
    </form>
  )
}

function Check({ checked, onChange, children }: { checked: boolean; onChange: (v: boolean) => void; children: React.ReactNode }) {
  return (
    <label className="flex gap-3 text-sm text-slate-200 cursor-pointer">
      <input type="checkbox" className="mt-0.5 h-5 w-5 shrink-0 accent-emerald-400" checked={checked} onChange={e => onChange(e.target.checked)} />
      <span>{children}</span>
    </label>
  )
}
