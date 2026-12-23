// /milliy-sertifikat — hammaga ochiq: format, ball kalkulyatori, sanalar. Kirgan o'quvchiga — uning prognozi va rejasi.
import { Link } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import '@fontsource-variable/nunito/index.css'
import { LandingFooter } from '@/components/layout/LandingFooter'
import { FormatTable, ScoreCalc, Sessions } from '@/components/multilevel/facts'
import { LanguageSwitcher } from '@/components/ui/LanguageSwitcher'
import { getLang } from '@/i18n'
import { testPath } from '@/lib/levelTest'
import { useAuth } from '@/store/auth'
import { CertificateHub } from './CertificateHub'
import '../LevelTest.css'

export function Certificate() {
  const user = useAuth(s => s.user)
  return user && user.role !== 'parent' ? <CertificateHub /> : <PublicPage signedIn={!!user} />
}

function PublicPage({ signedIn }: { signedIn: boolean }) {
  const { t } = useTranslation()
  return (
    <div className="lt-page">
      <header className="lt-wrap lt-top">
        <Link to={signedIn ? '/parent' : '/'} className="lt-brand"><img src="/logo.png" alt="" />LingRow</Link>
        <div><LanguageSwitcher />{!signedIn && <Link to="/login">{t('common.signIn')}</Link>}</div>
      </header>
      <main>
        <section className="lt-wrap lt-hero">
          <div>
            <h1>{t('cert.title')}</h1>
            <p>{t('cert.lead')}</p>
            {!signedIn && <Link to="/register" className="lt-btn main">{t('cert.join')}</Link>}
            <Link to={testPath(getLang())} className="lt-last">{t('cert.levelFirst')}</Link>
          </div>
          <div className="rounded-[28px] border border-white/15 bg-white/[0.06] p-5 sm:p-7">
            <h2 className="mb-4 text-xl font-extrabold">{t('cert.calcTitle')}</h2>
            <ScoreCalc />
          </div>
        </section>
        <section className="lt-wrap lt-about">
          <h2>{t('cert.howTitle')}</h2>
          <p>{t('cert.how')}</p>
          <p>{t('cert.howUs')}</p>
        </section>
        <section className="lt-wrap lt-about">
          <h2>{t('cert.formatTitle')}</h2>
          <div className="mt-3"><FormatTable /></div>
        </section>
        <section className="lt-wrap lt-about">
          <h2>{t('cert.datesTitle')}</h2>
          <div className="mt-3 max-w-3xl"><Sessions /></div>
          <p>{t('cert.value')}</p>
          <p className="lt-note">{t('cert.sources')}</p>
        </section>
      </main>
      <LandingFooter compact />
    </div>
  )
}
