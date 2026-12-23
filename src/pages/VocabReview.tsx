import { InlineIcon } from '../components/ui/InlineIcon'
// =============================================================================
// So'zlarni takrorlash: kartochkalar umumiy xotiradan (FSRS, lib/adaptive.ts) — ilovada yoki saytda o'rganilgan,
// takrorlash vaqti kelgan so'zlar, eng ko'p unutilgani birinchi. Eski SM-2 ro'yxatidagi so'zlar ham shu yerga
// qo'shiladi va birinchi javobdan keyin umumiy xotiraga o'tadi.
// =============================================================================
import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { Cosmos } from '@/components/layout/Cosmos';
import { AppShell } from '@/components/layout/AppShell';
import { Topbar } from '@/components/layout/Topbar';
import { learning } from '@/lib/api';
import { useActivity } from '@/store/activity';
import { historyNow, remember, type Grade } from '@/lib/adaptive';
import { dueWords } from '@/lib/path/useLearner';
import { loadFullDictionary } from '@/data/vocabulary/lookup';
import { ruFor } from '@/data/vocabulary/ru';

/** key → ui.review.<key> */
const RATINGS: { key: string; grade: Grade; quality: 0 | 3 | 4 | 5; tint: string }[] = [
  { key: 'again', grade: 1, quality: 0, tint: 'border-rose-400/40 text-rose-300 hover:bg-rose-400/10' },
  { key: 'hard',  grade: 2, quality: 3, tint: 'border-amber-300/40 text-amber-200 hover:bg-amber-300/10' },
  { key: 'good',  grade: 3, quality: 4, tint: 'border-cosmic-mint/40 text-cosmic-mint hover:bg-cosmic-mint/10' },
  { key: 'easy',  grade: 4, quality: 5, tint: 'border-cosmic-sky/40 text-cosmic-sky hover:bg-cosmic-sky/10' },
];

/** Bir o'tirishda ko'pi bilan. */
const SESSION = 40;

interface Card { word: string; ipa: string; meaning: string; hint: string; example: string; /** Eski SM-2 ro'yxatidagi raqami. */ oldId?: string }

async function loadCards(ru: boolean): Promise<Card[]> {
  const due = dueWords(historyNow());
  const [dictionary, old] = await Promise.all([loadFullDictionary(), learning.getDueVocab().catch(() => [])]);
  const byWord = new Map(dictionary.map(e => [e.en.toLowerCase(), e]));
  const cards = due.flatMap((w): Card[] => {
    const e = byWord.get(w.toLowerCase());
    return e ? [{ word: w, ipa: e.phonetic ?? '', meaning: (ru && ruFor(e.en)) || e.uz, hint: e.defEn ?? '', example: e.exampleEn ?? '' }] : [];
  });
  const known = historyNow();
  const rest = old.filter(w => !known[w.word.toLowerCase()]).map((w): Card => ({ word: w.word.toLowerCase(), ipa: w.phonetic, meaning: w.definition, hint: '', example: w.example ?? '', oldId: w.id }));
  return [...cards, ...rest].slice(0, SESSION);
}

export function VocabReview() {
  const { t, i18n } = useTranslation();
  const log = useActivity(s => s.log);

  const [queue, setQueue]   = useState<Card[] | null>(null);
  const [reviewed, setReviewed] = useState(0);
  const [revealed, setRevealed] = useState(false);

  useEffect(() => {
    loadCards(i18n.language.startsWith('ru')).then(setQueue).catch(() => setQueue([]));
  }, []); // eslint-disable-line react-hooks/exhaustive-deps

  if (!queue) {
    return (
      <>
        <Cosmos />
        <AppShell>
          <Topbar variant="search" />
          <div className="grid place-items-center flex-1 text-slate-300">{t('common.loading')}</div>
        </AppShell>
      </>
    );
  }

  const current = queue[0];

  function rate({ grade, quality }: (typeof RATINGS)[number]) {
    remember({ [current.word]: grade });
    if (current.oldId) learning.reviewVocab(current.oldId, quality).catch(() => {});
    log('vocab_reviewed', { word: current.word, quality });
    setReviewed(n => n + 1);
    setRevealed(false);
    setQueue(q => q!.slice(1));
  }

  return (
    <>
      <Cosmos />
      <AppShell>
        <Topbar variant="banner" bannerEmoji="📇" bannerTitle={t('ui.voc.dailyReview')}
                bannerSubtitle={t('ui.review.sub')} />

        <section className="glass-panel p-8 max-w-xl mx-auto w-full flex-1 min-h-0 flex flex-col overflow-auto">
          {queue.length === 0 ? (
            <div className="grid place-items-center flex-1 text-center gap-2">
              <p className="text-4xl mb-2"><InlineIcon>{reviewed > 0 ? '🌟' : '📭'}</InlineIcon></p>
              <p className="text-xl font-bold text-white">
                {reviewed > 0 ? t('ui.review.doneN', { n: reviewed }) : t('ui.review.nothing')}
              </p>
              <p className="text-sm text-slate-400 mb-4">
                {reviewed > 0 ? t('ui.review.later') : t('ui.review.browse')}
              </p>
              <Link to="/vocabulary" className="px-5 py-2.5 rounded-full text-sm font-bold bg-cosmic-mint/15 border border-cosmic-mint/40 text-cosmic-mint hover:bg-cosmic-mint/25 transition">
                {t('ui.review.back')}
              </Link>
            </div>
          ) : (
            <>
              <p className="text-xs text-slate-400 mb-6 tabular-nums">{t('ui.review.left', { n: queue.length })}</p>

              <div className="flex-1 grid place-items-center text-center">
                <div>
                  <p lang="en" className="text-4xl font-extrabold text-white mb-2">{current.word}</p>
                  <p className="text-slate-400 italic mb-6">{current.ipa}</p>

                  {revealed ? (
                    <div className="max-w-sm">
                      <p className="text-lg font-semibold text-slate-100">{current.meaning}</p>
                      {current.hint && <p lang="en" className="mt-2 text-sm text-slate-300">{current.hint}</p>}
                      {current.example && <p lang="en" className="text-sm text-cosmic-mint italic mt-3">"{current.example}"</p>}
                    </div>
                  ) : (
                    <button onClick={() => setRevealed(true)}
                            className="px-6 py-3 rounded-full text-sm font-bold border border-white/15 text-slate-200 hover:bg-white/[0.06] transition">
                      {t('ui.review.show')}
                    </button>
                  )}
                </div>
              </div>

              {revealed && (
                <div className="grid grid-cols-4 gap-2 mt-6">
                  {RATINGS.map(r => (
                    <button key={r.key} onClick={() => rate(r)}
                            className={`py-3 rounded-xl border text-sm font-bold transition active:scale-[0.97] ${r.tint}`}>
                      {t(`ui.review.${r.key}`)}
                    </button>
                  ))}
                </div>
              )}
            </>
          )}
        </section>
      </AppShell>
    </>
  );
}
