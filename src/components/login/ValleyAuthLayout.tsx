import { Outlet } from 'react-router-dom';
import { useEffect, useState } from 'react';
import { useTranslation } from 'react-i18next';
import { NewYearScene } from './NewYearScene';
import { WinterScene } from './WinterScene';
import { WaterSurface } from './WaterSurface';
import { isLoginScene, resolveScene, type Season } from './seasons';
import { siteSettings } from '@/lib/api';
import '@/pages/login-valley.css';

/** Oxirgi ma'lum manzara — sahifa ochilganda bir lahza boshqa fasl ko'rinmasin. */
const CACHE_KEY = 'lr-login-scene-cache';

/** Both account routes share one persistent landscape and animation. */
export function ValleyAuthLayout() {
  const { t } = useTranslation();
  // Manzara Dev Panel'da tanlanadi (site_settings.login_scene): "auto" — joriy oyga qarab,
  // yoki aniq fasl / Yangi yil. Foydalanuvchiga tanlash tugmalari ko'rsatilmaydi.
  const [season, setSeason] = useState<Season>(() => {
    localStorage.removeItem('lr-auth-season'); // eski qo'lda tanlov kaliti
    const cached = localStorage.getItem(CACHE_KEY);
    return resolveScene(isLoginScene(cached) ? cached : 'auto');
  });

  useEffect(() => {
    let alive = true;
    siteSettings.getLoginScene().then(scene => {
      if (!alive || !isLoginScene(scene)) return;
      localStorage.setItem(CACHE_KEY, scene);
      setSeason(resolveScene(scene));
    });
    return () => { alive = false; };
  }, []);

  return <main className="valley-page">
    <section className="valley-window" data-season={season} aria-label={t('ui.season.account')}>
      {season === 'new-year' ? <NewYearScene /> : season === 'summer' ? <WaterSurface /> : <WinterScene season={season} />}
      <Outlet />
    </section>
  </main>;
}
