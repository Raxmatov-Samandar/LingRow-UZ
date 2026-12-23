import { learnerNote, useLearner } from '@/lib/path/useLearner';
import { useAuth } from '@/store/auth';
import { Link } from 'react-router-dom';
import { getLang } from '@/i18n';
import { exerciseKey, remember } from '@/lib/adaptive';
import { useHistory } from '@/lib/path/useLearner';
import { learn } from '@/lib/skills';
import { bandForecast } from '@/lib/textSkill';
import { loadTilmo, type Action } from '@/lib/tilmo';
import { BookOpen, Headphones, Mic, PenLine, Sparkles, type LucideIcon } from 'lucide-react';
import { useEffect, useMemo, useRef, useState } from 'react';
import { useTranslation } from 'react-i18next';
import { Cosmos }   from '@/components/layout/Cosmos';
import { AppShell } from '@/components/layout/AppShell';
import { Topbar }   from '@/components/layout/Topbar';
import { tutor }    from '@/lib/api';
import { LIMITS } from '@/lib/plan';
import { canShowPayments } from '@/lib/platform';
import { useTutor, type TutorSection } from '@/store/tutor';
import { useActivity, computeWeeklyStats, summaryForAi as buildSummary } from '@/store/activity';

const SECTIONS: { id: TutorSection; Icon: LucideIcon }[] = [
  { id: 'general',   Icon: Sparkles },
  { id: 'listening', Icon: Headphones },
  { id: 'reading',   Icon: BookOpen },
  { id: 'writing',   Icon: PenLine },
  { id: 'speaking',  Icon: Mic },
];

/** Quick prompts per section: ui.ask.<section>0 … 2 */
const PROMPT_IDX = [0, 1, 2];

export function AiTutor() {
  const { t } = useTranslation();
  const { messages, section, isThinking, setSection, addMessage, setThinking, reset } = useTutor();
  const [input, setInput] = useState('');
  const scrollRef = useRef<HTMLDivElement>(null);
  const events      = useActivity(s => s.events);
  const logActivity = useActivity(s => s.log);
  const stats       = useMemo(() => computeWeeklyStats(events), [events]);

  // Greet on first visit
  useEffect(() => {
    // Read the live store: in dev StrictMode this effect runs twice, and the
    // closed-over `messages` would still be empty the second time.
    if (useTutor.getState().messages.length === 0) {
      // Personalised opener if we already have activity data
      const hasActivity =
        stats.lessonsDone + stats.vocabReviewed + stats.quizzesTaken +
        stats.writingsGraded + stats.speakingsPractised > 0;

      const greeting = hasActivity
        ? t('ui.tutor.greetActiveIntro') + '\n\n' +
          t('ui.tutor.weekSummary', { lessons: stats.lessonsDone, vocab: stats.vocabReviewed, quizzes: stats.quizzesTaken }) +
          (stats.avgQuizScore != null ? t('ui.tutor.weekAvg', { avg: stats.avgQuizScore }) : '') +
          (stats.bestBand != null ? t('ui.tutor.weekBest', { band: stats.bestBand.toFixed(1) }) : '') + '.\n\n' +
          t('ui.tutor.greetActiveOutro')
        : t('ui.tutor.greetNew');

      addMessage({ role: 'assistant', content: greeting });
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  // One-shot prompt from FloatingTutor popover
  useEffect(() => {
    const shot = sessionStorage.getItem('lr-tutor-shot');
    if (shot) {
      sessionStorage.removeItem('lr-tutor-shot');
      // Tiny delay so the greeting renders first
      setTimeout(() => send(shot), 200);
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  useEffect(() => {
    scrollRef.current?.scrollTo({ top: scrollRef.current.scrollHeight, behavior: 'smooth' });
  }, [messages, isThinking]);

  // Zaif mavzular va unutilayotgan so'zlar — misol va mashqni shularga moslash uchun.
  const learner = useLearner();
  const level = useAuth(s => s.onboarding.level);
  const memory = useHistory();
  // Birinchi javob kutdirmasin: Tilmo'ning bazasi sahifa ochilganda yuklanadi.
  useEffect(() => { void loadTilmo().catch(() => {}); }, []);

  async function send(text: string) {
    const trimmed = text.trim();
    if (!trimmed || isThinking) return;
    addMessage({ role: 'user', content: trimmed });
    logActivity('tutor_message', { len: trimmed.length });
    setInput('');
    setThinking(true);
    try {
      // Inject the latest activity summary as a hidden system-style message so
      // Tilmo can give personalised, data-aware advice.
      const summary = buildSummary(useActivity.getState().events);
      const contextMsg = { role: 'user' as const,
        content: `[CONTEXT — not visible to the learner]\n${summary}\n${learnerNote(level, learner)}\n\nUse this when relevant; otherwise ignore.` };

      const history = [contextMsg, ...useTutor.getState().messages]
        .map(m => ({ role: m.role, content: m.content }));

      const turns = useTutor.getState().messages.slice(0, -1).slice(-24).map(m => ({ role: m.role, content: m.content, meta: m.meta }));
      const band = (part: 'reading' | 'listening') => { const f = bandForecast(memory, part, 'AC', level); return f.reliable ? (f.low === f.high ? f.low.toFixed(1) : `${f.low.toFixed(1)}–${f.high.toFixed(1)}`) : undefined; };
      const { text: reply, offline, ...meta } = await tutor.ask(history, {
        text: trimmed, history: turns, ui: getLang(),
        learner: { level, weak: learner.weak, words: learner.words, slips: learner.slips, learned: Object.keys(memory).filter(k => !k.startsWith('#')).length, band: { reading: band('reading'), listening: band('listening') } },
      }, section === 'general' ? undefined : section);
      // Suhbatdagi mashq ham o'quvchining umumiy bilim modeliga yoziladi.
      if (meta.graded) {
        const { lesson, q, options, ok } = meta.graded;
        learn([{ lesson, ok, guess: 1 / options, item: exerciseKey(lesson, q) }]);
        remember({ [exerciseKey(lesson, q)]: ok });
      }
      addMessage({ role: 'assistant', content: reply, ...(offline ? { meta, offline } : {}) });
    } catch (e) {
      addMessage({ role: 'assistant', content: t('ui.tutor.lostThought', { msg: (e as Error).message }) });
    } finally {
      setThinking(false);
    }
  }

  const last = messages[messages.length - 1], limit = tutor.limited();
  return (
    <>
      <Cosmos />
      <AppShell>
        <Topbar bannerImage="/mascot-reading.png" variant="banner" bannerTitle="Tilmo" bannerSubtitle={t('tutor.subtitle')} />

        <section className="flex-1 flex flex-col lg:grid lg:grid-cols-[280px_1fr] gap-3 lg:gap-5 min-h-0 overflow-hidden">
          {/* Left rail — sections + quick prompts */}
          <aside className="glass-panel p-3 lg:p-4 flex flex-col gap-2 lg:gap-3 shrink-0 lg:overflow-auto">
            <p className="hidden lg:block text-[11px] tracking-[0.2em] text-slate-400 px-1">{t('tutor.section')}</p>
            <div className="flex lg:flex-col gap-1.5 overflow-x-auto lg:overflow-visible -mx-1 px-1 lg:mx-0 lg:px-0">
              {SECTIONS.map(s => (
                <button key={s.id} onClick={() => setSection(s.id)}
                        className={`shrink-0 whitespace-nowrap flex items-center gap-2 lg:gap-3 px-3 py-2 rounded-xl text-sm transition
                                    ${section === s.id
                                      ? 'bg-cosmic-mint/15 border border-cosmic-mint/40 text-cosmic-mint'
                                      : 'border border-white/5 text-slate-300 hover:bg-white/[0.04]'}`}>
                  <s.Icon size={17} strokeWidth={1.8} className="shrink-0" aria-hidden="true" /> {t(`tutor.sections.${s.id}`)}
                </button>
              ))}
            </div>

            <p className="hidden lg:block text-[11px] tracking-[0.2em] text-slate-400 px-1 mt-2">{t('tutor.quickPrompts')}</p>
            <div className="flex lg:flex-col gap-1.5 overflow-x-auto lg:overflow-visible -mx-1 px-1 lg:mx-0 lg:px-0">
              {PROMPT_IDX.map(i => t(`ui.ask.${section}${i}`)).map(q => (
                <button key={q} onClick={() => send(q)}
                        className="shrink-0 max-w-[75vw] lg:max-w-none truncate lg:whitespace-normal text-left text-xs text-slate-300 px-3 py-2 rounded-xl bg-white/[0.03] border border-white/8 hover:bg-white/[0.06] hover:text-white transition">
                  {q}
                </button>
              ))}
            </div>

            <button onClick={reset}
                    className="self-end lg:self-auto lg:mt-auto text-xs text-slate-400 hover:text-rose-300 transition">
              {t('tutor.clearChat')}
            </button>
          </aside>

          {/* Chat column */}
          <div className="glass-panel flex-1 lg:flex-none flex flex-col min-h-0 overflow-hidden">
            <div ref={scrollRef} className="flex-1 overflow-auto p-4 lg:p-6 flex flex-col gap-4">
              {messages.map(m => <Bubble key={m.id} role={m.role} content={m.content} />)}
              {!isThinking && last?.role === 'assistant' && !!last.meta?.actions?.length && <Actions key={last.id} actions={last.meta.actions} onSend={send} />}
              {isThinking && <Thinking />}
            </div>

            <form
              onSubmit={(e) => { e.preventDefault(); send(input); }}
              className="border-t border-white/8 p-4 bg-black/15"
            >
              <div className="flex items-end gap-2">
                <textarea
                  value={input}
                  onChange={(e) => setInput(e.target.value)}
                  onKeyDown={(e) => {
                    if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); send(input); }
                  }}
                  rows={2}
                  placeholder={`${t('tutor.inputPlaceholder')} ${section === 'general' ? 'IELTS' : t(`tutor.sections.${section}`)}…  ${t('tutor.inputHint')}`}
                  className="flex-1 resize-none bg-white/[0.04] border border-white/10 rounded-2xl px-4 py-3 text-sm text-white placeholder:text-slate-400 outline-none focus:border-cosmic-mint/50 focus:ring-2 focus:ring-cosmic-mint/20"
                />
                <button type="submit"
                        disabled={!input.trim() || isThinking}
                        className="btn-mint h-12 px-6 shrink-0 disabled:opacity-40 disabled:cursor-not-allowed">
                  {isThinking ? '…' : t('tutor.send')}
                </button>
              </div>
              <p className="mt-2 text-[10px] text-slate-500 text-center">
                {last?.offline ? t('tutor.offline') : t('tutor.disclaimer')}
                {last?.offline && limit && <> {t('plan.chatOver', { n: limit.limit })} {!limit.paid && canShowPayments() && <Link className="font-bold text-cosmic-mint underline" to="/tarif">{t('plan.more', { n: LIMITS.paid.chat })}</Link>}</>}
              </p>
            </form>
          </div>
        </section>
      </AppShell>
    </>
  );
}

// ───────────────────────── helpers ─────────────────────────

/** Javob ostidagi tugmalar: keyingi savol, darsga havola yoki so'zni takrorlashga qo'shish. */
function Actions({ actions, onSend }: { actions: Action[]; onSend: (text: string) => void }) {
  const { t } = useTranslation();
  const [added, setAdded] = useState(false);
  const style = 'rounded-xl border border-white/15 bg-white/[0.06] px-3.5 py-2 text-left text-[13px] font-semibold text-slate-100 transition hover:bg-white/[0.12] active:scale-[0.98] disabled:opacity-60';
  return (
    <div className="-mt-1 ml-[52px] flex flex-wrap gap-2" data-testid="tilmo-actions">
      {actions.map(a => (a.to
        ? <Link key={a.label} to={a.to} className={style}>{a.label}</Link>
        : a.add
          ? <button key={a.label} type="button" className={style} disabled={added} onClick={() => { remember({ [a.add!]: false }); setAdded(true); }}>{added ? t('practice.text.added') : a.label}</button>
          : <button key={a.label} type="button" className={style} onClick={() => onSend(a.send!)}>{a.label}</button>))}
    </div>
  );
}

function Bubble({ role, content }: { role: 'user' | 'assistant'; content: string }) {
  if (role === 'user') {
    return (
      <div className="flex justify-end">
        <div className="max-w-[78%] rounded-2xl rounded-tr-sm px-4 py-3 text-sm leading-relaxed
                        bg-cosmic-sky/15 border border-cosmic-sky/40 text-white">
          {content}
        </div>
      </div>
    );
  }
  return (
    <div className="flex gap-3">
      <ProfAvatar />
      <div className="max-w-[78%] rounded-2xl rounded-tl-sm px-4 py-3 text-sm leading-relaxed
                      bg-white/[0.05] border border-white/10 text-slate-100 whitespace-pre-wrap">
        {renderRich(content)}
      </div>
    </div>
  );
}

function Thinking() {
  const { t } = useTranslation();
  return (
    <div className="flex gap-3">
      <ProfAvatar />
      <div className="rounded-2xl rounded-tl-sm px-4 py-3 bg-white/[0.05] border border-white/10 text-slate-300 text-sm flex items-center gap-1.5">
        <Dot delay="0s" /><Dot delay=".15s" /><Dot delay=".3s" />
        <span className="ml-1 text-xs text-slate-400 italic">{t('tutor.thinking')}</span>
      </div>
    </div>
  );
}

function Dot({ delay }: { delay: string }) {
  return (
    <span className="w-1.5 h-1.5 rounded-full bg-cosmic-mint inline-block animate-pulse"
          style={{ animationDelay: delay, animationDuration: '0.9s' }} />
  );
}

function ProfAvatar() {
  return (
    <div className="w-10 h-10 shrink-0 rounded-2xl grid place-items-center text-base
                    bg-gradient-to-br from-cosmic-mint to-cosmic-sky border border-white/20"
         style={{ boxShadow: '0 6px 16px rgba(126,247,211,0.35), inset 0 1px 0 rgba(255,255,255,0.4)' }}>
      <img src="/mascot-reading.png" alt="Tilmo" className="w-9 h-9 object-contain" />
    </div>
  );
}

/** Lightweight markdown-ish renderer for **bold**, *italic*, lists. */
function renderRich(text: string) {
  // Split by lines, render bullet lists & paragraphs
  return text.split('\n').map((line, i) => {
    const trimmed = line.trim();
    if (trimmed.startsWith('• ') || trimmed.startsWith('- ')) {
      return <div key={i} className="ml-4">• {inline(trimmed.slice(2))}</div>;
    }
    if (trimmed.startsWith('> ')) {
      return <blockquote key={i} className="border-l-2 border-cosmic-mint pl-3 italic text-slate-200 my-1">{inline(trimmed.slice(2))}</blockquote>;
    }
    if (!trimmed) return <div key={i} className="h-2" />;
    return <p key={i}>{inline(line)}</p>;
  });
}
function inline(text: string) {
  // Replace **bold** and *italic* — naive but safe.
  const parts: (string | { tag: 'b' | 'i'; t: string })[] = [];
  let rest = text;
  const re = /(\*\*([^*]+)\*\*|\*([^*]+)\*)/g;
  let lastIdx = 0; let m: RegExpExecArray | null;
  while ((m = re.exec(rest))) {
    if (m.index > lastIdx) parts.push(rest.slice(lastIdx, m.index));
    if (m[2]) parts.push({ tag: 'b', t: m[2] });
    else if (m[3]) parts.push({ tag: 'i', t: m[3] });
    lastIdx = m.index + m[0].length;
  }
  if (lastIdx < rest.length) parts.push(rest.slice(lastIdx));
  return parts.map((p, i) => {
    if (typeof p === 'string') return <span key={i}>{p}</span>;
    if (p.tag === 'b') return <strong key={i} className="text-white">{p.t}</strong>;
    return <em key={i}>{p.t}</em>;
  });
}
