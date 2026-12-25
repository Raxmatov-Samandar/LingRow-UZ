import { InlineIcon } from '../components/ui/InlineIcon'
// Bosh sahifa: o'quvchi to'xtagan joyidan davom etadi (docs/oquv-oqimi.md).
//   chapda  — navbatdagi qadam va yo'l xaritasi (A1 → C1, kerak bo'lsa IELTS)
//   o'ngda  — ketma-ketlik, XP, 7 kunlik faollik va keyingi qadamlar
import { Link, Navigate } from 'react-router-dom';
import { useMemo } from 'react';
import { useTranslation } from 'react-i18next';
import { Cosmos } from '@/components/layout/Cosmos';
import { AppShell } from '@/components/layout/AppShell';
import { Topbar } from '@/components/layout/Topbar';
import { SmartCards } from '@/components/path/learner';
import { ContinueCard, StageMap, StepIcon, stepName, unitName } from '@/components/path/parts';
import { useLevelsPath } from '@/lib/path/usePath';
import { upcoming, type NextStep } from '@/lib/path/types';
import { useStreak } from '@/lib/useStreak';
import { useAuth } from '@/store/auth';
import { xpOf } from '@/store/progress';
import { useActivity, type ActivityKind } from '@/store/activity';
import { ARTICLES, getTodaysArticle } from '@/data/articles/daily-articles';
import { useArticleFit, useHistory } from '@/lib/path/useLearner';
import { useUserArticles } from '@/store/userArticles';

export function Dashboard() {
  const { t } = useTranslation();
  const user = useAuth(s => s.user);
  const hasLevel = useAuth(s => !!s.onboarding.level);
  const { stages, current, next, nextIelts, loading, error } = useLevelsPath();
  if (user?.role === 'dtm') return <Navigate to="/dtm/home" replace />;
  const name = user?.name?.trim().split(' ')[0];

  return (
    <>
      <Cosmos />
      <AppShell>
        <Topbar variant="banner" bannerEmoji="👋" bannerTitle={name ? t('path.hello', { name }) : t('path.helloPlain')} bannerSubtitle={t('path.homeSub')} />

        <section className="grid lg:grid-cols-[minmax(0,1fr)_320px] grid-cols-1 gap-5 flex-1 min-h-0 content-start lg:content-stretch lg:overflow-hidden overflow-y-auto">
          <div className="flex flex-col gap-5 min-w-0 lg:overflow-y-auto lg:pb-2 lg:pr-1">
            {error && <p role="status" className="px-1 text-sm text-amber-300">{t('path.loadError')}</p>}
            {loading ? <div aria-busy="true" className="crystal-card min-h-[190px] shrink-0 animate-pulse" /> : (
              <div className="flex shrink-0 flex-col gap-3">
                {next ? <ContinueCard next={next} /> : (
                  <section className="crystal-card p-6 text-lg font-bold text-white">{t('path.examWinLast')}</section>
                )}
                {nextIelts && <ContinueCard next={nextIelts} compact />}
                <SmartCards />
              </div>
            )}

            <section className="glass-panel shrink-0 p-4 sm:p-6">
              <div className="mb-4 flex flex-wrap items-baseline justify-between gap-2">
                <h2 className="text-lg font-bold text-white">{t('path.mapTitle')}</h2>
                <Link to="/placement" className="text-sm text-cosmic-sky hover:text-white transition">{hasLevel ? t('path.placementLink') : t('path.placementBtn')}</Link>
              </div>
              <StageMap stages={stages} />
            </section>

            <DailyArticleStrip />
          </div>

          <RightSidebar steps={loading ? [] : upcoming(current, 4).slice(1)} />
        </section>
      </AppShell>
    </>
  );
}

// ───────────────────────── Daily Article strip ─────────────────────────

function DailyArticleStrip() {
  const { t } = useTranslation();
  const userList = useUserArticles(s => s.list);
  // O'quvchi so'z boyligiga eng mos o'qilmagan maqola (lib/articleFit.ts); o'z maqolasi qo'shilgan kunlarda ham.
  const fit = useArticleFit();
  const a = [...ARTICLES].sort((x, y) => (fit(y.id)?.score ?? -9) - (fit(x.id)?.score ?? -9))[0] ?? getTodaysArticle(userList);
  const known = fit(a.id)?.coverage;
  return (
    <Link to={`/library/${a.id}`}
          className="group glass-panel shrink-0 flex items-center gap-3 px-3 py-2 hover:-translate-y-0.5 transition">
      {a.cover && (
        <img src={a.cover} alt="" className="w-10 h-10 rounded-lg object-cover shrink-0 border border-white/10" />
      )}
      <span className="px-1.5 py-0.5 rounded-full bg-cosmic-mint text-slate-900 text-[8px] font-bold tracking-widest uppercase whitespace-nowrap"><InlineIcon>📰</InlineIcon> <InlineIcon>{t('dashboard.todayBadge')}</InlineIcon></span>
      <span className="px-1 py-0.5 rounded text-[9px] font-bold border bg-blue-500/15 text-blue-200 border-blue-500/40">{a.cefr}</span>
      <span className="text-[10px] text-slate-400 whitespace-nowrap">{known ? t('practice.familiar', { n: Math.round(known * 100) }) : `${a.readingMin} ${t('dashboard.minRead')}`}</span>
      <h3 lang="en" className="text-sm font-bold text-white truncate flex-1 min-w-0 group-hover:text-cosmic-mint transition">{a.title}</h3>
      <span className="text-cosmic-mint text-xs font-bold whitespace-nowrap shrink-0">{t('dashboard.readArrow')}</span>
    </Link>
  );
}

// ──────────────────── Right sidebar (single tall crystal card) ────────────────────

function RightSidebar({ steps }: { steps: NextStep[] }) {
  return (
    <aside className="crystal-card crystal-tall relative flex flex-col lg:overflow-y-auto min-h-0">
      <span className="refract" />
      <div className="relative z-10 flex flex-col">
        <Totals />
        <Divider />
        <ActivityChart />
        <Divider />
        {steps.length > 0 && <><UpcomingSteps steps={steps} /><Divider /></>}
        <MotivationalQuote />
      </div>
    </aside>
  );
}

function Divider() {
  return (
    <div className="px-6">
      <div className="h-px w-full bg-gradient-to-r from-transparent via-white/15 to-transparent" />
    </div>
  );
}

function Totals() {
  const { t } = useTranslation();
  const xp = xpOf(useHistory());
  const streak = useStreak();
  return (
    <dl className="grid grid-cols-2 gap-4 px-6 py-5">
      <div>
        <dt className="text-xs text-slate-300">{t('dashboard.streak')}</dt>
        <dd className="mt-1 text-2xl font-extrabold text-white tabular-nums">{streak} <span className="text-sm font-semibold text-slate-300">{t('dashboard.daysSuffix')}</span></dd>
      </div>
      <div>
        <dt className="text-xs text-slate-300">{t('dashboard.xp')}</dt>
        <dd className="mt-1 text-2xl font-extrabold text-white tabular-nums">{xp.toLocaleString('ru')}</dd>
      </div>
    </dl>
  );
}

// ────────────────────── 7-day activity ──────────────────────

const STUDY: ActivityKind[] = ['lesson_completed', 'quiz_submitted', 'reading_completed', 'writing_submitted', 'speaking_practiced'];

function ActivityChart() {
  const { t } = useTranslation();
  const events = useActivity(s => s.events);
  const names = t('path.weekdays').split(' ');

  const data = useMemo(() => Array.from({ length: 7 }, (_, i) => {
    const day = new Date();
    day.setHours(0, 0, 0, 0);
    day.setDate(day.getDate() - (6 - i));
    const key = day.toDateString();
    return { weekday: (day.getDay() + 6) % 7, count: events.filter(e => STUDY.includes(e.kind) && new Date(e.ts).toDateString() === key).length };
  }), [events]);
  const max = Math.max(1, ...data.map(d => d.count));
  const total = data.reduce((s, d) => s + d.count, 0);

  return (
    <div className="px-6 py-5">
      <div className="flex items-baseline justify-between mb-3">
        <h3 className="text-sm font-bold text-white">{t('dashboard.progress7d')}</h3>
        <span className="text-xs text-slate-300">{t('path.activities', { n: total })}</span>
      </div>
      <div className="flex items-end gap-1.5 h-20">
        {data.map((d, i) => {
          const today = i === data.length - 1;
          return (
            <div key={i} className="flex-1 h-full flex flex-col items-center gap-1" title={t('path.activities', { n: d.count })}>
              <div className="w-full flex-1 flex items-end">
                <div className="w-full rounded-md transition-[height] duration-500"
                     style={{ height: d.count ? `${Math.max((d.count / max) * 100, 12)}%` : '4%',
                              background: !d.count ? 'rgba(255,255,255,0.12)' : today ? 'linear-gradient(180deg, #7ef7d3, #4fd6a6)' : 'rgba(126,247,211,0.5)' }} />
              </div>
              <span className={`text-[10px] ${today ? 'text-cosmic-mint font-bold' : 'text-slate-400'}`}>{names[d.weekday]}</span>
            </div>
          );
        })}
      </div>
    </div>
  );
}

// ────────────────────── Steps after the next one ──────────────────────

function UpcomingSteps({ steps }: { steps: NextStep[] }) {
  const { t } = useTranslation();
  return (
    <div className="px-6 py-5">
      <h3 className="mb-3 text-sm font-bold text-white">{t('path.upcoming')}</h3>
      <ol className="flex flex-col gap-2">
        {steps.map(({ unit, step }) => (
          <li key={step.id} className="flex items-center gap-3 rounded-xl border border-white/8 bg-white/[0.03] p-2.5">
            <span className="grid place-items-center w-9 h-9 shrink-0 rounded-lg bg-white/[0.08] text-cosmic-sky"><StepIcon kind={step.kind} /></span>
            <span className="min-w-0">
              <span className="block text-xs text-slate-400">{t(`path.kind.${step.kind}`)}</span>
              <span lang="uz" className="block truncate text-sm font-bold text-white">{step.title ?? (unit ? unitName(t, unit) : stepName(t, step))}</span>
            </span>
          </li>
        ))}
      </ol>
    </div>
  );
}

// ────────────────────── Motivational quote ──────────────────────
// Rotates daily — same quote stays for 24h so it doesn't feel random.

const QUOTES: { textKey: string; authorKey: string }[] = [
  { textKey: 'dashboard.quotes.q1.text', authorKey: 'dashboard.quotes.q1.author' },
  { textKey: 'dashboard.quotes.q2.text', authorKey: 'dashboard.quotes.q2.author' },
  { textKey: 'dashboard.quotes.q3.text', authorKey: 'dashboard.quotes.q3.author' },
  { textKey: 'dashboard.quotes.q4.text', authorKey: 'dashboard.quotes.q4.author' },
  { textKey: 'dashboard.quotes.q5.text', authorKey: 'dashboard.quotes.q5.author' },
  { textKey: 'dashboard.quotes.q6.text', authorKey: 'dashboard.quotes.q6.author' },
  { textKey: 'dashboard.quotes.q7.text', authorKey: 'dashboard.quotes.q7.author' },
];

function MotivationalQuote() {
  const { t } = useTranslation();
  const dayOfYear = useMemo(() => {
    const now = new Date();
    const start = new Date(now.getFullYear(), 0, 0);
    const diff = now.getTime() - start.getTime();
    return Math.floor(diff / 86_400_000);
  }, []);
  const q = QUOTES[dayOfYear % QUOTES.length];

  return (
    <div className="px-6 py-5 relative overflow-hidden">
      <span aria-hidden
            className="absolute top-2 left-3 text-6xl font-serif text-cosmic-mint/12 leading-none select-none pointer-events-none">
        “
      </span>
      <div className="relative z-10 pl-2">
        <p className="text-[13px] text-slate-100 leading-relaxed font-medium italic">
          {t(q.textKey)}
        </p>
        <p className="mt-2 text-[11px] text-cosmic-mint font-semibold">
          — {t(q.authorKey)}
        </p>
      </div>
    </div>
  );
}
