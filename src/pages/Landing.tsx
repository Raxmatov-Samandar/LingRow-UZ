import { Link } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { Smartphone } from 'lucide-react';
import { Cosmos } from '@/components/layout/Cosmos';
import { LanguageSwitcher } from '@/components/ui/LanguageSwitcher';
import { LandingFooter } from '@/components/layout/LandingFooter';
import { isNativeApp } from '@/lib/platform';

export function Landing() {
  const { t } = useTranslation();

  const stats = [
    // Haqiqiy funksiyalar — tasdiqlanmagan raqamlar (foydalanuvchilar soni, o'rtacha bal) o'rniga.
    { t: '4/4',   s: t('landing.stats.ieltsSkills') },
    { t: '🧬',    s: t('landing.stats.errorDna') },
    { t: '24/7',  s: t('landing.stats.tutor247') },
    { t: '👨‍👩‍👧', s: t('landing.stats.parentPanel') },
  ];

  return (
    <>
      <Cosmos />
      <div className="absolute top-4 right-4 z-20"><LanguageSwitcher /></div>
      <div className="h-screen overflow-y-auto flex flex-col items-center px-6 py-12">
        <div className="flex flex-col items-center justify-center w-full min-h-[calc(100vh-100px)]">
        <div className="text-center max-w-2xl">
          <div className="mx-auto mb-8 w-48 h-[132px] bg-no-repeat"
               style={{
                 backgroundImage: "url('/logo.png')",
                 backgroundPosition: 'center',
                 // 'contain' — logo (1024x705) qirqilmasdan to'liq ko'rinadi.
                 backgroundSize: 'contain',
                 filter: 'drop-shadow(0 0 32px rgba(126,247,180,0.55))',
               }} />

          <h1 className="text-5xl md:text-7xl font-extrabold tracking-tight mb-5
                         bg-gradient-to-b from-white to-blue-200 bg-clip-text text-transparent">
            LingRow
          </h1>
          <p className="text-lg text-slate-300 mb-2">{t('landing.tagline')}</p>
          <p className="text-sm text-slate-400 max-w-xl mx-auto mb-10">
            {t('landing.sub')}
          </p>

          <div className="flex items-center justify-center gap-3 flex-wrap">
            <Link to="/login" className="btn-primary">{t('landing.getStarted')}</Link>
            <Link to="/register" className="btn-ghost px-6 py-3">{t('landing.createAccount')}</Link>
          </div>
          {!isNativeApp() && (
            <Link to="/app" className="mt-5 inline-flex items-center gap-2 text-sm font-bold text-cosmic-mint hover:underline">
              <Smartphone size={17} aria-hidden />{t('landing.appLink')}
            </Link>
          )}

          <div className="mt-12 grid grid-cols-2 md:grid-cols-4 gap-4 text-left">
            {stats.map(b => (
              <div key={b.s} className="glass-panel p-4 text-center">
                <p className="text-2xl font-bold text-white">{b.t}</p>
                <p className="text-xs text-slate-400 mt-1">{b.s}</p>
              </div>
            ))}
          </div>
        </div>
        </div>
        <LandingFooter />
      </div>
    </>
  );
}
