import { Outlet } from 'react-router-dom';
import { useState } from 'react';
import { useTranslation } from 'react-i18next';
import { WinterScene } from './WinterScene';
import { WaterSurface } from './WaterSurface';
import { detectSeason, type Season } from './seasons';
import '@/pages/login-valley.css';

/** Both account routes share one persistent landscape and animation. */
export function ValleyAuthLayout() {
  const { t } = useTranslation();
  // Fasl avtomatik — joriy oyga qarab. Qo'lda tanlash tugmalari olib tashlangan (2026-12-06).
  const [season] = useState<Season>(() => {
    localStorage.removeItem('lr-auth-season'); // eski qo'lda tanlov kaliti
    return detectSeason();
  });
  return <main className="valley-page">
    <section className="valley-window" data-season={season} aria-label={t('ui.season.account')}>
      {season === 'summer' ? <WaterSurface /> : <WinterScene season={season} />}
      <Outlet />
    </section>
  </main>;
}
