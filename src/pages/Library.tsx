import { InlineIcon } from '../components/ui/InlineIcon'
// =============================================================================
// Library — categorised content hub.
// Categories shown depend on the learner's "track":
//   • student      → kid-friendly content (stories, songs, cartoons…)
//   • ielts        → Cambridge tests, articles, writing samples, speaking bank
//   • abituriyent  → DTM samples, grammar, vocab + general articles
// The track auto-defaults from the user role but can be switched manually.
// =============================================================================
import { useEffect, useMemo, useState } from 'react';
import { Link } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { Cosmos } from '@/components/layout/Cosmos';
import { AppShell } from '@/components/layout/AppShell';
import { Topbar } from '@/components/layout/Topbar';
import { useAuth } from '@/store/auth';
import { useUserArticles } from '@/store/userArticles';
import { useArticleFit } from '@/lib/path/useLearner';
import { learning } from '@/lib/api';
import type { CambridgeBook } from '@/types';
import {
  ARTICLES, ALL_ARTICLE_TOPICS, getTodaysArticle, searchArticles, type Article,
} from '@/data/articles/daily-articles';
import { ALL_CEFR, type CEFR } from '@/data/vocabulary/cambridge-bank';
import {
  ALL_CATEGORIES, TRACK_CATEGORIES, TRACK_LABELS,
  type CategoryKind, type LearnerTrack,
} from '@/data/library/categories';

const catKey = (id: string) => id.replace(/-/g, '_');

const CEFR_COLORS: Record<CEFR, string> = {
  A1: 'bg-emerald-400/15 text-emerald-300 border-emerald-400/40',
  A2: 'bg-emerald-500/15 text-emerald-200 border-emerald-500/40',
  B1: 'bg-cosmic-sky/15 text-cosmic-sky border-cosmic-sky/40',
  B2: 'bg-blue-500/15 text-blue-200 border-blue-500/40',
  C1: 'bg-violet-500/15 text-violet-200 border-violet-500/40',
  C2: 'bg-fuchsia-500/15 text-fuchsia-200 border-fuchsia-500/40',
};

export function Library() {
  const { t } = useTranslation();
  const user       = useAuth(s => s.user);
  const onboarding = useAuth(s => s.onboarding);

  // Track is fully derived from the role + onboarding goal — no manual switcher.
  const track: LearnerTrack = useMemo(() => {
    if (user?.role === 'student') return 'student';
    if (onboarding?.goal === 'dtm') return 'abituriyent';
    return 'ielts';
  }, [user?.role, onboarding?.goal]);

  const categories = TRACK_CATEGORIES[track];
  const [activeCat, setActiveCat] = useState<CategoryKind>(categories[0]);

  // Reset when track changes (rare — only after a profile update)
  useEffect(() => { setActiveCat(categories[0]); }, [track]); // eslint-disable-line

  return (
    <>
      <Cosmos />
      <AppShell>
        <Topbar variant="banner" bannerTitle={t('library.title')} bannerSubtitle={t('library.subtitle')} />

        {/* Category tabs + auto-detected track badge */}
        <div className="glass-panel px-3 py-2 flex items-center gap-1.5 flex-wrap overflow-x-auto">
          <Link to="/profile"
                title={t('ui.lib.trackHint')}
                className="flex items-center gap-2 px-3 py-1.5 rounded-full text-xs font-bold
                           bg-cosmic-mint/15 border border-cosmic-mint/45 text-cosmic-mint hover:bg-cosmic-mint/25 transition">
            <span><InlineIcon>{TRACK_LABELS[track].emoji}</InlineIcon></span>
            <span>{t(`ui.libCat.track_${track}`)}</span>
          </Link>
          <span className="text-slate-600 mx-1">·</span>
          {categories.map(cId => {
            const c = ALL_CATEGORIES[cId];
            const active = cId === activeCat;
            return (
              <button key={cId} onClick={() => setActiveCat(cId)}
                      className={`flex items-center gap-1.5 px-3 py-1.5 rounded-xl text-xs whitespace-nowrap transition
                                  ${active
                                    ? 'bg-white/10 text-white border border-white/15'
                                    : 'text-slate-400 hover:text-white hover:bg-white/[0.04]'}`}>
                <span><InlineIcon>{c.emoji}</InlineIcon></span>
                <span className="font-semibold">{t(`ui.libCat.${catKey(c.id)}`)}</span>
              </button>
            );
          })}
        </div>

        {/* Active category content */}
        <section className="flex-1 min-h-0 overflow-auto">
          <CategorySection cat={activeCat} track={track} />
        </section>
      </AppShell>
    </>
  );
}

// ───────────────────────── Per-category content ─────────────────────────

function CategorySection({ cat, track }: { cat: CategoryKind; track: LearnerTrack }) {
  const { t } = useTranslation();
  const meta = ALL_CATEGORIES[cat];
  return (
    <div className="flex flex-col gap-4">
      <header className="px-1">
        <p className="text-[10px] tracking-[0.25em] text-slate-400">{t(`ui.libCat.track_${track}`).toUpperCase()}</p>
        <h2 className="text-2xl font-extrabold text-white tracking-tight mt-0.5"><InlineIcon>{meta.emoji}</InlineIcon> {t(`ui.libCat.${catKey(cat)}`)}</h2>
        <p className="text-sm text-slate-300 mt-1">{t(`ui.libCat.${catKey(cat)}_d`)}</p>
      </header>

      {cat === 'articles'        && <ArticlesList />}
      {cat === 'cambridge'       && <CambridgeMaterials />}
      {cat === 'practice-tests'  && <PracticeTests />}
      {cat === 'writing-samples' && <PlaceholderGrid items={WRITING_SAMPLES_PLACEHOLDER} />}
      {cat === 'speaking-bank'   && <PlaceholderGrid items={SPEAKING_BANK_PLACEHOLDER} />}
      {cat === 'stories'         && <PlaceholderGrid items={STORIES_PLACEHOLDER} />}
      {cat === 'songs'           && <PlaceholderGrid items={SONGS_PLACEHOLDER} />}
      {cat === 'cartoons'        && <PlaceholderGrid items={CARTOONS_PLACEHOLDER} />}
      {cat === 'phonics'         && <PlaceholderGrid items={PHONICS_PLACEHOLDER} />}
      {cat === 'vocab-games'     && <PlaceholderGrid items={VOCAB_GAMES_PLACEHOLDER} />}
      {cat === 'dtm-samples'     && <PlaceholderGrid items={DTM_SAMPLES_PLACEHOLDER} />}
      {cat === 'dtm-grammar'     && <PlaceholderGrid items={DTM_GRAMMAR_PLACEHOLDER} />}
      {cat === 'dtm-vocab'       && <PlaceholderGrid items={DTM_VOCAB_PLACEHOLDER} />}
      {cat === 'news'            && <PlaceholderGrid items={NEWS_PLACEHOLDER} />}
    </div>
  );
}

// ───────────────────────── Articles (live data) ─────────────────────────

function ArticlesList() {
  const { t } = useTranslation();
  const userList = useUserArticles(s => s.list);
  const [query, setQuery] = useState('');
  const [cefrFilter, setCefr] = useState<Set<string>>(new Set());
  const [topicFilter, setTopic] = useState<Set<string>>(new Set());

  // Tavsiya: so'z boyligiga eng mos, hali o'qilmagan maqola (lib/articleFit.ts); ro'yxat ham shu tartibda.
  const fit = useArticleFit();
  const ranked = useMemo(() => [...ARTICLES].sort((a, b) => (fit(b.id)?.score ?? -9) - (fit(a.id)?.score ?? -9)), [fit]);
  const today = ranked[0] ?? getTodaysArticle(userList);
  const filtered = useMemo(() => {
    const place = new Map(ranked.map((a, i) => [a.id, i]));
    return searchArticles(query, cefrFilter, topicFilter, userList).filter(a => a.id !== today.id)
      .sort((a, b) => (place.get(a.id) ?? -1) - (place.get(b.id) ?? -1)); // o'quvchining o'z maqolalari birinchi
  }, [query, cefrFilter, topicFilter, today.id, userList, ranked]);
  const allTopics = useMemo(() => {
    const set = new Set<string>(ALL_ARTICLE_TOPICS);
    userList.forEach(a => a.topics.forEach(t => set.add(t)));
    return Array.from(set).sort();
  }, [userList]);

  function toggle<T>(set: Set<T>, value: T, setter: (s: Set<T>) => void) {
    const n = new Set(set);
    n.has(value) ? n.delete(value) : n.add(value);
    setter(n);
  }

  return (
    <>
      <div className="flex justify-end -mb-1">
        <Link to="/library/new"
              className="inline-flex items-center gap-1.5 px-4 py-2 rounded-full text-xs font-bold
                         bg-cosmic-mint/15 border border-cosmic-mint/45 text-cosmic-mint hover:bg-cosmic-mint/25 transition">
          {t('library.newArticle')}
        </Link>
      </div>

      <FeaturedCard article={today} />

      <div className="glass-panel px-4 py-3 flex items-center gap-3 flex-wrap">
        <input value={query} onChange={e => setQuery(e.target.value)}
               placeholder={t('library.searchPlaceholder')}
               className="input-glass max-w-xs flex-1" />

        <div className="flex gap-1.5">
          {ALL_CEFR.map(c => (
            <button key={c} onClick={() => toggle(cefrFilter, c, setCefr)}
                    className={`px-2.5 py-1 rounded-full text-[11px] font-bold border transition
                                ${cefrFilter.has(c) ? CEFR_COLORS[c] : 'border-white/10 text-slate-400 hover:bg-white/[0.05]'}`}>
              {c}
            </button>
          ))}
        </div>

        <span className="text-slate-600 text-xs">·</span>

        <div lang="en" className="flex gap-1.5 flex-wrap">
          {allTopics.map(t => (
            <button key={t} onClick={() => toggle(topicFilter, t, setTopic)}
                    className={`px-2 py-0.5 rounded-full text-[10px] uppercase tracking-wide transition
                                ${topicFilter.has(t)
                                  ? 'bg-cosmic-mint/15 border border-cosmic-mint/45 text-cosmic-mint'
                                  : 'border border-white/8 text-slate-400 hover:bg-white/[0.05]'}`}>
              {t}
            </button>
          ))}
        </div>

        <span className="ml-auto text-xs text-slate-400">
          {t('ui.art.count', { n: filtered.length })}
        </span>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 pb-4">
        {filtered.length === 0
          ? <div className="col-span-full glass-panel p-8 text-center text-slate-300">
              <p className="text-3xl mb-2"><InlineIcon>📭</InlineIcon></p>
              <p>{t('library.noMatches')}</p>
            </div>
          : filtered.map(a => <ArchiveCard key={a.id} a={a} />)}
      </div>
    </>
  );
}

function FeaturedCard({ article }: { article: Article }) {
  const { t } = useTranslation();
  return (
    <Link to={`/library/${article.id}`}
          className="glass-panel p-0 overflow-hidden block group hover:-translate-y-0.5 transition">
      <div className="grid grid-cols-1 md:grid-cols-[1fr_1.5fr]">
        {article.cover && (
          <div className="relative h-44 md:h-auto bg-slate-900">
            <img src={article.cover} alt="" className="w-full h-full object-cover" />
            <div className="absolute inset-0 bg-gradient-to-t from-black/70 via-transparent to-transparent" />
            <span className="absolute top-3 left-3 px-2 py-1 rounded-full bg-cosmic-mint text-slate-900 text-[10px] font-bold tracking-wider uppercase">
              <InlineIcon>{t('practice.forYou')}</InlineIcon>
            </span>
          </div>
        )}
        <div className="p-6 flex flex-col gap-3">
          <div className="flex flex-wrap gap-2">
            <span className={`px-2 py-0.5 rounded text-[10px] font-bold border ${CEFR_COLORS[article.cefr]}`}>{article.cefr}</span>
            <span className="px-2 py-0.5 rounded-full bg-white/[0.04] border border-white/8 text-[10px] text-slate-300">{article.readingMin} {t('library.minRead')}</span>
            <Familiar id={article.id} />
            {article.topics.map(t => (
              <span lang="en" key={t} className="px-2 py-0.5 rounded-full text-[10px] uppercase tracking-wide bg-white/[0.04] border border-white/8 text-slate-300">{t}</span>
            ))}
          </div>
          <h2 lang="en" className="text-2xl font-bold text-white leading-tight group-hover:text-cosmic-mint transition">
            {article.title}
          </h2>
          {article.subtitle && <p lang="en" className="text-sm text-slate-300 leading-relaxed">{article.subtitle}</p>}
          <span className="mt-auto inline-flex items-center gap-1.5 text-cosmic-mint text-sm font-bold">
            {t('library.readNow')} <span aria-hidden>→</span>
          </span>
        </div>
      </div>
    </Link>
  );
}

/** Maqoladagi so'zlarning necha foizi tanish. */
function Familiar({ id }: { id: string }) {
  const { t } = useTranslation();
  const fit = useArticleFit()(id);
  return fit && <span className="text-[10px] font-semibold text-cosmic-mint">{t('practice.familiar', { n: Math.round(fit.coverage * 100) })}</span>;
}

function ArchiveCard({ a }: { a: Article }) {
  const { t } = useTranslation();
  return (
    <Link to={`/library/${a.id}`}
          className="glass-panel p-0 overflow-hidden block group hover:-translate-y-0.5 transition">
      {a.cover && (
        <div className="relative h-32 bg-slate-900 overflow-hidden">
          <img src={a.cover} alt="" className="w-full h-full object-cover group-hover:scale-105 transition duration-500" />
          <div className="absolute inset-0 bg-gradient-to-t from-black/60 to-transparent" />
        </div>
      )}
      <div className="p-4 flex flex-col gap-2">
        <div className="flex flex-wrap gap-1.5">
          <span className={`px-1.5 py-0.5 rounded text-[9px] font-bold border ${CEFR_COLORS[a.cefr]}`}>{a.cefr}</span>
          <span className="text-[10px] text-slate-400">{a.readingMin} {t('ui.lib.minShort')}</span>
          <Familiar id={a.id} />
          <span className="text-slate-600">·</span>
          {a.topics.slice(0, 2).map(t => <span lang="en" key={t} className="text-[10px] text-slate-400 uppercase tracking-wide">{t}</span>)}
        </div>
        <h3 lang="en" className="text-base font-bold text-white leading-snug group-hover:text-cosmic-mint transition">{a.title}</h3>
        {a.subtitle && <p lang="en" className="text-xs text-slate-400 line-clamp-2">{a.subtitle}</p>}
      </div>
    </Link>
  );
}

// ───────────────────────── Cambridge materials (live) ─────────────────────────

function CambridgeMaterials() {
  const { t } = useTranslation();
  // First 4 cards are the always-on built-in Test 1 content. The rest are
  // real Cambridge Reading PDFs the dev has uploaded + parsed in /dev
  // (Books tab) — read from Supabase so they show up for every real user,
  // not just the founder's own browser.
  const [books, setBooks] = useState<CambridgeBook[]>([]);
  useEffect(() => {
    learning.getCambridgeBooksList().then(list =>
      setBooks(list.filter(b => b.kind === 'cambridge_ielts' && b.parts.length > 0))
    );
  }, []);

  const items = [
    { to: '/listening', emoji: '🎧', title: 'Cambridge IELTS 18 — Listening',  desc: t('ui.lib.dListening'), badge: t('ui.lib.ready') },
    { to: '/reading',   emoji: '📖', title: 'Cambridge IELTS 18 — Reading',    desc: t('ui.lib.dReading'), badge: t('ui.lib.ready') },
    { to: '/writing',   emoji: '✍️', title: 'Cambridge IELTS 18 — Writing',    desc: t('ui.lib.dWriting'), badge: t('ui.lib.aiGraded') },
    { to: '/speaking',  emoji: '🎤', title: `Speaking — ${t('ui.lib.fullMock')}`, desc: t('ui.lib.dSpeaking'), badge: t('ui.lib.aiGraded') },
    ...books.map(b => {
      const totalQ = b.parts.reduce((s, p) => s + p.questions.length, 0);
      return {
        to: `/reading?test=${b.id}`,
        emoji: '📘',
        title: b.testNumber != null ? `${b.title} — Test ${b.testNumber}` : b.title,
        desc: t('ui.lib.dBook', { sections: b.parts.length, questions: totalQ }),
        badge: b.module && b.module !== 'unknown' ? b.module : 'live',
      };
    }),
  ];
  return <LinkGrid items={items} />;
}

function PracticeTests() {
  const { t } = useTranslation();
  const items = [
    { to: '/listening', emoji: '🎧', title: `Listening — ${t('ui.lib.fullMock')}`, desc: t('ui.lib.pListening'), badge: 'live' },
    { to: '/reading',   emoji: '📖', title: `Reading — ${t('ui.lib.fullMock')}`, desc: t('ui.lib.pReading'), badge: 'live' },
    { to: '/writing',   emoji: '✍️', title: `Writing — ${t('ui.lib.fullMock')}`, desc: t('ui.lib.pWriting'), badge: 'live' },
    { to: '/speaking',  emoji: '🎤', title: `Speaking — ${t('ui.lib.fullMock')}`, desc: t('ui.lib.pSpeaking'), badge: 'live' },
  ];
  return <LinkGrid items={items} />;
}

// ───────────────────────── Reusable link grid ─────────────────────────

function LinkGrid({ items }: { items: { to: string; emoji: string; title: string; desc: string; badge?: string }[] }) {
  return (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 pb-4">
      {items.map((it, i) => (
        <Link key={i} to={it.to}
              className={`glass-panel p-5 group flex flex-col gap-2 transition
                          ${it.to === '#' ? 'opacity-60 cursor-not-allowed pointer-events-none' : 'hover:-translate-y-0.5'}`}>
          <div className="flex items-center justify-between">
            <span className="text-3xl"><InlineIcon>{it.emoji}</InlineIcon></span>
            {it.badge && (
              <span className={`px-2 py-0.5 rounded-full text-[9px] font-bold border
                               ${it.badge === 'live' ? 'bg-cosmic-mint/15 border-cosmic-mint/45 text-cosmic-mint'
                                 : it.badge === 'soon' ? 'bg-white/[0.04] border-white/10 text-slate-400'
                                 : 'bg-cosmic-sky/15 border-cosmic-sky/45 text-cosmic-sky'}`}>
                {it.badge}
              </span>
            )}
          </div>
          <h3 className="text-base font-bold text-white leading-snug group-hover:text-cosmic-mint transition">{it.title}</h3>
          <p className="text-xs text-slate-400">{it.desc}</p>
        </Link>
      ))}
    </div>
  );
}

// ───────────────────────── Placeholder grid (coming-soon items) ─────────────────────────

/** id → ui.libPh.<id> (description) and, without a `title`, ui.libPh.<id>_t. */
interface PlaceholderItem { emoji: string; id: string; title?: string; }

function PlaceholderGrid({ items }: { items: PlaceholderItem[] }) {
  const { t } = useTranslation();
  return (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 pb-4">
      {items.map(it => (
        <div key={it.id}
             className="glass-panel p-5 opacity-80 flex flex-col gap-2">
          <div className="flex items-center justify-between">
            <span className="text-3xl"><InlineIcon>{it.emoji}</InlineIcon></span>
            <span className="px-2 py-0.5 rounded-full text-[9px] font-bold bg-white/[0.04] border border-white/10 text-slate-400">{t('ui.lib.soon')}</span>
          </div>
          <h3 lang={it.title ? 'en' : undefined} className="text-base font-bold text-white leading-snug">{it.title ?? t(`ui.libPh.${it.id}_t`)}</h3>
          <p className="text-xs text-slate-400">{t(`ui.libPh.${it.id}`)}</p>
        </div>
      ))}
      <div className="glass-panel p-5 border-dashed border-2 border-white/10 grid place-items-center text-center text-slate-400 min-h-[140px]">
        <div>
          <p className="text-2xl mb-1">＋</p>
          <p className="text-xs">{t('library.moreSoon')}</p>
        </div>
      </div>
    </div>
  );
}

// ─── Static placeholder lists per category ──────────────────────────────────────

const STORIES_PLACEHOLDER: PlaceholderItem[] = [
  { emoji: '🐰', id: 'st0', title: 'The Tortoise and the Hare' },
  { emoji: '🦁', id: 'st1', title: 'The Lion and the Mouse' },
  { emoji: '🐺', id: 'st2', title: 'The Boy Who Cried Wolf' },
  { emoji: '🌳', id: 'st3', title: 'The Giving Tree' },
  { emoji: '🧚', id: 'st4', title: 'Cinderella' },
];
const SONGS_PLACEHOLDER: PlaceholderItem[] = [
  { emoji: '🎵', id: 'so0', title: 'Old MacDonald Had a Farm' },
  { emoji: '🎵', id: 'so1', title: 'If You\'re Happy and You Know It' },
  { emoji: '🎵', id: 'so2', title: 'Twinkle Twinkle Little Star' },
  { emoji: '🎵', id: 'so3', title: 'Head, Shoulders, Knees and Toes' },
];
const CARTOONS_PLACEHOLDER: PlaceholderItem[] = [
  { emoji: '🎬', id: 'ca0', title: 'Peppa Pig — Muddy Puddles' },
  { emoji: '🎬', id: 'ca1', title: 'Bluey — Magic Xylophone' },
  { emoji: '🎬', id: 'ca2', title: 'Adventure Time — clip pack' },
];
const PHONICS_PLACEHOLDER: PlaceholderItem[] = [
  { emoji: '🅰️', id: 'ph0' },
  { emoji: '🔤', id: 'ph1' },
  { emoji: '🗣', id: 'ph2' },
];
const VOCAB_GAMES_PLACEHOLDER: PlaceholderItem[] = [
  { emoji: '🎮', id: 'vg0' },
  { emoji: '🧩', id: 'vg1' },
  { emoji: '🎯', id: 'vg2', title: 'Spelling Bee' },
];
const WRITING_SAMPLES_PLACEHOLDER: PlaceholderItem[] = [
  { emoji: '✍️', id: 'ws0' },
  { emoji: '✍️', id: 'ws1' },
  { emoji: '✍️', id: 'ws2' },
  { emoji: '✍️', id: 'ws3' },
];
const SPEAKING_BANK_PLACEHOLDER: PlaceholderItem[] = [
  { emoji: '🎤', id: 'sb0' },
  { emoji: '🎤', id: 'sb1' },
  { emoji: '🎤', id: 'sb2' },
];
const DTM_SAMPLES_PLACEHOLDER: PlaceholderItem[] = [
  { emoji: '📄', id: 'ds0' },
  { emoji: '📄', id: 'ds1' },
  { emoji: '📄', id: 'ds2' },
];
const DTM_GRAMMAR_PLACEHOLDER: PlaceholderItem[] = [
  { emoji: '📐', id: 'dg0' },
  { emoji: '📐', id: 'dg1' },
  { emoji: '📐', id: 'dg2' },
  { emoji: '📐', id: 'dg3' },
];
const DTM_VOCAB_PLACEHOLDER: PlaceholderItem[] = [
  { emoji: '🗂', id: 'dv0' },
  { emoji: '🗂', id: 'dv1' },
  { emoji: '🗂', id: 'dv2' },
];
const NEWS_PLACEHOLDER: PlaceholderItem[] = [
  { emoji: '📰', id: 'nw0', title: 'BBC Learning English — 6 Minute' },
  { emoji: '📰', id: 'nw1', title: 'Voice of America — Special English' },
  { emoji: '📰', id: 'nw2', title: 'Breaking News English — daily' },
];
