import { InlineIcon } from '../components/ui/InlineIcon'
// =============================================================================
// Idioms — 20 topics x 10 idioms with Uzbek / Russian meanings, an example
// sentence and a 10-question practice per topic (or mixed).
// Data: src/lib/idioms.ts (shared JSON with the Flutter app).
// =============================================================================
import { useEffect, useMemo, useRef, useState } from 'react';
import { Link, useSearchParams } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { Cosmos } from '@/components/layout/Cosmos';
import { AppShell } from '@/components/layout/AppShell';
import { Topbar } from '@/components/layout/Topbar';
import { cn } from '@/lib/cn';
import {
  IDIOM_TOPICS, IDIOMS, idiomsOf, exampleParts, exampleText, matchesIdiom, buildIdiomQuiz,
  type Idiom, type IdiomQuestion,
} from '@/lib/idioms';
import { itemKey, remember } from '@/lib/adaptive';

const LEVEL_COLORS: Record<Idiom['level'], string> = {
  B1: 'border-emerald-400/50 text-emerald-300 bg-emerald-400/10',
  B2: 'border-sky-400/50 text-sky-300 bg-sky-400/10',
  C1: 'border-violet-400/50 text-violet-300 bg-violet-400/10',
};

function speak(text: string, lang: 'en-US' | 'en-GB' = 'en-US') {
  if (typeof window === 'undefined' || !('speechSynthesis' in window)) return;
  const synth = window.speechSynthesis;
  synth.cancel();
  const u = new SpeechSynthesisUtterance(text);
  u.lang = lang;
  u.rate = 0.9;
  const voice = synth.getVoices().find(v => v.lang.replace('_', '-') === lang);
  if (voice) u.voice = voice;
  synth.speak(u);
}

/** Meaning in the reader's language first. */
function useMeaning() {
  const { i18n } = useTranslation();
  const lang = i18n.language.slice(0, 2);
  return (i: Idiom) => (lang === 'ru' ? i.ru : lang === 'en' ? i.en : i.uz);
}

export function Idioms() {
  const { t, i18n } = useTranslation();
  const [params, setParams] = useSearchParams();
  const topicId = params.get('topic') ?? IDIOM_TOPICS[0].id;
  const topic = IDIOM_TOPICS.find(x => x.id === topicId) ?? IDIOM_TOPICS[0];
  const [query, setQuery] = useState('');
  const [quiz, setQuiz] = useState<{ title: string; picks: Idiom[]; questions: IdiomQuestion[] } | null>(null);
  const en = i18n.language.startsWith('en');
  const meaning = useMeaning();
  const activeRef = useRef<HTMLButtonElement>(null);
  useEffect(() => { activeRef.current?.scrollIntoView({ block: 'nearest', inline: 'nearest' }); }, [topic.id]);

  const list = useMemo(
    () => (query.trim() ? IDIOMS.filter(i => matchesIdiom(i, query.trim())) : idiomsOf(topic.id)),
    [query, topic.id],
  );

  const pickTopic = (id: string) => { setQuery(''); setQuiz(null); setParams({ topic: id }, { replace: true }); };
  const startQuiz = (title: string, picks: Idiom[]) => setQuiz({ title, picks, questions: buildIdiomQuiz(picks, meaning) });

  return (
    <>
      <Cosmos />
      <AppShell>
        <Topbar variant="search" />

        <div className="glass-panel px-4 py-3 flex items-center gap-3 flex-wrap">
          <Link to="/vocabulary" className="text-xs text-slate-400 hover:text-white transition">← {t('idioms.back')}</Link>
          <h1 className="text-lg font-bold text-white">{t('idioms.title')}</h1>
          <span className="text-xs text-slate-400">{t('idioms.count', { n: IDIOMS.length, t: IDIOM_TOPICS.length })}</span>
          <input
            value={query}
            onChange={e => { setQuery(e.target.value); setQuiz(null); }}
            placeholder={t('idioms.search')}
            className="input-glass w-full sm:w-auto sm:flex-1 sm:max-w-xs sm:ml-auto order-last sm:order-none"
          />
          <button type="button" onClick={() => { setQuery(''); startQuiz(t('idioms.mixed'), IDIOMS); }}
                  className="px-4 py-2 rounded-full text-xs font-bold border border-amber-400/50 text-amber-200 bg-amber-400/10 hover:bg-amber-400/20 transition active:scale-[0.97]">
            {t('idioms.mixed')}
          </button>
        </div>

        <section className="grid lg:grid-cols-[280px_1fr] grid-cols-1 gap-3 lg:gap-5 flex-1 min-h-0 lg:overflow-hidden">
          <aside className="glass-panel p-3 lg:overflow-auto">
            <p className="text-[11px] tracking-[0.2em] text-slate-400 px-2 pb-2">{t('idioms.topics')}</p>
            <div className="flex lg:flex-col gap-1.5 overflow-x-auto lg:overflow-visible">
              {IDIOM_TOPICS.map(x => (
                <button key={x.id} type="button" onClick={() => pickTopic(x.id)} ref={x.id === topic.id ? activeRef : undefined}
                        className={cn('shrink-0 text-left px-3 py-2 rounded-xl border transition',
                          x.id === topic.id && !query
                            ? 'bg-cosmic-mint/15 border-cosmic-mint/40 text-cosmic-mint'
                            : 'border-white/5 text-slate-300 hover:bg-white/[0.04]')}>
                  <span lang={en ? 'en' : 'uz'} className="block text-sm whitespace-nowrap lg:whitespace-normal">{en ? x.en : x.uz}</span>
                  {!en && <span lang="en" className="hidden lg:block text-[11px] text-slate-500">{x.en}</span>}
                </button>
              ))}
            </div>
          </aside>

          <div className="glass-panel p-4 lg:p-6 lg:overflow-auto min-h-0">
            {quiz ? (
              <IdiomQuiz key={quiz.questions.map(q => q.id).join()} title={quiz.title} questions={quiz.questions}
                         onAgain={() => setQuiz(q => q && { ...q, questions: buildIdiomQuiz(q.picks, meaning) })}
                         onClose={() => setQuiz(null)} />
            ) : (
              <>
                <div className="flex items-start gap-3 flex-wrap mb-4">
                  <div className="flex-1 min-w-[200px]">
                    <h2 className="text-xl font-bold text-white">
                      {query ? t('idioms.results', { n: list.length }) : <span lang={en ? 'en' : 'uz'}>{en ? topic.en : topic.uz}</span>}
                    </h2>
                    {!query && !en && <p lang="en" className="text-sm text-slate-400">{topic.en}</p>}
                  </div>
                  {!query && (
                    <button type="button" onClick={() => startQuiz(en ? topic.en : topic.uz, idiomsOf(topic.id))}
                            className="px-4 py-2 rounded-xl text-sm font-bold text-slate-900 bg-cosmic-mint hover:brightness-110 transition active:scale-[0.97]">
                      {t('idioms.practice')}
                    </button>
                  )}
                </div>
                {!query && (
                  <p className="text-xs text-slate-400 mb-4 rounded-xl border border-white/8 bg-white/[0.03] px-3 py-2">
                    {t('idioms.note')}
                  </p>
                )}
                {list.length === 0 ? (
                  <p className="text-slate-400 text-sm py-10 text-center">{t('idioms.noResults')}</p>
                ) : (
                  <div className="grid xl:grid-cols-2 gap-3">
                    {list.map(i => <IdiomCard key={i.id} idiom={i} />)}
                  </div>
                )}
              </>
            )}
          </div>
        </section>
      </AppShell>
    </>
  );
}

function IdiomCard({ idiom }: { idiom: Idiom }) {
  const { t, i18n } = useTranslation();
  const meaning = useMeaning();
  const [pre, form, post] = exampleParts(idiom);
  const lang = i18n.language.slice(0, 2);
  const second = lang === 'ru' ? idiom.uz : idiom.ru;
  return (
    <article className="rounded-2xl border border-white/8 bg-white/[0.03] p-4">
      <div className="flex items-start gap-2">
        <h3 lang="en" className="flex-1 text-base font-bold text-white">{idiom.idiom}</h3>
        <span className={cn('px-2 py-0.5 rounded-full text-[10px] font-bold border', LEVEL_COLORS[idiom.level])}>{idiom.level}</span>
      </div>
      <div className="flex gap-1.5 mt-2">
        {(['en-US', 'en-GB'] as const).map(l => (
          <button key={l} type="button" onClick={() => speak(idiom.idiom, l)} aria-label={t('idioms.listen')}
                  className="px-2 py-0.5 rounded-full text-[10px] font-bold border border-white/12 text-slate-300 hover:bg-white/[0.06] transition">
            <InlineIcon>🔊</InlineIcon> {l === 'en-US' ? 'US' : 'UK'}
          </button>
        ))}
      </div>
      <p className="mt-2 text-cosmic-mint font-semibold leading-snug">{meaning(idiom)}</p>
      {lang !== 'en' && <p className="text-xs text-slate-400 mt-1">{lang === 'ru' ? 'UZ' : 'RU'}: <span lang={lang === 'ru' ? 'uz' : 'ru'}>{second}</span></p>}
      {lang !== 'en' && <p lang="en" className="text-xs text-slate-500 mt-1">{idiom.en}</p>}
      <div className="mt-3 flex items-start gap-2">
        <p lang="en" className="flex-1 text-sm italic text-slate-200 leading-relaxed">
          {pre}<span className="text-cosmic-mint font-semibold not-italic">{form}</span>{post}
        </p>
        <button type="button" onClick={() => speak(exampleText(idiom))} aria-label={t('idioms.listen')}
                className="text-sky-300 hover:text-white transition text-sm"><InlineIcon>🔊</InlineIcon></button>
      </div>
    </article>
  );
}

function IdiomQuiz({ title, questions, onAgain, onClose }: {
  title: string; questions: IdiomQuestion[]; onAgain: () => void; onClose: () => void;
}) {
  const { t } = useTranslation();
  const meaning = useMeaning();
  const [n, setN] = useState(0);
  const [picked, setPicked] = useState<number | null>(null);
  const [score, setScore] = useState(0);
  const done = n >= questions.length;
  const q = questions[n];

  useEffect(() => { setPicked(null); }, [n]);

  if (done) {
    return (
      <div className="max-w-lg mx-auto text-center py-10">
        <p className="text-sm text-slate-400">{title}</p>
        <p className="text-5xl font-bold text-white mt-3">{score} / {questions.length}</p>
        <p className="text-slate-300 mt-2">{t('idioms.score', { c: score, n: questions.length })}</p>
        <div className="flex gap-2 justify-center mt-6">
          <button type="button" onClick={onAgain}
                  className="px-4 py-2 rounded-xl text-sm font-bold text-slate-900 bg-cosmic-mint active:scale-[0.97] transition">{t('idioms.again')}</button>
          <button type="button" onClick={onClose}
                  className="px-4 py-2 rounded-xl text-sm font-bold border border-white/15 text-slate-200 hover:bg-white/[0.06] transition">{t('idioms.toList')}</button>
        </div>
      </div>
    );
  }

  const [pre, , post] = exampleParts(q.idiom);
  return (
    <div className="max-w-xl mx-auto">
      <div className="flex items-center justify-between text-xs text-slate-400">
        <span>{title}</span>
        <span>{n + 1} / {questions.length}</span>
      </div>
      <div className="h-1 rounded-full bg-white/10 mt-2 overflow-hidden">
        <div className="h-full bg-cosmic-mint transition-all" style={{ width: `${(n / questions.length) * 100}%` }} />
      </div>
      <div className="mt-6 rounded-2xl border border-white/10 bg-white/[0.04] p-5">
        {q.kind === 'gap' ? (
          <>
            <p lang="en" className="text-lg text-white leading-relaxed">{pre}<span className="text-cosmic-mint">_____</span>{post}</p>
            <p className="text-sm text-slate-400 mt-2">{t('idioms.gapQ')}</p>
          </>
        ) : (
          <p className="text-lg text-white">{t('idioms.meaningQ', { idiom: q.idiom.idiom })}</p>
        )}
      </div>
      <div lang={q.kind === 'gap' ? 'en' : undefined} className="mt-4 grid gap-2">
        {q.options.map((o, i) => (
          <button key={o} type="button" disabled={picked !== null}
                  onClick={() => { setPicked(i); remember({ [itemKey('idiom', q.idiom.id)]: i === q.correct }); if (i === q.correct) setScore(s => s + 1); }}
                  className={cn('text-left px-4 py-3 rounded-xl border text-sm transition',
                    picked === null && 'border-white/10 text-slate-200 hover:bg-white/[0.06] active:scale-[0.99]',
                    picked !== null && i === q.correct && 'border-emerald-400/60 bg-emerald-400/15 text-emerald-200',
                    picked !== null && i === picked && i !== q.correct && 'border-rose-400/60 bg-rose-400/15 text-rose-200',
                    picked !== null && i !== q.correct && i !== picked && 'border-white/5 text-slate-500')}>
            {o}
          </button>
        ))}
      </div>
      {picked !== null && (
        <div className="mt-4">
          <p className="text-sm text-slate-300">
            <b lang="en" className="text-white">{q.idiom.idiom}</b> — {meaning(q.idiom)}
          </p>
          <p lang="en" className="text-xs text-slate-400 italic mt-1">{exampleText(q.idiom)}</p>
          <button type="button" onClick={() => setN(x => x + 1)}
                  className="mt-4 w-full px-4 py-2.5 rounded-xl text-sm font-bold text-slate-900 bg-cosmic-mint active:scale-[0.98] transition">
            {n + 1 === questions.length ? t('idioms.finish') : t('idioms.next')}
          </button>
        </div>
      )}
    </div>
  );
}
