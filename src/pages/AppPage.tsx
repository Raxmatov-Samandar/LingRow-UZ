// =============================================================================
// /app — public page for the Android app: what it does + Google Play link.
// =============================================================================
import { useEffect } from 'react'
import { Link } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { BookOpen, Download, Languages, Mic } from 'lucide-react'
import { Cosmos } from '@/components/layout/Cosmos'
import { LandingFooter } from '@/components/layout/LandingFooter'
import { LanguageSwitcher } from '@/components/ui/LanguageSwitcher'
import { cn } from '@/lib/cn'
import { PLAY_URL } from '@/lib/contacts'

const SHOTS = ['level', 'home', 'quiz'] as const
const FEATURES = [['lessons', BookOpen], ['words', Languages], ['ai', Mic]] as const

export function AppPage() {
  const { t } = useTranslation()

  useEffect(() => {
    const old = document.title
    document.title = t('appPage.title')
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
              <p className="text-xs font-bold uppercase tracking-[0.16em] text-cosmic-mint">{t('appPage.badge')}</p>
              <h1 className="mt-3 text-4xl md:text-5xl font-extrabold tracking-tight text-white leading-[1.1]">{t('appPage.title')}</h1>
              <p className="mt-4 text-slate-300 leading-relaxed max-w-xl">{t('appPage.sub')}</p>
              <div className="lg:hidden"><PlayButton /></div>
              <ul className="mt-6 space-y-3">
                {FEATURES.map(([k, Icon]) => (
                  <li key={k} className="flex gap-3 text-sm text-slate-200">
                    <Icon size={20} className="shrink-0 text-cosmic-mint" aria-hidden />{t(`appPage.features.${k}`)}
                  </li>
                ))}
              </ul>
              <section className="mt-6 max-w-xl rounded-2xl border border-cosmic-mint/40 bg-cosmic-mint/10 p-4 flex gap-4">
                <img src="/images/app/badge.webp" width={192} height={192} alt="" className="h-16 w-16 shrink-0" />
                <div className="min-w-0 text-sm text-slate-200">
                  <h2 className="text-base font-extrabold text-white">{t('appPage.bonus.title')}</h2>
                  <ul className="mt-1.5 space-y-1 list-disc pl-4">
                    <li>{t('appPage.bonus.badge')}</li>
                    <li>{t('appPage.bonus.premium')}</li>
                  </ul>
                  <p className="mt-2 text-[13px] text-slate-300">{t('appPage.bonus.note')}</p>
                </div>
              </section>
              <div className="mt-8 hidden lg:block"><Phones /></div>
            </div>

            <div className="min-w-0">
              <GetApp />
              <p className="mt-4 text-center text-sm text-slate-300">
                {t('appPage.siteOpen')}{' '}
                <Link to="/register" className="font-bold text-cosmic-mint hover:underline">{t('appPage.siteLink')}</Link>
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
        <img key={s} src={`/images/app/${s}.webp`} width={540} height={1140} alt={t(`appPage.shots.${s}`)}
             className={cn('w-[30%] max-w-[170px] h-auto rounded-[18px] border-2 border-white/20 shadow-2xl', i !== 1 && 'mt-6')} />
      ))}
    </div>
  )
}

function GetApp() {
  const { t } = useTranslation()
  return (
    <section className="glass-panel p-6 sm:p-8 text-center">
      <img src="/logo.png" alt="" className="mx-auto h-20 w-auto" />
      <h2 className="mt-4 text-2xl font-extrabold text-white">{t('appPage.get.title')}</h2>
      <p className="mt-2 text-sm text-slate-300 leading-relaxed">{t('appPage.get.text')}</p>
      <PlayButton />
      <p className="mt-4 text-sm font-bold text-slate-200">{t('appPage.get.free')}</p>
      <p className="mt-1 text-[13px] text-slate-300">{t('appPage.get.iphone')}</p>
    </section>
  )
}

function PlayButton() {
  const { t } = useTranslation()
  return (
    <a href={PLAY_URL} target="_blank" rel="noopener" className="btn-primary mt-6 w-full inline-flex items-center justify-center gap-2">
      <Download size={20} aria-hidden />{t('appPage.get.button')}
    </a>
  )
}
