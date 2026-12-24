import { Link, NavLink, useLocation } from 'react-router-dom';
import { motion } from 'framer-motion';
import { useTranslation } from 'react-i18next';
import { useAuth } from '@/store/auth';
import { useUi } from '@/store/ui';
import { isDevUser } from '@/lib/dev';
import { canShowPayments } from '@/lib/platform';
import { cn } from '@/lib/cn';

interface NavLinkDef {
  to: string;
  labelKey: string;
  icon: string;
  /** Other route prefixes this item stays lit for. */
  owns?: string[];
}

const STUDENT_NAV: NavLinkDef[] = [
  { to: '/home',       labelKey: 'nav.dashboard',  icon: 'home'    },
  { to: '/learn',      labelKey: 'nav.lessons',    icon: 'play',   owns: ['/lesson'] },
  { to: '/tests',      labelKey: 'nav.tests',      icon: 'target', owns: ['/blocks', '/exam', '/placement'] },
  { to: '/milliy-sertifikat', labelKey: 'nav.certificate', icon: 'award' },
  { to: '/tutor',      labelKey: 'nav.aiTutor',    icon: 'sparkle' },
  { to: '/listening',  labelKey: 'nav.listening',  icon: 'headphones' },
  { to: '/reading',    labelKey: 'nav.reading',    icon: 'book'    },
  { to: '/library',    labelKey: 'nav.library',    icon: 'news'    },
  { to: '/speaking',   labelKey: 'nav.speaking',   icon: 'mic'     },
  { to: '/writing',    labelKey: 'nav.writing',    icon: 'pen'     },
  { to: '/vocabulary', labelKey: 'nav.vocabulary', icon: 'cards'   },
  { to: '/dna',        labelKey: 'nav.errorDna',   icon: 'dna'     },
  { to: '/stats',      labelKey: 'nav.stats',      icon: 'chart'   },
];

const PARENT_NAV: NavLinkDef[] = [
  { to: '/parent',          labelKey: 'nav.dashboard', icon: 'home'  },
  { to: '/parent/reports',  labelKey: 'nav.reports',   icon: 'chart' },
  { to: '/parent/settings', labelKey: 'nav.controls',  icon: 'cog'   },
  { to: '/parent/billing',  labelKey: 'nav.billing',   icon: 'card'  },
];

// DTM English / DTM exam doesn't include a listening section — removed.
// Core subjects: Math, English, Native language, History.
// "Darslar" and "Testlar" are the same path pages the other learners use.
const DTM_NAV: NavLinkDef[] = [
  { to: '/dtm/home',         labelKey: 'dtm.nav.dashboard',  icon: 'home'    },
  { to: '/learn',            labelKey: 'nav.lessons',        icon: 'play',   owns: ['/lesson'] },
  { to: '/tests',            labelKey: 'nav.tests',          icon: 'target', owns: ['/blocks', '/exam', '/placement', '/dtm/daily', '/dtm/mock', '/dtm/past-papers'] },
  { to: '/milliy-sertifikat', labelKey: 'nav.certificate', icon: 'award' },
  { to: '/dtm/math',         labelKey: 'dtm.nav.math',       icon: 'sigma'   },
  { to: '/dtm/english',      labelKey: 'dtm.nav.english',    icon: 'book'    },
  { to: '/dtm/native',       labelKey: 'dtm.nav.native',     icon: 'pen'     },
  { to: '/dtm/history',      labelKey: 'dtm.nav.history',    icon: 'landmark' },
  { to: '/dtm/stats',        labelKey: 'dtm.nav.stats',      icon: 'chart'   },
];

const Icon = ({ name }: { name: string }) => {
  const props = { width: 20, height: 20, fill: 'none', stroke: 'currentColor', strokeWidth: 1.7, strokeLinecap: 'round' as const, strokeLinejoin: 'round' as const };
  switch (name) {
    case 'home':    return <svg viewBox="0 0 24 24" {...props}><path d="M3 11l9-8 9 8"/><path d="M5 10v10h14V10"/></svg>;
    case 'award':   return <svg viewBox="0 0 24 24" {...props}><circle cx="12" cy="9" r="6"/><path d="M8.5 14l-1.5 7 5-2.6L17 21l-1.5-7"/><path d="M9.6 9.2l1.6 1.6 3-3.2"/></svg>;
    case 'play':    return <svg viewBox="0 0 24 24" {...props}><circle cx="12" cy="12" r="9"/><path d="M10 8.5v7l6-3.5z" fill="currentColor"/></svg>;
    case 'book':    return <svg viewBox="0 0 24 24" {...props}><path d="M4 5a2 2 0 012-2h12v16H6a2 2 0 00-2 2V5z"/><path d="M4 19a2 2 0 002 2h12"/></svg>;
    case 'mic':     return <svg viewBox="0 0 24 24" {...props}><rect x="9" y="3" width="6" height="12" rx="3"/><path d="M5 11a7 7 0 0014 0"/><path d="M12 18v3"/></svg>;
    case 'pen':     return <svg viewBox="0 0 24 24" {...props}><path d="M14 4l6 6-12 12H2v-6L14 4z"/></svg>;
    case 'landmark': return <svg viewBox="0 0 24 24" {...props}><path d="M3 21h18M5 21V10M9.5 21V10M14.5 21V10M19 21V10M2 10h20L12 3 2 10z"/></svg>;
    case 'cards':   return <svg viewBox="0 0 24 24" {...props}><rect x="3" y="6" width="14" height="14" rx="2"/><path d="M7 4h14v14"/></svg>;
    case 'chart':   return <svg viewBox="0 0 24 24" {...props}><path d="M3 21h18"/><path d="M6 17V9"/><path d="M11 17V5"/><path d="M16 17v-7"/><path d="M21 17v-3"/></svg>;
    case 'cog':     return <svg viewBox="0 0 24 24" {...props}><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 00.3 1.8l.1.1a2 2 0 11-2.8 2.8l-.1-.1a1.7 1.7 0 00-1.8-.3 1.7 1.7 0 00-1 1.5V21a2 2 0 11-4 0v-.1a1.7 1.7 0 00-1.1-1.5 1.7 1.7 0 00-1.8.3l-.1.1a2 2 0 11-2.8-2.8l.1-.1a1.7 1.7 0 00.3-1.8 1.7 1.7 0 00-1.5-1H3a2 2 0 110-4h.1a1.7 1.7 0 001.5-1.1 1.7 1.7 0 00-.3-1.8l-.1-.1a2 2 0 112.8-2.8l.1.1a1.7 1.7 0 001.8.3H9a1.7 1.7 0 001-1.5V3a2 2 0 114 0v.1a1.7 1.7 0 001 1.5 1.7 1.7 0 001.8-.3l.1-.1a2 2 0 112.8 2.8l-.1.1a1.7 1.7 0 00-.3 1.8z"/></svg>;
    case 'review':  return <svg viewBox="0 0 24 24" {...props}><path d="M21 12a8 8 0 01-8 8H4l2-3.2A8 8 0 1121 12z"/><path d="M13 8l1.2 2.5 2.8.4-2 1.9.5 2.7-2.5-1.3-2.5 1.3.5-2.7-2-1.9 2.8-.4z"/></svg>;
    case 'card':    return <svg viewBox="0 0 24 24" {...props}><rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 10h18"/></svg>;
    case 'sparkle':    return <svg viewBox="0 0 24 24" {...props}><path d="M12 3l1.8 5.4L19 10l-5.2 1.6L12 17l-1.8-5.4L5 10l5.2-1.6L12 3z"/><path d="M19 16l.8 2.2L22 19l-2.2.8L19 22l-.8-2.2L16 19l2.2-.8L19 16z"/></svg>;
    case 'headphones': return <svg viewBox="0 0 24 24" {...props}><path d="M3 18v-6a9 9 0 0118 0v6"/><path d="M21 19a2 2 0 01-2 2h-1v-7h3v5zM3 19a2 2 0 002 2h1v-7H3v5z"/></svg>;
    case 'news':       return <svg viewBox="0 0 24 24" {...props}><path d="M4 4h13a2 2 0 012 2v12a2 2 0 002 2H6a2 2 0 01-2-2V4z"/><path d="M8 8h7M8 12h7M8 16h4"/></svg>;
    case 'wrench':     return <svg viewBox="0 0 24 24" {...props}><path d="M14.7 6.3a4 4 0 105.7 5.7l-7.7 7.7a4 4 0 11-5.7-5.7l7.7-7.7z"/><path d="M3 21l3-3"/></svg>;
    case 'target':     return <svg viewBox="0 0 24 24" {...props}><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5" fill="currentColor"/></svg>;
    case 'archive':    return <svg viewBox="0 0 24 24" {...props}><rect x="3" y="4" width="18" height="4" rx="1"/><path d="M5 8v11a2 2 0 002 2h10a2 2 0 002-2V8"/><path d="M10 13h4"/></svg>;
    case 'sigma':      return <svg viewBox="0 0 24 24" {...props}><path d="M5 4h14M5 4l8 8-8 8M5 20h14"/></svg>;
    case 'dna':        return <svg viewBox="0 0 24 24" {...props}><path d="M7 3c0 6 10 6 10 12 0 3-2 5-2 5"/><path d="M17 21c0-6-10-6-10-12 0-3 2-5 2-5"/><path d="M8 8h8M7 12h10M8 16h8"/></svg>;
    default: return null;
  }
};

interface Props {
  /** Mobile drawer is an ephemeral overlay, not persistent chrome — the
   *  desktop "focus mode" collapse preference doesn't apply there, so the
   *  drawer always renders expanded regardless of the shared collapsed state. */
  forceExpanded?: boolean;
}

export function Sidebar({ forceExpanded }: Props = {}) {
  const user           = useAuth(s => s.user);
  const collapsedPref  = useUi(s => s.sidebarCollapsed);
  const collapsed      = forceExpanded ? false : collapsedPref;
  const toggle    = useUi(s => s.toggleSidebar);
  const setMobileNav = useUi(s => s.setMobileNav);
  // Billing is hidden inside the native app — Google Play requires digital
  // subscriptions to go through Play Billing, not Payme/Click. See lib/platform.
  const parentNav = canShowPayments()
    ? PARENT_NAV
    : PARENT_NAV.filter(i => i.to !== '/parent/billing');
  const items     = user?.role === 'parent' ? parentNav
                  : user?.role === 'dtm'    ? DTM_NAV
                  : STUDENT_NAV;
  const { t }     = useTranslation();
  const isDev     = isDevUser(user);
  const { pathname, hash } = useLocation();
  // Same page as Settings, scrolled to the form: only one of the two may look active.
  const onReview  = pathname === '/profile' && hash === '#review';
  // Auto-close the mobile drawer on any nav click
  const closeDrawer = () => setMobileNav(false);

  return (
    <aside className="relative flex flex-col h-full p-3 pb-5 overflow-hidden rounded-3xl sidebar-glass"
           style={{
             // Very thin glass: cosmos starfield must bleed through.
             background: 'linear-gradient(180deg, rgba(120,160,255,0.06) 0%, rgba(60,80,160,0.03) 50%, rgba(30,40,90,0.02) 100%)',
             backdropFilter: 'blur(14px) saturate(140%)',
             WebkitBackdropFilter: 'blur(14px) saturate(140%)',
             border: '1px solid rgba(180,210,255,0.18)',
             boxShadow:
               'inset 0 1px 0 rgba(255,255,255,0.18), 0 12px 40px rgba(0,0,0,0.25)',
           }}>
      {/* inner highlight ring — adds depth without blocking the stars */}
      <span aria-hidden className="pointer-events-none absolute inset-0 rounded-3xl"
            style={{
              boxShadow: 'inset 0 0 0 1px rgba(255,255,255,0.05), inset 0 80px 80px -60px rgba(150,180,255,0.10)',
            }} />
      {/* subtle radial glow at top-left so the logo area pops */}
      <span aria-hidden className="pointer-events-none absolute -top-10 -left-10 w-56 h-56 rounded-full"
            style={{
              background: 'radial-gradient(circle, rgba(126,247,211,0.10) 0%, transparent 70%)',
            }} />
      {/* Collapse toggle — desktop focus-mode only, doesn't apply to the mobile drawer */}
      {!forceExpanded && (
        <button
          onClick={toggle}
          aria-label={collapsed ? t('ui.layout.expand') : t('ui.layout.collapse')}
          title={collapsed ? t('ui.layout.expand') : t('ui.layout.collapseHint')}
          className="absolute top-3 right-2 w-7 h-7 rounded-lg grid place-items-center text-slate-400 hover:bg-white/10 hover:text-white transition z-10"
        >
          <motion.svg
            width="14" height="14" viewBox="0 0 24 24" fill="none"
            stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"
            animate={{ rotate: collapsed ? 180 : 0 }}
            transition={{ duration: 0.25 }}
          >
            <path d="M15 18l-6-6 6-6"/>
          </motion.svg>
        </button>
      )}

      {/* brand */}
      <div className={cn('flex items-center pt-1 pb-7', collapsed ? 'justify-center px-0 gap-0' : 'gap-3 px-1.5')}>
        <div className={cn('bg-no-repeat shrink-0 transition-all', collapsed ? 'w-10 h-10' : 'w-[60px] h-[60px]')}
             style={{
               backgroundImage: "url('/logo.png')",
               backgroundPosition: 'center',
               backgroundSize: 'contain',
               filter: 'drop-shadow(0 0 14px rgba(126,247,180,0.40)) drop-shadow(0 4px 8px rgba(0,0,0,0.4))',
             }} />
        {!collapsed && (
          <h1 className="text-2xl font-bold tracking-tight bg-gradient-to-b from-white to-blue-200 bg-clip-text text-transparent">
            LingRow
          </h1>
        )}
      </div>

      {/* Scrolls internally when the nav list is taller than the viewport —
          brand header above and Dev Panel / Settings below stay pinned. */}
      <nav className="flex flex-col gap-1 flex-1 min-h-0 overflow-y-auto overflow-x-hidden -mx-1 px-1">
        {items.map(it => {
          const label = t(it.labelKey);
          return (
            <NavLink
              key={it.to}
              to={it.to} end={it.to === '/parent'}
              title={collapsed ? label : undefined}
              onClick={closeDrawer}
              className={({ isActive }) =>
                cn('nav-item', (isActive || it.owns?.some(p => pathname === p || pathname.startsWith(p + '/'))) && 'active', collapsed && 'justify-center px-2')
              }
            >
              <span className="opacity-90 shrink-0"><Icon name={it.icon} /></span>
              {!collapsed && <span className="truncate">{label}</span>}
            </NavLink>
          );
        })}
      </nav>

      <div className="my-4 h-px bg-gradient-to-r from-transparent via-white/15 to-transparent shrink-0" />

      <div className="shrink-0 flex flex-col gap-1">
        {isDev && (
          <NavLink
            to="/dev"
            title={collapsed ? t('dev.panel') : undefined}
            className={({ isActive }) =>
              cn(
                'nav-item relative',
                isActive && 'active',
                collapsed && 'justify-center px-2',
                'border border-cosmic-mint/25 bg-cosmic-mint/[0.05]',
              )
            }
          >
            <span className="opacity-90 shrink-0 text-cosmic-mint"><Icon name="wrench" /></span>
            {!collapsed && (
              <>
                <span className="text-cosmic-mint">{t('dev.panel')}</span>
                <span className="ml-auto text-[9px] font-bold tracking-wider px-1.5 py-0.5 rounded bg-cosmic-mint/20 text-cosmic-mint">
                  {t('dev.badge')}
                </span>
              </>
            )}
          </NavLink>
        )}

        {user?.role !== 'parent' && canShowPayments() && (
          <NavLink to="/tarif" title={collapsed ? t('plan.title') : undefined} onClick={closeDrawer} className={({ isActive }) => cn('nav-item', isActive && 'active', collapsed && 'justify-center px-2')}>
            <span className="opacity-90 shrink-0"><Icon name="card" /></span>
            {!collapsed && <span className="truncate">{t('plan.title')}</span>}
          </NavLink>
        )}

        <Link
          to="/profile#review"
          title={collapsed ? t('reviewForm.title') : undefined}
          aria-current={onReview ? 'page' : undefined}
          onClick={closeDrawer}
          className={cn('nav-item', onReview && 'active', collapsed && 'justify-center px-2')}
        >
          <span className="opacity-90 shrink-0"><Icon name="review" /></span>
          {!collapsed && <span className="truncate">{t('reviewForm.title')}</span>}
        </Link>

        <NavLink
          to="/profile"
          title={collapsed ? t('common.settings') : undefined}
          aria-current={onReview ? 'false' : 'page'}
          onClick={closeDrawer}
          className={({ isActive }) => cn('nav-item', isActive && !onReview && 'active', collapsed && 'justify-center px-2')}
        >
          <span className="opacity-90 shrink-0"><Icon name="cog" /></span>
          {!collapsed && <span>{t('common.settings')}</span>}
        </NavLink>
      </div>
    </aside>
  );
}
