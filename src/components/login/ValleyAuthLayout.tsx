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
  // Always opens on the real current season; a manual pick only lasts for this visit.
  const [season, setSeason] = useState<Season>(() => {
    localStorage.removeItem('lr-auth-season');
    return detectSeason();
  });
  const seasons: Season[] = ['spring', 'summer', 'autumn', 'winter'];
  return <main className="valley-page">
    <section className="valley-window" data-season={season} aria-label={t('ui.season.account')}>
      {season === 'summer' ? <WaterSurface /> : <WinterScene season={season} />}
      <div className="valley-seasons" role="group" aria-label={t('ui.season.pick')}>
        {seasons.map(id => <button key={id} type="button" aria-pressed={season === id} onClick={() => {
          setSeason(id);
        }}>{t(`ui.season.${id}`)}</button>)}
      </div>
      <Outlet />
    </section>
  </main>;
}
