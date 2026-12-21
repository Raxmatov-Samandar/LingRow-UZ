import { InlineIcon } from '../components/ui/InlineIcon'
// =============================================================================
// Memory Lab — neuroscience-backed 6-stage word mastery journey.
//
// Why this works:
//   • Multimodal encoding (Paivio) — see + hear + image + story = 5 retrieval paths
//   • Generation effect (Slamecka & Graf) — words YOU produce stick 40% better
//   • Emotional tagging (Cahill & McGaugh) — amygdala + hippocampus = stronger memory
//   • Active retrieval (Roediger & Karpicke) — testing > re-reading
// =============================================================================
import { useEffect, useMemo, useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { Trans, useTranslation } from 'react-i18next';
import { motion, AnimatePresence } from 'framer-motion';
import { Cosmos } from '@/components/layout/Cosmos';
import { AppShell } from '@/components/layout/AppShell';
import { Topbar } from '@/components/layout/Topbar';
import { CAMBRIDGE_BANK, type DictEntry } from '@/data/vocabulary/cambridge-bank';
import { useMemoryLab, STAGE_EMOJI, EMOTION_SET, ANCHOR_EMOJIS, type Stage, type WordMastery } from '@/store/memoryLab';
import { useActivity } from '@/store/activity';

const SESSION_SIZE = 5;

/** <b> in the lab strings is the English word (or a number), <c> is plain emphasis. */
const MARK = { b: <b lang="en" className="text-cosmic-mint" />, c: <b className="text-cosmic-mint" /> };

export function MemoryLab() {
  const { t } = useTranslation();
  const navigate = useNavigate();
  const log = useActivity(s => s.log);
  const masteryMap = useMemoryLab(s => s.mastery);
  const upsert = useMemoryLab(s => s.upsert);
  const isMastered = useMemoryLab(s => s.isMastered);

  // Build today's session — pick first SESSION_SIZE unmastered C1/C2 words
  const session = useMemo<DictEntry[]>(() => {
    const unmastered = CAMBRIDGE_BANK.filter(w => !isMastered(w.id));
    if (unmastered.length === 0) return CAMBRIDGE_BANK.slice(0, SESSION_SIZE);
    // Prioritise tougher words (B2+)
    const sorted = unmastered.sort((a, b) => b.cefr.localeCompare(a.cefr));
    return sorted.slice(0, SESSION_SIZE);
  }, [masteryMap]);

  const [wordIdx, setWordIdx] = useState(0);
  const [stage,   setStage]   = useState<Stage>(1);
  const [draft,   setDraft]   = useState<Partial<WordMastery>>({});
  const [done, setDone] = useState(false);

  const word = session[wordIdx];

  // Reset when word changes
  useEffect(() => {
    setStage(1);
    setDraft({ wordId: word?.id, word: word?.headword });
  }, [wordIdx, word?.id]);

  function nextStage() {
    if (stage < 6) {
      setStage((stage + 1) as Stage);
      return;
    }
    // Stage 6 → save mastery + go to next word (or finish)
    const record: WordMastery = {
      wordId:      word.id,
      word:        word.headword,
      imageAnchor: draft.imageAnchor ?? '',
      imageEmoji:  draft.imageEmoji  ?? '✨',
      story:       draft.story       ?? '',
      emotion:     draft.emotion     ?? '',
      used:        draft.used        ?? '',
      masteredAt:  Date.now(),
    };
    upsert(record);
    log('vocab_reviewed', { word: word.headword, mode: 'memory-lab', mastered: true });

    if (wordIdx + 1 < session.length) setWordIdx(wordIdx + 1);
    else                              setDone(true);
  }

  function prevStage() { if (stage > 1) setStage((stage - 1) as Stage); }

  if (!word) {
    return (
      <>
        <Cosmos />
        <AppShell>
          <Topbar variant="search" />
          <Loading />
        </AppShell>
      </>
    );
  }

  if (done) {
    return (
      <>
        <Cosmos />
        <AppShell>
          <Topbar variant="banner" bannerTitle="Memory Lab" bannerSubtitle={t('memoryLab.sessionComplete')} />
          <SessionComplete count={session.length} navigate={navigate} />
        </AppShell>
      </>
    );
  }

  return (
    <>
      <Cosmos />
      <AppShell>
        <Topbar variant="banner" bannerTitle="Memory Lab"
                bannerSubtitle={t('memoryLab.subtitle')} />

        {/* Top toolbar — progress + close */}
        <div className="glass-panel px-4 py-3 flex items-center gap-4 flex-wrap">
          <Link to="/vocabulary"
                className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full text-xs text-slate-300 hover:bg-white/[0.05] border border-white/10">
            {t('memoryLab.exitLab')}
          </Link>
          <span className="text-xs text-slate-400"><Trans i18nKey="ui.lab.wordOf" values={{ n: wordIdx + 1, t: session.length }} components={{ b: <b className="text-white" /> }} /></span>
          <span className="text-slate-600 text-xs">·</span>
          <StageDots current={stage} />
          <span className="ml-auto text-xs text-slate-400">
            <InlineIcon>🌟</InlineIcon> {t('memoryLab.masteredOverall')} <b className="text-cosmic-mint">{Object.values(masteryMap).filter(m => m.masteredAt).length}</b>
          </span>
        </div>

        {/* Stage card */}
        <section className="flex-1 grid justify-items-center [align-items:safe_center] min-h-0 overflow-auto pb-6">
          <AnimatePresence mode="wait">
            <motion.div
              key={`${word.id}-${stage}`}
              initial={{ opacity: 0, y: 14, scale: 0.98 }}
              animate={{ opacity: 1, y: 0, scale: 1 }}
              exit   ={{ opacity: 0, y: -14, scale: 0.98 }}
              transition={{ duration: 0.32, ease: [0.16, 1, 0.3, 1] }}
              className="w-full max-w-2xl glass-panel p-8"
            >
              {stage === 1 && <Stage1Exposure   word={word}   onNext={nextStage} />}
              {stage === 2 && <Stage2Image      word={word}   draft={draft} setDraft={setDraft} onNext={nextStage} onBack={prevStage} />}
              {stage === 3 && <Stage3Story      word={word}   draft={draft} setDraft={setDraft} onNext={nextStage} onBack={prevStage} />}
              {stage === 4 && <Stage4Emotion    word={word}   draft={draft} setDraft={setDraft} onNext={nextStage} onBack={prevStage} />}
              {stage === 5 && <Stage5Use        word={word}   draft={draft} setDraft={setDraft} onNext={nextStage} onBack={prevStage} />}
              {stage === 6 && <Stage6Master     word={word}   draft={draft}                       onNext={nextStage} onBack={prevStage} />}
            </motion.div>
          </AnimatePresence>
        </section>
      </AppShell>
    </>
  );
}

// ───────────────────────── Stages ─────────────────────────

function Stage1Exposure({ word, onNext }: { word: DictEntry; onNext(): void }) {
  const { t } = useTranslation();
  return (
    <div className="text-center">
      <StageHeader stage={1} />
      <h1 lang="en" className="mt-6 text-6xl font-extrabold text-white tracking-tight">{word.headword}</h1>
      <p className="mt-2 text-lg text-slate-300 italic">{word.pron.uk}</p>
      <p lang="uz" className="mt-4 text-2xl text-cosmic-mint font-semibold">{word.uz}</p>

      <div className="mt-6 rounded-2xl p-5 bg-white/[0.04] border border-white/10 text-left">
        <p lang="en" className="text-sm text-slate-200 leading-relaxed">{word.senses[0].defEn}</p>
        <p lang="uz" className="mt-2 text-sm text-slate-300 leading-relaxed">
          <span className="text-slate-500 font-mono text-[10px] mr-2">UZ</span>{word.senses[0].defUz}
        </p>
        {word.senses[0].examples[0] && (
          <p lang="en" className="mt-3 text-[13px] text-slate-300 italic border-l-2 border-cosmic-sky/40 pl-3">
            "{word.senses[0].examples[0].en}"
          </p>
        )}
      </div>

      <button onClick={onNext} className="btn-mint mt-7 px-7 py-3">{t('ui.lab.gotIt')}</button>
      <p className="mt-3 text-[11px] text-slate-500">{t('ui.lab.readTwice')}</p>
    </div>
  );
}

function Stage2Image({ word, draft, setDraft, onNext, onBack }:
  { word: DictEntry; draft: Partial<WordMastery>; setDraft: (p: Partial<WordMastery>) => void; onNext(): void; onBack(): void }) {
  const { t } = useTranslation();
  const ok = !!(draft.imageAnchor && draft.imageEmoji);
  return (
    <div>
      <StageHeader stage={2} />
      <p className="mt-3 text-lg text-slate-200 leading-relaxed">
        <Trans i18nKey="ui.lab.picture" values={{ w: word.headword }} components={MARK} />
      </p>
      <p className="mt-1 text-sm text-slate-400">{t('ui.lab.weirder')}</p>

      <label className="block mt-5 text-xs uppercase tracking-wide text-slate-300 font-semibold">{t('ui.lab.pickEmoji')}</label>
      <div className="mt-2 flex flex-wrap gap-1.5">
        {ANCHOR_EMOJIS.map(e => (
          <button key={e} onClick={() => setDraft({ ...draft, imageEmoji: e })}
                  className={`w-11 h-11 rounded-xl text-2xl transition
                              ${draft.imageEmoji === e
                                ? 'bg-cosmic-mint/20 border-2 border-cosmic-mint scale-110'
                                : 'bg-white/[0.04] border border-white/10 hover:bg-white/[0.08]'}`}>
            <InlineIcon>{e}</InlineIcon>
          </button>
        ))}
      </div>

      <label className="block mt-5 text-xs uppercase tracking-wide text-slate-300 font-semibold">{t('ui.lab.describe')}</label>
      <textarea value={draft.imageAnchor ?? ''}
                onChange={e => setDraft({ ...draft, imageAnchor: e.target.value })}
                rows={3}
                placeholder={t('ui.lab.describePh')}
                className="input-glass mt-2 resize-none" />

      <NavRow onBack={onBack} onNext={onNext} disabled={!ok} hint={t('ui.lab.needBoth')} />
    </div>
  );
}

function Stage3Story({ word, draft, setDraft, onNext, onBack }:
  { word: DictEntry; draft: Partial<WordMastery>; setDraft: (p: Partial<WordMastery>) => void; onNext(): void; onBack(): void }) {
  const { t } = useTranslation();
  const wc = (draft.story ?? '').trim().split(/\s+/).filter(Boolean).length;
  const ok = (draft.story ?? '').toLowerCase().includes(word.headword.toLowerCase()) && wc >= 6;
  return (
    <div>
      <StageHeader stage={3} />
      <p className="mt-3 text-lg text-slate-200 leading-relaxed">
        <Trans i18nKey="ui.lab.personal" values={{ w: word.headword }} components={MARK} />
      </p>
      <p className="mt-1 text-sm text-slate-400">
        {t('ui.lab.tie')}
      </p>

      <textarea value={draft.story ?? ''}
                onChange={e => setDraft({ ...draft, story: e.target.value })}
                rows={5}
                placeholder={t('ui.lab.storyPh', { w: word.headword })}
                className="input-glass mt-4 resize-none text-base" />

      <p className="mt-2 text-xs text-slate-500">
        {t('ui.lab.wc', { n: wc })} · {ok ? `✓ ${t('ui.lab.good')}` : t('ui.lab.storyNeed', { w: word.headword })}
      </p>

      <NavRow onBack={onBack} onNext={onNext} disabled={!ok} hint={ok ? '' : t('ui.lab.storyHint')} />
    </div>
  );
}

function Stage4Emotion({ word, draft, setDraft, onNext, onBack }:
  { word: DictEntry; draft: Partial<WordMastery>; setDraft: (p: Partial<WordMastery>) => void; onNext(): void; onBack(): void }) {
  const { t } = useTranslation();
  const ok = !!draft.emotion;
  return (
    <div className="text-center">
      <StageHeader stage={4} />
      <p className="mt-4 text-lg text-slate-200 leading-relaxed">
        <Trans i18nKey="ui.lab.feel" values={{ w: word.headword }} components={MARK} />
      </p>
      <p className="mt-1 text-sm text-slate-400">
        {t('ui.lab.feelWhy')}
      </p>

      <div className="mt-6 flex flex-wrap gap-3 justify-center">
        {EMOTION_SET.map(e => (
          <button key={e} onClick={() => setDraft({ ...draft, emotion: e })}
                  className={`w-16 h-16 rounded-2xl text-3xl transition
                              ${draft.emotion === e
                                ? 'bg-cosmic-mint/20 border-2 border-cosmic-mint scale-110'
                                : 'bg-white/[0.04] border border-white/10 hover:bg-white/[0.08]'}`}>
            <InlineIcon>{e}</InlineIcon>
          </button>
        ))}
      </div>

      <NavRow onBack={onBack} onNext={onNext} disabled={!ok} hint={t('ui.lab.pickOne')} />
    </div>
  );
}

function Stage5Use({ word, draft, setDraft, onNext, onBack }:
  { word: DictEntry; draft: Partial<WordMastery>; setDraft: (p: Partial<WordMastery>) => void; onNext(): void; onBack(): void }) {
  const { t } = useTranslation();
  const ok = (draft.used ?? '').trim().split(/\s+/).filter(Boolean).length >= 4;
  return (
    <div>
      <StageHeader stage={5} />
      <p className="mt-3 text-lg text-slate-200 leading-relaxed">
        <Trans i18nKey="ui.lab.useIt" components={{ b: <b className="text-cosmic-mint" />, c: <em /> }} />
      </p>
      <p className="mt-1 text-sm text-slate-400">
        {t('ui.lab.useWhy')}
      </p>

      <div className="mt-5 rounded-2xl p-4 bg-cosmic-sky/10 border border-cosmic-sky/30">
        <p className="text-xs uppercase tracking-wide text-cosmic-sky mb-1.5 font-semibold">{t('ui.lab.say3')}</p>
        <p className="text-sm text-slate-200 leading-relaxed">
          <Trans i18nKey="ui.lab.sayHow" values={{ w: word.headword }} components={{ b: <b lang="en" className="text-cosmic-mint text-lg" /> }} />
        </p>
      </div>

      <textarea value={draft.used ?? ''}
                onChange={e => setDraft({ ...draft, used: e.target.value })}
                rows={3}
                placeholder={t('ui.lab.usePh', { w: word.headword })}
                className="input-glass mt-4 resize-none" />

      <NavRow onBack={onBack} onNext={onNext} disabled={!ok} hint={ok ? '' : t('ui.lab.min4')} />
    </div>
  );
}

function Stage6Master({ word, draft, onNext, onBack }:
  { word: DictEntry; draft: Partial<WordMastery>; onNext(): void; onBack(): void }) {
  const { t } = useTranslation();
  return (
    <div className="text-center">
      <StageHeader stage={6} />
      <motion.div initial={{ scale: 0.6, opacity: 0 }} animate={{ scale: 1, opacity: 1 }}
                  transition={{ duration: 0.4, ease: [0.16, 1, 0.3, 1] }}
                  className="mt-6 text-7xl"><InlineIcon>{draft.imageEmoji ?? '🌟'}</InlineIcon></motion.div>
      <h2 lang="en" className="mt-3 text-3xl font-extrabold text-white">{word.headword}</h2>
      <p lang="uz" className="text-sm text-cosmic-mint">{word.uz}</p>

      <div className="mt-6 grid gap-2 text-left text-[13px]">
        <SummaryRow label={t('ui.lab.image')} value={draft.imageAnchor ?? ''} />
        <SummaryRow label={t('ui.lab.story')} value={draft.story ?? ''} />
        <SummaryRow label={t('ui.lab.emotion')} value={draft.emotion ?? ''} />
        <SummaryRow label={t('ui.lab.use')} value={draft.used ?? ''} />
      </div>

      <p className="mt-5 text-sm text-slate-300">{t('ui.lab.locked')}</p>

      <div className="flex justify-center gap-2 mt-6">
        <button onClick={onBack} className="btn-ghost px-5">{t('ui.lab.back')}</button>
        <button onClick={onNext} className="btn-mint px-7 py-3 text-base"><InlineIcon>🌟</InlineIcon> {t('memoryLab.masterButton').replace(/^\S+\s/, '')}</button>
      </div>
    </div>
  );
}

// ───────────────────────── Helpers ─────────────────────────

function StageHeader({ stage }: { stage: Stage }) {
  const { t } = useTranslation();
  return (
    <div className="flex items-center gap-3">
      <div className="w-12 h-12 rounded-2xl grid place-items-center text-2xl bg-cosmic-mint/15 border border-cosmic-mint/40">
        <InlineIcon>{STAGE_EMOJI[stage]}</InlineIcon>
      </div>
      <div>
        <p className="text-[10px] tracking-[0.25em] text-slate-400">{t('memoryLab.stage')} {stage}/6</p>
        <p className="text-xl font-bold text-white">{t(`ui.lab.s${stage}n`)}</p>
        <p className="text-xs text-slate-400">{t(`ui.lab.s${stage}s`)}</p>
      </div>
    </div>
  );
}

function StageDots({ current }: { current: Stage }) {
  return (
    <div className="flex gap-1">
      {([1,2,3,4,5,6] as Stage[]).map(s => (
        <span key={s}
              className={`h-1.5 rounded-full transition-all
                          ${s < current  ? 'w-6 bg-cosmic-mint'
                            : s === current ? 'w-10 bg-cosmic-mint shadow-[0_0_8px_#7ef7d3]'
                            : 'w-3 bg-white/15'}`} />
      ))}
    </div>
  );
}

function NavRow({ onBack, onNext, disabled, hint }:
  { onBack(): void; onNext(): void; disabled: boolean; hint?: string }) {
  const { t } = useTranslation();
  return (
    <>
      <div className="flex justify-between gap-2 mt-6">
        <button onClick={onBack} className="btn-ghost px-5">{t('ui.lab.back')}</button>
        <button onClick={onNext} disabled={disabled}
                className="btn-mint px-7 py-3 disabled:opacity-40 disabled:cursor-not-allowed">
          {t('ui.lab.next')}
        </button>
      </div>
      {hint && disabled && <p className="text-[11px] text-slate-500 text-right mt-1.5">{hint}</p>}
    </>
  );
}

function SummaryRow({ label, value }: { label: string; value: string }) {
  const { t } = useTranslation();
  return (
    <div className="rounded-lg px-3 py-2 bg-white/[0.03] border border-white/8 flex items-baseline gap-2">
      <span className="text-[10px] uppercase tracking-wider text-slate-400 w-16 shrink-0">{label}</span>
      <span className="text-slate-200 flex-1">{value || <em className="text-slate-500">{t('ui.lab.skipped')}</em>}</span>
    </div>
  );
}

function SessionComplete({ count, navigate }: { count: number; navigate: ReturnType<typeof useNavigate> }) {
  const { t } = useTranslation();
  return (
    <div className="flex-1 grid place-items-center">
      <div className="text-center max-w-md">
        <div className="text-7xl mb-3"><InlineIcon>🌟</InlineIcon></div>
        <h2 className="text-3xl font-extrabold text-white">{t('memoryLab.sessionDoneTitle')}</h2>
        <p className="mt-2 text-slate-300"><Trans i18nKey="ui.lab.doneText" values={{ n: count }} components={{ b: <b className="text-cosmic-mint" /> }} /></p>
        <p className="mt-4 text-xs text-slate-500 max-w-xs mx-auto">
          {t('memoryLab.tip')}
        </p>
        <div className="mt-6 flex gap-2 justify-center">
          <button onClick={() => navigate('/vocabulary')} className="btn-ghost px-5">{t('memoryLab.backToDict')}</button>
          <button onClick={() => location.reload()} className="btn-mint px-5">{t('memoryLab.runAnother')}</button>
        </div>
      </div>
    </div>
  );
}

function Loading() {
  const { t } = useTranslation();
  return <div className="flex-1 grid place-items-center text-slate-300">{t('ui.lab.loading')}</div>;
}
