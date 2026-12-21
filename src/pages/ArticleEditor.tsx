import { InlineIcon } from '../components/ui/InlineIcon'
// =============================================================================
// Article editor — manually create or edit a Daily Read article.
// Saves to localStorage via useUserArticles. Categories/topics free-form
// (English + Uzbek both supported).
// =============================================================================
import { useEffect, useMemo, useState } from 'react';
import { useNavigate, useParams } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { Cosmos } from '@/components/layout/Cosmos';
import { AppShell } from '@/components/layout/AppShell';
import { Topbar } from '@/components/layout/Topbar';
import { useUserArticles } from '@/store/userArticles';
import { TOPIC_SUGGESTIONS, type Article, type GlossaryEntry, type QuickQuestion } from '@/data/articles/daily-articles';
import { ALL_CEFR, type CEFR } from '@/data/vocabulary/cambridge-bank';

const SUGGESTED_UZ_TOPICS = ["ta'lim", 'texnologiya', 'fan', 'tibbiyot', 'biznes', 'tabiat', 'sport', 'madaniyat', 'tarix', 'falsafa'];

export function ArticleEditor() {
  const { t } = useTranslation();
  const { id } = useParams<{ id?: string }>();
  const navigate = useNavigate();
  const list   = useUserArticles(s => s.list);
  const add    = useUserArticles(s => s.add);
  const update = useUserArticles(s => s.update);
  const remove = useUserArticles(s => s.remove);

  const editing = id ? list.find(a => a.id === id) : undefined;

  const [title,    setTitle]    = useState(editing?.title ?? '');
  const [subtitle, setSubtitle] = useState(editing?.subtitle ?? '');
  const [cefr,     setCefr]     = useState<CEFR>(editing?.cefr ?? 'B2');
  const [readingMin, setReadingMin] = useState(editing?.readingMin ?? 4);
  const [topics,   setTopics]   = useState<string[]>(editing?.topics ?? []);
  const [topicInput, setTopicInput] = useState('');
  const [cover,    setCover]    = useState(editing?.cover ?? '');
  const [body,     setBody]     = useState(editing?.body ?? '');
  const [source,   setSource]   = useState(editing?.source ?? '');
  const [glossary, setGlossary] = useState<GlossaryEntry[]>(editing?.glossary ?? []);
  const [questions, setQuestions] = useState<QuickQuestion[]>(editing?.questions ?? []);
  const [error, setError] = useState<string | null>(null);

  // Auto-estimate reading time from body length (≈200 wpm) — only on first load
  useEffect(() => {
    if (editing) return;
    const words = body.trim().split(/\s+/).filter(Boolean).length;
    if (words > 0) setReadingMin(Math.max(1, Math.round(words / 200)));
  }, [body]); // eslint-disable-line

  function addTopic(t: string) {
    const cleaned = t.trim().toLowerCase();
    if (!cleaned || topics.includes(cleaned)) return;
    setTopics([...topics, cleaned]);
    setTopicInput('');
  }
  function removeTopic(t: string) { setTopics(topics.filter(x => x !== t)); }

  function addGlossary() { setGlossary([...glossary, { word: '', defEn: '', defUz: '' }]); }
  function setGlossaryAt(i: number, patch: Partial<GlossaryEntry>) {
    setGlossary(glossary.map((g, idx) => idx === i ? { ...g, ...patch } : g));
  }
  function removeGlossary(i: number) { setGlossary(glossary.filter((_, idx) => idx !== i)); }

  function addQuestion() {
    setQuestions([...questions, { prompt: '', options: ['', '', '', ''], correct: 0 }]);
  }
  function setQuestionAt(i: number, patch: Partial<QuickQuestion>) {
    setQuestions(questions.map((q, idx) => idx === i ? { ...q, ...patch } : q));
  }
  function setOption(i: number, optIdx: number, value: string) {
    setQuestions(questions.map((q, idx) => {
      if (idx !== i) return q;
      const opts = [...q.options];
      opts[optIdx] = value;
      return { ...q, options: opts };
    }));
  }
  function removeQuestion(i: number) { setQuestions(questions.filter((_, idx) => idx !== i)); }

  function save() {
    setError(null);
    if (!title.trim())     return setError(t('editor.errors.titleRequired'));
    if (body.trim().length < 100) return setError(t('editor.errors.bodyShort'));
    if (topics.length === 0) return setError(t('editor.errors.topicRequired'));

    const cleanGlossary = glossary.filter(g => g.word.trim());
    const cleanQuestions = questions.filter(q => q.prompt.trim() && q.options.every(o => o.trim()));

    const payload: Omit<Article, 'id' | 'publishedAt'> = {
      title: title.trim(),
      subtitle: subtitle.trim() || undefined,
      cefr,
      readingMin,
      topics,
      cover: cover.trim() || undefined,
      body: body.trim(),
      glossary: cleanGlossary,
      questions: cleanQuestions,
      source: source.trim() || undefined,
    };

    if (editing) {
      update(editing.id, payload);
      navigate(`/library/${editing.id}`);
    } else {
      const created = add(payload);
      navigate(`/library/${created.id}`);
    }
  }

  function deleteArticle() {
    if (!editing) return;
    if (!confirm(t('ui.art.confirmDelete', { title: editing.title }))) return;
    remove(editing.id);
    navigate('/library');
  }

  const wordCount = useMemo(() => body.trim().split(/\s+/).filter(Boolean).length, [body]);

  return (
    <>
      <Cosmos />
      <AppShell>
        <Topbar variant="banner" bannerTitle={editing ? t('editor.edit') : t('editor.new')}
                bannerSubtitle={t('editor.sub')} />

        <section className="grid lg:grid-cols-[1fr_360px] grid-cols-1 gap-3 lg:gap-5 flex-1 min-h-0 lg:overflow-hidden overflow-y-auto">
          <article className="paper-panel overflow-auto">
            <div className="flex items-center justify-between mb-4">
              <button onClick={() => navigate('/library')} className="text-xs text-slate-500 hover:text-slate-800">
                ← {t('article.backToLibrary')}
              </button>
              {editing && (
                <button onClick={deleteArticle} className="text-xs text-rose-600 hover:underline">{t('editor.deleteArticle')}</button>
              )}
            </div>

            <Field label={t('editor.title')} required>
              <input value={title} onChange={e => setTitle(e.target.value)}
                     placeholder={t('editor.titlePlaceholder')}
                     className="paper-input text-lg font-bold" />
            </Field>

            <Field label={t('editor.subtitle')}>
              <input value={subtitle} onChange={e => setSubtitle(e.target.value)}
                     placeholder={t('editor.subtitlePlaceholder')}
                     className="paper-input" />
            </Field>

            <div className="grid grid-cols-3 gap-3 mt-3">
              <Field label={t('editor.cefr')}>
                <select value={cefr} onChange={e => setCefr(e.target.value as CEFR)} className="paper-input">
                  {ALL_CEFR.map(l => <option key={l}>{l}</option>)}
                </select>
              </Field>
              <Field label={t('editor.readingTime')}>
                <input type="number" min={1} max={60} value={readingMin}
                       onChange={e => setReadingMin(Number(e.target.value) || 1)}
                       className="paper-input" />
              </Field>
              <Field label={t('editor.cover')}>
                <input value={cover} onChange={e => setCover(e.target.value)}
                       placeholder="https://…"
                       className="paper-input" />
              </Field>
            </div>

            {/* Topics / categories */}
            <Field label={t('editor.topics')} required>
              <div className="flex flex-wrap gap-1.5 mb-2">
                {topics.map(t => (
                  <span key={t} className="inline-flex items-center gap-1.5 px-2 py-0.5 rounded-full bg-blue-100 text-blue-900 border border-blue-300 text-[12px]">
                    {t}
                    <button onClick={() => removeTopic(t)} className="hover:text-rose-600 leading-none">×</button>
                  </span>
                ))}
              </div>
              <div className="flex gap-1.5">
                <input value={topicInput}
                       onChange={e => setTopicInput(e.target.value)}
                       onKeyDown={e => { if (e.key === 'Enter' || e.key === ',') { e.preventDefault(); addTopic(topicInput); } }}
                       placeholder={t('editor.topicsPlaceholder')}
                       className="paper-input flex-1" />
                <button onClick={() => addTopic(topicInput)}
                        className="px-4 py-2 rounded-md text-sm font-bold bg-blue-600 text-white hover:bg-blue-700">+</button>
              </div>
              <div className="mt-2">
                <p className="text-[10px] uppercase tracking-wide text-slate-500 mb-1">{t('editor.suggestions')}</p>
                <div className="flex flex-wrap gap-1.5">
                  {[...SUGGESTED_UZ_TOPICS, ...TOPIC_SUGGESTIONS].map(t => (
                    <button key={t} onClick={() => addTopic(t)}
                            disabled={topics.includes(t)}
                            className="px-2 py-0.5 rounded-full text-[10px] bg-white border border-slate-300 text-slate-700 hover:bg-slate-100 disabled:opacity-40">
                      + {t}
                    </button>
                  ))}
                </div>
              </div>
            </Field>

            <Field label={`${t('editor.body')} · ${t('ui.lab.wc', { n: wordCount })}`} required>
              <textarea value={body} onChange={e => setBody(e.target.value)}
                        rows={12}
                        placeholder={t('editor.bodyPlaceholder')}
                        className="paper-input font-serif leading-7 resize-y min-h-[260px]" />
            </Field>

            <Field label={t('editor.source')}>
              <input value={source} onChange={e => setSource(e.target.value)}
                     placeholder={t('editor.sourcePlaceholder')}
                     className="paper-input" />
            </Field>

            {error && <p className="mt-3 text-sm text-rose-700 font-bold"><InlineIcon>⚠</InlineIcon> {error}</p>}

            <div className="flex justify-end gap-2 mt-6">
              <button onClick={() => navigate('/library')}
                      className="px-5 py-2.5 rounded-full text-sm text-slate-600 hover:bg-slate-100">{t('common.cancel')}</button>
              <button onClick={save}
                      className="px-7 py-2.5 rounded-full text-sm font-bold bg-blue-600 text-white hover:bg-blue-700">
                {editing ? t('editor.saveChanges') : t('editor.publish')}
              </button>
            </div>
          </article>

          {/* Glossary + questions sidebar */}
          <aside className="glass-panel p-5 flex flex-col gap-5 overflow-auto">
            {/* Glossary editor */}
            <div>
              <div className="flex items-center justify-between mb-2">
                <p className="text-[11px] tracking-[0.2em] text-slate-400">{t('editor.glossarySection')}</p>
                <button onClick={addGlossary}
                        className="text-[11px] px-2 py-1 rounded-full bg-cosmic-mint/15 text-cosmic-mint border border-cosmic-mint/40 hover:bg-cosmic-mint/25">
                  {t('editor.addWord')}
                </button>
              </div>
              {glossary.length === 0 && <p className="text-[11px] text-slate-500 italic">{t('editor.glossaryEmpty')}</p>}
              <div className="flex flex-col gap-2">
                {glossary.map((g, i) => (
                  <div key={i} className="rounded-lg p-2.5 bg-white/[0.03] border border-white/8 flex flex-col gap-1.5">
                    <div className="flex gap-1.5">
                      <input value={g.word} onChange={e => setGlossaryAt(i, { word: e.target.value })}
                             placeholder={t('ui.art.wordPh')} className="input-glass flex-1 text-xs" />
                      <button onClick={() => removeGlossary(i)} className="px-2 text-rose-300 hover:text-rose-500" title={t('ui.art.remove')}>×</button>
                    </div>
                    <input value={g.defEn} onChange={e => setGlossaryAt(i, { defEn: e.target.value })}
                           placeholder={t('ui.art.defEn')} className="input-glass text-xs" />
                    <input value={g.defUz} onChange={e => setGlossaryAt(i, { defUz: e.target.value })}
                           placeholder={t('ui.art.defUz')} className="input-glass text-xs" />
                  </div>
                ))}
              </div>
            </div>

            {/* Quiz editor */}
            <div>
              <div className="flex items-center justify-between mb-2">
                <p className="text-[11px] tracking-[0.2em] text-slate-400">{t('editor.quickQuestions')}</p>
                <button onClick={addQuestion}
                        className="text-[11px] px-2 py-1 rounded-full bg-cosmic-sky/15 text-cosmic-sky border border-cosmic-sky/40 hover:bg-cosmic-sky/25">
                  {t('editor.addQuestion')}
                </button>
              </div>
              {questions.length === 0 && <p className="text-[11px] text-slate-500 italic">{t('editor.questionsEmpty')}</p>}
              <div className="flex flex-col gap-2">
                {questions.map((q, i) => (
                  <div key={i} className="rounded-lg p-2.5 bg-white/[0.03] border border-white/8 flex flex-col gap-1.5">
                    <div className="flex gap-1.5">
                      <input value={q.prompt} onChange={e => setQuestionAt(i, { prompt: e.target.value })}
                             placeholder={t('ui.art.qPrompt', { n: i + 1 })} className="input-glass flex-1 text-xs" />
                      <button onClick={() => removeQuestion(i)} className="px-2 text-rose-300 hover:text-rose-500" title={t('ui.art.remove')}>×</button>
                    </div>
                    {q.options.map((opt, optIdx) => (
                      <div key={optIdx} className="flex items-center gap-1.5">
                        <button onClick={() => setQuestionAt(i, { correct: optIdx })}
                                title={t('ui.art.markBtn')}
                                className={`w-6 h-6 rounded-full text-[10px] font-bold transition
                                            ${q.correct === optIdx
                                              ? 'bg-emerald-500 text-white'
                                              : 'bg-white/[0.05] text-slate-400 hover:bg-white/[0.10]'}`}>
                          {String.fromCharCode(65 + optIdx)}
                        </button>
                        <input value={opt} onChange={e => setOption(i, optIdx, e.target.value)}
                               placeholder={t('ui.art.option', { l: String.fromCharCode(65 + optIdx) })}
                               className="input-glass flex-1 text-xs" />
                      </div>
                    ))}
                    <p className="text-[10px] text-slate-500">{t('editor.markCorrect')}</p>
                  </div>
                ))}
              </div>
            </div>
          </aside>
        </section>
      </AppShell>
    </>
  );
}

function Field({ label, children, required }: { label: string; children: React.ReactNode; required?: boolean }) {
  return (
    <label className="block mt-3">
      <span className="text-[10px] uppercase tracking-wide text-slate-600 font-semibold">
        {label} {required && <span className="text-rose-600">*</span>}
      </span>
      <div className="mt-1">{children}</div>
    </label>
  );
}
