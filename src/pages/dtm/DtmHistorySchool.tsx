// DTM Tarix — maktab darsliklari bo'yicha darslar.
//   /dtm/history/school?book=5       — kitob tanlash va mavzular ro'yxati
//   /dtm/history/school/:book/:n     — mavzu: chapda matn, o'ngda savollar (IELTS Reading uslubida)
// Kitoblar chapdan ochiladigan drawer'da; matndan so'z/gapni belgilab rangli izoh qo'shish mumkin.
import { useEffect, useMemo, useRef, useState, type ReactNode } from 'react'
import { Link, useNavigate, useParams, useSearchParams } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { BookOpen, ChevronDown, MessageSquare, Trash2, X } from 'lucide-react'
import { Cosmos } from '@/components/layout/Cosmos'
import { AppShell } from '@/components/layout/AppShell'
import { Topbar } from '@/components/layout/Topbar'
import { learnDtm } from '@/lib/dtmModel'
import { useActivity } from '@/store/activity'
import { NOTE_COLORS, useHistorySchool, type NoteColor, type TextNote } from '@/store/historySchool'
import { addXp, TOPIC_XP } from '@/store/progress'
import {
  PASS_SHARE, READY_BOOKS, SCHOOL_BOOKS, TF_OPTIONS, bookById, bookTopics, findTopic, isCorrect,
  type SchoolBook, type SchoolQuestion, type SchoolTopic,
  topicNo, passedOf,
} from '@/data/dtm/school'

const BANNER = '/icons/dtm/history-scroll.webp'
const EMPTY_NOTES: TextNote[] = []

const COLOR_STYLE: Record<NoteColor, { bg: string; line: string }> = {
  yellow: { bg: '#fde68a', line: '#d97706' },
  green: { bg: '#bbf7d0', line: '#16a34a' },
  blue: { bg: '#bfdbfe', line: '#2563eb' },
  pink: { bg: '#fbcfe8', line: '#db2777' },
  orange: { bg: '#fed7aa', line: '#ea580c' },
}

// ───────────────────────── Kitoblar drawer'i ─────────────────────────

function BooksDrawer({ open, onClose, bookId, topicN, onSelectBook }: {
  open: boolean
  onClose: () => void
  bookId?: string
  topicN?: number
  /** Kitoblar sahifasida: bosilgan kitob orqadagi sahifada ham ochiladi. */
  onSelectBook?: (id: string) => void
}) {
  const { t } = useTranslation()
  const results = useHistorySchool(s => s.results)
  const [expanded, setExpanded] = useState<string | undefined>(bookId ?? READY_BOOKS[0]?.id)

  const listRef = useRef<HTMLDivElement>(null)

  useEffect(() => { if (open) setExpanded(bookId ?? READY_BOOKS[0]?.id) }, [open, bookId])
  // Ochilganda ro'yxat tanlangan kitobga suriladi (kitoblar ko'p).
  useEffect(() => {
    if (open) listRef.current?.querySelector('[data-current="true"]')?.scrollIntoView({ block: 'start' })
  }, [open])
  useEffect(() => {
    if (!open) return
    const onKey = (e: KeyboardEvent) => { if (e.key === 'Escape') onClose() }
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  }, [open, onClose])

  const grades = [...new Set(SCHOOL_BOOKS.map(b => b.grade))]

  return (
    <div className={`fixed inset-0 z-[60] ${open ? '' : 'pointer-events-none'}`} aria-hidden={!open}>
      <div onClick={onClose}
           className={`absolute inset-0 bg-black/55 backdrop-blur-sm transition-opacity duration-200 ${open ? 'opacity-100' : 'opacity-0'}`} />
      <aside role="dialog" aria-label={t('dtm.history.school.books')}
             className={`absolute top-0 left-0 bottom-0 w-[380px] max-w-[92vw] bg-[#0d1230]/95 border-r border-white/10
                         shadow-2xl flex flex-col transition-transform duration-300 ease-[cubic-bezier(0.23,1,0.32,1)]
                         ${open ? 'translate-x-0' : '-translate-x-full'}`}>
        <div className="flex items-center gap-3 px-5 py-4 border-b border-white/10">
          <BookOpen className="w-5 h-5 text-cosmic-mint" />
          <div className="flex-1">
            <p className="text-base font-bold text-white">{t('dtm.history.school.books')}</p>
            <p className="text-[11px] text-slate-400">{t('dtm.history.school.booksHint')}</p>
          </div>
          <button type="button" onClick={onClose} aria-label={t('dtm.history.school.close')}
                  className="w-9 h-9 grid place-items-center rounded-lg text-slate-300 hover:bg-white/10 active:scale-95">
            <X className="w-5 h-5" />
          </button>
        </div>

        <div ref={listRef} className="flex-1 overflow-y-auto px-3 py-3 flex flex-col gap-4">
          {grades.map(g => (
            <div key={g}>
              <p className="px-2 mb-1.5 text-[10px] font-bold tracking-[0.2em] text-slate-500">
                {t('dtm.textbooks.grade', { n: g }).toUpperCase()}
              </p>
              <div className="flex flex-col gap-1.5">
                {SCHOOL_BOOKS.filter(b => b.grade === g).map(b => (
                  <DrawerBook key={b.id} book={b} open={expanded === b.id} results={results}
                              selected={b.id === bookId} current={b.id === bookId ? topicN : undefined}
                              onToggle={() => {
                                setExpanded(x => (x === b.id ? undefined : b.id))
                                if (b.id !== bookId) onSelectBook?.(b.id)
                              }}
                              onPick={onClose} />
                ))}
              </div>
            </div>
          ))}
        </div>
      </aside>
    </div>
  )
}

function DrawerBook({ book, open, selected, current, results, onToggle, onPick }: {
  book: SchoolBook
  open: boolean
  selected: boolean
  current?: number
  results: Record<string, { correct: number; total: number }>
  onToggle: () => void
  onPick: () => void
}) {
  const { t } = useTranslation()
  const d = book.data
  if (!d) {
    return (
      <div className="flex items-center justify-between gap-2 rounded-xl px-3 py-2.5 border border-white/5 text-slate-500">
        <span lang="uz" className="text-sm">{book.subject}</span>
        <span className="text-[10px] uppercase tracking-wider">{t('dtm.history.school.soon')}</span>
      </div>
    )
  }
  const all = bookTopics(d)
  const done = all.filter(tp => passedOf(results[tp.id])).length
  return (
    <div data-current={selected} className={`rounded-xl border scroll-mt-9 ${open ? 'border-cosmic-mint/40 bg-white/[0.04]' : 'border-white/10'}`}>
      <button type="button" onClick={onToggle} aria-expanded={open}
              className="w-full flex items-center gap-2 px-3 py-2.5 text-left hover:bg-white/[0.04] rounded-xl">
        <span lang="uz" className={`flex-1 text-sm font-semibold ${selected ? 'text-cosmic-mint' : 'text-white'}`}>{book.subject}</span>
        <span className="text-[11px] text-slate-400">{t('dtm.history.school.drawerCount', { done, n: all.length, planned: book.planned })}</span>
        <ChevronDown className={`w-4 h-4 text-slate-400 transition-transform ${open ? 'rotate-180' : ''}`} />
      </button>
      {open && (
        <div className="px-2 pb-2 flex flex-col gap-2">
          {d.chapters.map(ch => (
            <div key={ch.title}>
              <p lang="uz" className="px-2 pt-1 pb-1 text-[11px] font-semibold text-slate-400 leading-snug">{ch.title}</p>
              {ch.topics.map(tp => {
                const r = results[tp.id]
                const active = tp.n === current
                return (
                  <Link key={tp.id} to={`/dtm/history/school/${book.id}/${tp.n}`} onClick={onPick}
                        className={`flex items-start gap-2 rounded-lg px-2 py-1.5 text-[13px] leading-snug
                                    ${active ? 'bg-cosmic-mint/15 text-cosmic-mint' : 'text-slate-200 hover:bg-white/[0.06]'}`}>
                    <span className="min-w-6 shrink-0 text-right text-slate-500">{topicNo(tp)}.</span>
                    <span lang="uz" className="flex-1">{tp.title}</span>
                    {r && <span className={`mt-1 w-2 h-2 rounded-full shrink-0 ${passedOf(r) ? 'bg-emerald-400' : 'bg-amber-400'}`} />}
                  </Link>
                )
              })}
            </div>
          ))}
        </div>
      )}
    </div>
  )
}

function DrawerButton({ onClick }: { onClick: () => void }) {
  const { t } = useTranslation()
  return (
    <button type="button" onClick={onClick}
            className="inline-flex items-center gap-2 rounded-xl px-3.5 py-2 text-sm font-semibold text-white
                       border border-white/15 bg-white/[0.06] hover:bg-white/[0.1] active:scale-[0.97] transition">
      <BookOpen className="w-4 h-4 text-cosmic-mint" />
      {t('dtm.history.school.books')}
    </button>
  )
}

// ───────────────────────── Kitob va mavzular ro'yxati ─────────────────────────

export function DtmHistorySchool() {
  const { t } = useTranslation()
  const [params, setParams] = useSearchParams()
  const [drawer, setDrawer] = useState(false)
  const results = useHistorySchool(s => s.results)
  const book = bookById(params.get('book') ?? undefined)?.data ? bookById(params.get('book') ?? undefined)! : READY_BOOKS[0]
  const data = book.data!
  const all = bookTopics(data)
  const done = all.filter(tp => passedOf(results[tp.id])).length

  return (
    <>
      <Cosmos />
      <AppShell>
        <Topbar variant="banner" bannerImage={BANNER}
                bannerTitle={t('dtm.history.school.title')} bannerSubtitle={t('dtm.history.school.sub')} />
        <section className="flex-1 min-h-0 overflow-auto flex flex-col gap-5 [&>*]:shrink-0 pb-6">
          <div className="flex items-center gap-3 flex-wrap">
            <Link to="/dtm/history" className="text-xs text-slate-400 hover:text-white mr-auto">← {t('dtm.history.title')}</Link>
            <DrawerButton onClick={() => setDrawer(true)} />
          </div>

          <div className="glass-panel p-5">
            <div className="flex items-start justify-between gap-3 flex-wrap">
              <div>
                <h2 className="text-xl font-extrabold text-white">{t('dtm.textbooks.grade', { n: book.grade })} · <span lang="uz">{data.subject}</span></h2>
                <p lang="uz" className="text-xs text-slate-400 mt-1">{data.source}</p>
              </div>
              <span className="text-xs px-3 py-1 rounded-full bg-cosmic-mint/15 text-cosmic-mint border border-cosmic-mint/30 font-bold">
                {t('dtm.history.school.progress', { done, total: all.length })}
              </span>
            </div>
          </div>

          {data.chapters.map(ch => (
            <div key={ch.title}>
              <h3 lang="uz" className="text-sm font-bold text-white mb-2">{ch.title}</h3>
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3">
                {ch.topics.map(tp => {
                  const r = results[tp.id]
                  return (
                    <Link key={tp.id} to={`/dtm/history/school/${book.id}/${tp.n}`}
                          className="glass-panel p-4 hover:bg-white/[0.05] transition block">
                      <p className="text-[10px] tracking-[0.2em] text-slate-400">{t('dtm.history.school.topicN', { n: topicNo(tp) })}</p>
                      <p lang="uz" className="text-sm font-bold text-white mt-1 leading-snug">{tp.title}</p>
                      <p className={`mt-2 text-[11px] font-semibold ${passedOf(r) ? 'text-cosmic-mint' : r ? 'text-amber-300' : 'text-slate-500'}`}>
                        {r ? t('dtm.history.school.done', { c: r.correct, n: r.total })
                           : t('dtm.history.school.questionsN', { n: tp.questions.length })}
                      </p>
                    </Link>
                  )
                })}
              </div>
            </div>
          ))}
        </section>
        <BooksDrawer open={drawer} onClose={() => setDrawer(false)} bookId={book.id}
                     onSelectBook={id => setParams({ book: id })} />
      </AppShell>
    </>
  )
}

// ───────────────────────── Mavzu (o'qish + savollar) ─────────────────────────

export function DtmHistorySchoolTopic() {
  const params = useParams()
  const found = findTopic(params.book, Number(params.n))
  const { t } = useTranslation()
  if (!found) {
    return (
      <>
        <Cosmos />
        <AppShell>
          <section className="glass-panel p-6 text-slate-300">
            {t('dtm.history.school.notFound')} <Link to="/dtm/history/school" className="underline">{t('dtm.history.school.title')}</Link>
          </section>
        </AppShell>
      </>
    )
  }
  // key — mavzu almashganda javoblar nolga tushadi.
  return <TopicView key={found.topic.id} {...found} />
}

function TopicView({ book, data, chapter, topic, prev, next }: NonNullable<ReturnType<typeof findTopic>>) {
  const { t, i18n } = useTranslation()
  // Matn, savollar va TO'G'RI/NOTO'G'RI tugmalari faqat o'zbekcha — topshiriq ko'rsatmasi ham
  // interfeys tilidan qat'i nazar o'zbekcha chiqadi.
  const tUz = useMemo(() => i18n.getFixedT('uz'), [i18n])
  const navigate = useNavigate()
  const log = useActivity(s => s.log)
  const save = useHistorySchool(s => s.save)
  const best = useHistorySchool(s => s.results[topic.id])
  const [answers, setAnswers] = useState<Record<number, string | number>>({})
  const [submitted, setSubmitted] = useState(false)
  const [drawer, setDrawer] = useState(false)
  const textRef = useRef<HTMLElement>(null)
  const questionsRef = useRef<HTMLElement>(null)
  const resultRef = useRef<HTMLDivElement>(null)

  const total = topic.questions.length
  const correct = useMemo(() => topic.questions.filter((q, i) => isCorrect(q, answers[i])).length, [answers, topic])
  const answered = Object.keys(answers).length
  const passed = correct >= Math.ceil(PASS_SHARE * total)

  // Savollar turiga qarab guruhlanadi (IELTS'dagi kabi har guruh o'z ko'rsatmasi bilan).
  const groups = useMemo(() => {
    const out: { kind: SchoolQuestion['kind']; items: { q: SchoolQuestion; i: number }[] }[] = []
    topic.questions.forEach((q, i) => {
      const last = out[out.length - 1]
      if (last && last.kind === q.kind) last.items.push({ q, i })
      else out.push({ kind: q.kind, items: [{ q, i }] })
    })
    return out
  }, [topic])

  const [won, setWon] = useState(false)
  const submit = () => {
    setSubmitted(true)
    const first = passed && !passedOf(best)
    setWon(first)
    if (first) addXp(TOPIC_XP)
    save(topic.id, correct, total)
    learnDtm(topic.questions.map((q, i) => ({ id: `school-${topic.id}-${i}`, topic: `school-${topic.id}`, ok: isCorrect(q, answers[i]), options: q.kind === 'tf' ? 3 : q.options?.length })))
    log('quiz_submitted', { source: 'dtm_history_school', topic: topic.id, correct, total, passed })
  }
  // Kichik ekranda butun sahifa, kattasida faqat savollar ustuni aylanadi — scrollIntoView ikkalasiga mos.
  useEffect(() => {
    if (submitted) resultRef.current?.scrollIntoView({ block: 'nearest', behavior: 'smooth' })
  }, [submitted])
  const retry = () => {
    setAnswers({})
    setSubmitted(false)
    questionsRef.current?.firstElementChild?.scrollIntoView({ block: 'nearest', behavior: 'smooth' })
  }
  const go = (tp: SchoolTopic | null) => { if (tp) navigate(`/dtm/history/school/${book.id}/${tp.n}`) }

  return (
    <>
      <Cosmos />
      <AppShell>
        <div className="flex items-center gap-3 flex-wrap">
          <DrawerButton onClick={() => setDrawer(true)} />
          <div className="min-w-0 flex-1">
            <p className="text-[11px] text-slate-400 truncate">
              <Link to={`/dtm/history/school?book=${book.id}`} className="hover:text-white">
                {t('dtm.textbooks.grade', { n: book.grade })} · <span lang="uz">{data.subject}</span>
              </Link>
              {' · '}<span lang="uz">{chapter.title}</span>
            </p>
            <p lang="uz" className="text-sm font-bold text-white truncate">{topicNo(topic)}. {topic.title}</p>
          </div>
          {best && (
            <span className="text-[11px] text-slate-400">{t('dtm.history.school.best', { c: best.correct, n: best.total })}</span>
          )}
          <span className="text-xs text-slate-400">{t('dtm.history.school.answered', { n: answered, total })}</span>
          <button type="button" onClick={submit} disabled={submitted || answered === 0}
                  className="btn-primary text-xs px-4 py-1.5 disabled:opacity-50">
            {submitted ? t('dtm.history.school.result', { c: correct, n: total }) : t('dtm.history.school.check')}
          </button>
        </div>

        <section className="grid lg:grid-cols-[minmax(0,1.08fr)_minmax(0,1fr)] grid-cols-1 gap-5 flex-1 min-h-0 content-start lg:content-stretch lg:overflow-hidden overflow-y-auto">
          <article ref={textRef} className="paper-panel lg:overflow-auto lg:!px-8">
            <p className="text-[10px] tracking-[0.25em] text-slate-500 mb-1">
              {t('dtm.history.school.topicN', { n: topicNo(topic) }).toUpperCase()}
              {topic.pages && <span className="ml-2 tracking-normal normal-case text-[11px] text-slate-500">· {t('dtm.history.school.pages', { p: topic.pages })}</span>}
            </p>
            <h2 lang="uz" className="text-2xl font-bold text-slate-900 mb-3">{topic.title}</h2>

            <AnnotatedText topic={topic} scrollRef={textRef} />

            <InfoTable title={t('dtm.history.school.dates')} rows={topic.dates} />
            <InfoTable title={t('dtm.history.school.people')} rows={topic.people} />
            <InfoTable title={t('dtm.history.school.terms')} rows={topic.terms} />

            <p className="mt-5 text-[11px] text-slate-500">{t('dtm.history.school.source', { s: data.source, n: topicNo(topic) })}</p>
          </article>

          <aside ref={questionsRef} className="paper-panel lg:overflow-auto flex flex-col gap-4">
            <p lang="uz" className="text-[10px] tracking-[0.25em] text-slate-500">
              {tUz('dtm.history.school.questions', { a: 1, b: total }).toUpperCase()}
            </p>
            {groups.map(g => (
              <div key={g.items[0].i} className="flex flex-col gap-3">
                <div lang="uz" className="rounded-xl border border-slate-300 bg-white/70 p-3.5 text-[13px] leading-6 text-slate-800 whitespace-pre-line">
                  {g.kind === 'tf'
                    ? tUz('dtm.history.school.tfIntro', { a: g.items[0].i + 1, b: g.items[g.items.length - 1].i + 1 })
                    : tUz('dtm.history.school.mcqIntro', { a: g.items[0].i + 1, b: g.items[g.items.length - 1].i + 1 })}
                </div>
                {g.items.map(({ q, i }) => (
                  <QuestionCard key={i} num={i + 1} q={q} value={answers[i]} submitted={submitted}
                                onChange={v => setAnswers(a => ({ ...a, [i]: v }))} />
                ))}
              </div>
            ))}

            {submitted ? (
              <div ref={resultRef} className={`rounded-2xl p-4 border-2 ${passed ? 'border-emerald-500/50 bg-emerald-500/10' : 'border-amber-500/50 bg-amber-500/10'}`}>
                <p className={`text-lg font-extrabold ${passed ? 'text-emerald-700' : 'text-amber-700'}`}>
                  {t('dtm.history.school.result', { c: correct, n: total })}
                </p>
                <p className="text-sm text-slate-700 mt-1">{passed ? t('dtm.history.school.passed') : t('dtm.history.school.failed')}{won && <b className="ml-1.5 whitespace-nowrap text-emerald-700">+{TOPIC_XP} XP</b>}</p>
                <div className="mt-3 flex gap-2 flex-wrap">
                  <button type="button" onClick={retry}
                          className="rounded-lg px-3 py-1.5 text-sm border border-slate-300 bg-white hover:bg-slate-100 text-slate-800 active:scale-[0.97]">
                    {t('dtm.history.school.retry')}
                  </button>
                  {next && (
                    <button type="button" onClick={() => go(next)}
                            className="rounded-lg px-3 py-1.5 text-sm bg-blue-600 hover:bg-blue-700 text-white font-semibold active:scale-[0.97]">
                      {t('dtm.history.school.next')} →
                    </button>
                  )}
                </div>
              </div>
            ) : (
              <button type="button" onClick={submit} disabled={answered === 0}
                      className="rounded-xl px-4 py-2.5 bg-blue-600 hover:bg-blue-700 text-white font-semibold disabled:opacity-50 active:scale-[0.98]">
                {t('dtm.history.school.check')}
              </button>
            )}

            <div className="flex justify-between gap-2 text-[12px] pt-1">
              {prev ? (
                <button lang="uz" type="button" onClick={() => go(prev)} className="text-slate-600 hover:text-slate-900 text-left">
                  ← {topicNo(prev)}. {prev.title}
                </button>
              ) : <span />}
              {next && (
                <button lang="uz" type="button" onClick={() => go(next)} className="text-slate-600 hover:text-slate-900 text-right">
                  {topicNo(next)}. {next.title} →
                </button>
              )}
            </div>
          </aside>
        </section>
        <BooksDrawer open={drawer} onClose={() => setDrawer(false)} bookId={book.id} topicN={topic.n} />
      </AppShell>
    </>
  )
}

// ───────────────────────── Matn: belgilash va izohlar ─────────────────────────

type Pop =
  | { kind: 'new'; para: number; start: number; end: number; quote: string; overlap: boolean; x: number; y: number }
  | { kind: 'edit'; id: string; x: number; y: number }

const POP_W = 300
const POP_H = 230

function placeNear(rect: DOMRect) {
  const x = Math.min(Math.max(rect.left, 8), window.innerWidth - POP_W - 8)
  const below = rect.bottom + 8
  const y = below + POP_H > window.innerHeight ? Math.max(8, rect.top - POP_H - 8) : below
  return { x, y }
}

function AnnotatedText({ topic, scrollRef }: { topic: SchoolTopic; scrollRef: React.RefObject<HTMLElement | null> }) {
  const { t } = useTranslation()
  const notes = useHistorySchool(s => s.notes[topic.id]) ?? EMPTY_NOTES
  const rootRef = useRef<HTMLDivElement>(null)
  const [pop, setPop] = useState<Pop | null>(null)

  // Matn aylantirilganda oyna joyidan siljib qolmasin — yopiladi.
  useEffect(() => {
    const el = scrollRef.current
    if (!el || !pop) return
    const close = () => setPop(null)
    // Katta ekranda matnning o'zi, kichigida uning ota elementi (butun sahifa) aylanadi.
    const targets = [el, el.parentElement]
    targets.forEach(x => x?.addEventListener('scroll', close, { passive: true }))
    return () => targets.forEach(x => x?.removeEventListener('scroll', close))
  }, [pop, scrollRef])

  const onSelect = () => {
    const sel = window.getSelection()
    if (!sel || sel.isCollapsed || !sel.rangeCount) return
    const range = sel.getRangeAt(0)
    const paraOf = (n: Node) => (n.nodeType === 1 ? (n as Element) : n.parentElement)?.closest<HTMLElement>('[data-para]')
    const a = paraOf(range.startContainer)
    const b = paraOf(range.endContainer)
    if (!a || !b || !rootRef.current?.contains(a)) return
    const para = Number(a.dataset.para)
    const pre = document.createRange()
    pre.selectNodeContents(a)
    pre.setEnd(range.startContainer, range.startOffset)
    const full = a.textContent ?? ''
    let start = pre.toString().length
    // Bir necha abzasga cho'zilgan belgi birinchi abzas oxirida kesiladi.
    let end = a === b ? start + range.toString().length : full.length
    while (start < end && /\s/.test(full[start])) start++
    while (end > start && /\s/.test(full[end - 1])) end--
    if (end - start < 2) return
    const overlap = notes.some(n => n.para === para && n.start < end && start < n.end)
    setPop({ kind: 'new', para, start, end, quote: full.slice(start, end), overlap, ...placeNear(range.getBoundingClientRect()) })
  }
  const onPointerUp = () => window.setTimeout(onSelect, 0)

  const openNote = (n: TextNote, el: Element) => setPop({ kind: 'edit', id: n.id, ...placeNear(el.getBoundingClientRect()) })

  const render = (text: string, para: number): ReactNode[] => {
    const list = notes.filter(n => n.para === para).sort((x, y) => x.start - y.start)
    const out: ReactNode[] = []
    let pos = 0
    for (const n of list) {
      // Matn qayta yozilgan bo'lsa, eski belgi noto'g'ri joyga tushmasin.
      if (n.start < pos || n.end > text.length || text.slice(n.start, n.end) !== n.quote) continue
      if (n.start > pos) out.push(text.slice(pos, n.start))
      const c = COLOR_STYLE[n.color]
      out.push(
        <mark key={n.id} data-note={n.id} title={n.comment || undefined}
              onClick={e => { e.stopPropagation(); openNote(n, e.currentTarget) }}
              style={{ background: c.bg, boxShadow: `inset 0 -2px 0 ${c.line}` }}
              className="rounded-[3px] px-[1px] text-inherit cursor-pointer">
          {text.slice(n.start, n.end)}
          {n.comment && <MessageSquare aria-hidden className="inline w-3 h-3 ml-0.5 -mt-2" style={{ color: c.line }} />}
        </mark>,
      )
      pos = n.end
    }
    out.push(text.slice(pos))
    return out
  }

  return (
    <>
      <div lang="uz" ref={rootRef} onMouseUp={onPointerUp} onTouchEnd={onPointerUp}
           className="text-[15.5px] leading-[1.85] text-slate-800 selection:bg-blue-200">
        {topic.text.map((p, i) => p.startsWith('## ')
          ? <h3 key={i} data-para={i} className="text-[16px] font-bold text-slate-900 mt-5 mb-1">{render(p.slice(3), i)}</h3>
          : <p key={i} data-para={i} className="mb-3">{render(p, i)}</p>)}
      </div>

      <p className="mt-2 text-[11.5px] text-slate-500 italic">{t('dtm.history.school.note.hint')}</p>

      {notes.length > 0 && (
        <div className="mt-4">
          <p className="text-[11px] font-bold tracking-[0.15em] text-slate-600 mb-1.5">
            {t('dtm.history.school.note.mine', { n: notes.length }).toUpperCase()}
          </p>
          <div className="flex flex-col gap-1.5">
            {[...notes].sort((x, y) => x.para - y.para || x.start - y.start).map(n => (
              <button key={n.id} type="button"
                      onClick={e => {
                        const el = rootRef.current?.querySelector(`[data-note="${n.id}"]`)
                        const target = el ?? e.currentTarget
                        el?.scrollIntoView({ block: 'center', behavior: 'smooth' })
                        // Aylantirish tugagach ochiladi (aks holda scroll uni darhol yopadi).
                        window.setTimeout(() => openNote(n, target), 450)
                      }}
                      className="text-left rounded-lg bg-white/60 border border-slate-300 px-3 py-2 hover:bg-white"
                      style={{ borderLeft: `4px solid ${COLOR_STYLE[n.color].line}` }}>
                <span lang="uz" className="block text-[12.5px] italic text-slate-700 line-clamp-2">«{n.quote}»</span>
                {n.comment && <span className="block text-[12.5px] text-slate-900 mt-0.5">{n.comment}</span>}
              </button>
            ))}
          </div>
        </div>
      )}

      {pop && <NotePopover pop={pop} topicId={topic.id} notes={notes} onClose={() => setPop(null)} />}
    </>
  )
}

function NotePopover({ pop, topicId, notes, onClose }: { pop: Pop; topicId: string; notes: TextNote[]; onClose: () => void }) {
  const { t } = useTranslation()
  const lastColor = useHistorySchool(s => s.lastColor)
  const addNote = useHistorySchool(s => s.addNote)
  const updateNote = useHistorySchool(s => s.updateNote)
  const removeNote = useHistorySchool(s => s.removeNote)
  const note = pop.kind === 'edit' ? notes.find(n => n.id === pop.id) : undefined
  const [color, setColor] = useState<NoteColor>(note?.color ?? lastColor)
  const [comment, setComment] = useState(note?.comment ?? '')
  const ref = useRef<HTMLDivElement>(null)

  useEffect(() => {
    const onDown = (e: MouseEvent) => { if (!ref.current?.contains(e.target as Node)) onClose() }
    const onKey = (e: KeyboardEvent) => { if (e.key === 'Escape') onClose() }
    document.addEventListener('mousedown', onDown)
    document.addEventListener('keydown', onKey)
    return () => { document.removeEventListener('mousedown', onDown); document.removeEventListener('keydown', onKey) }
  }, [onClose])

  if (pop.kind === 'edit' && !note) return null
  const blocked = pop.kind === 'new' && pop.overlap

  const pickColor = (c: NoteColor) => {
    setColor(c)
    if (note) updateNote(topicId, note.id, { color: c })
  }
  const saveIt = () => {
    if (pop.kind === 'new') {
      addNote(topicId, { para: pop.para, start: pop.start, end: pop.end, quote: pop.quote, color, comment: comment.trim() })
      window.getSelection()?.removeAllRanges()
    } else if (note) {
      updateNote(topicId, note.id, { comment: comment.trim(), color })
    }
    onClose()
  }

  return (
    <div ref={ref} role="dialog" aria-label={t('dtm.history.school.note.title')}
         style={{ left: pop.x, top: pop.y, width: POP_W }}
         className="fixed z-[70] rounded-2xl bg-white text-slate-800 shadow-2xl border border-slate-200 p-3.5">
      <p lang="uz" className="text-[11px] italic text-slate-500 line-clamp-2 mb-2">«{pop.kind === 'new' ? pop.quote : note!.quote}»</p>
      {blocked ? (
        <p className="text-[12.5px] text-rose-700">{t('dtm.history.school.note.overlap')}</p>
      ) : (
        <>
          <p className="text-[11px] font-semibold text-slate-500 mb-1.5">{t('dtm.history.school.note.color')}</p>
          <div className="flex gap-2 mb-3">
            {NOTE_COLORS.map(c => (
              <button key={c} type="button" onClick={() => pickColor(c)}
                      aria-label={t(`dtm.history.school.note.colors.${c}`)} aria-pressed={color === c}
                      style={{ background: COLOR_STYLE[c].bg, borderColor: COLOR_STYLE[c].line }}
                      className={`w-7 h-7 rounded-full border-2 transition active:scale-90
                                  ${color === c ? 'ring-2 ring-offset-2 ring-slate-800' : ''}`} />
            ))}
          </div>
          <textarea value={comment} onChange={e => setComment(e.target.value)} rows={3} maxLength={500}
                    autoFocus={pop.kind === 'new'}
                    placeholder={t('dtm.history.school.note.placeholder')}
                    className="w-full resize-none rounded-lg border border-slate-300 bg-slate-50 px-2.5 py-2 text-[13px]
                               focus:outline-none focus:ring-2 focus:ring-blue-500" />
        </>
      )}
      <div className="mt-2.5 flex items-center gap-2">
        {note && (
          <button type="button" onClick={() => { removeNote(topicId, note.id); onClose() }}
                  className="inline-flex items-center gap-1 text-[12.5px] text-rose-600 hover:text-rose-700 mr-auto">
            <Trash2 className="w-3.5 h-3.5" /> {t('dtm.history.school.note.remove')}
          </button>
        )}
        <button type="button" onClick={onClose}
                className={`text-[12.5px] text-slate-600 hover:text-slate-900 px-2 py-1 ${note ? '' : 'ml-auto'}`}>
          {t('dtm.history.school.note.cancel')}
        </button>
        {!blocked && (
          <button type="button" onClick={saveIt}
                  className="rounded-lg bg-blue-600 hover:bg-blue-700 text-white text-[12.5px] font-semibold px-3 py-1.5 active:scale-[0.97]">
            {pop.kind === 'new' ? t('dtm.history.school.note.add') : t('dtm.history.school.note.save')}
          </button>
        )}
      </div>
    </div>
  )
}

function InfoTable({ title, rows }: { title: string; rows: [string, string][] }) {
  if (!rows.length) return null
  return (
    <div className="mt-4">
      <p className="text-[11px] font-bold tracking-[0.15em] text-slate-600 mb-1.5">{title.toUpperCase()}</p>
      <div lang="uz" className="rounded-xl border border-slate-300 bg-white/60 divide-y divide-slate-200">
        {rows.map(([a, b]) => (
          <div key={a} className="grid grid-cols-[minmax(90px,34%)_1fr] gap-3 px-3 py-2 text-[13px]">
            <b className="text-slate-900">{a}</b>
            <span className="text-slate-700">{b}</span>
          </div>
        ))}
      </div>
    </div>
  )
}

function QuestionCard({ num, q, value, submitted, onChange }: {
  num: number
  q: SchoolQuestion
  value: string | number | undefined
  submitted: boolean
  onChange: (v: string | number) => void
}) {
  const { t } = useTranslation()
  const right = submitted && isCorrect(q, value)
  const wrong = submitted && !right
  const options: { label: string; value: string | number }[] = q.kind === 'tf'
    ? TF_OPTIONS.map(o => ({ label: o, value: o }))
    : (q.options ?? []).map((o, i) => ({ label: `${'ABCD'[i]}) ${o}`, value: i }))
  const answerLabel = q.kind === 'tf' ? String(q.answer) : `${'ABCD'[q.answer as number]}) ${q.options?.[q.answer as number]}`

  return (
    <div className={`rounded-xl p-3.5 border transition
                     ${right ? 'border-emerald-500/60 bg-emerald-500/10'
                       : wrong ? 'border-rose-500/60 bg-rose-500/10'
                       : 'border-slate-300 bg-white/60'}`}>
      <p lang="uz" className="text-[14px] text-slate-800 mb-2 leading-snug">
        <b className="text-slate-900 mr-2">{num}.</b>{q.prompt}
      </p>
      <div lang="uz" className={`flex gap-1.5 flex-wrap ${q.kind === 'mcq' ? 'flex-col' : ''}`}>
        {options.map(o => {
          const selected = value === o.value
          const isAnswer = submitted && o.value === q.answer
          return (
            <button key={String(o.value)} type="button" disabled={submitted} onClick={() => onChange(o.value)}
                    className={`text-left rounded-lg px-3 py-1.5 text-[13px] transition
                                ${q.kind === 'mcq' ? 'w-full' : ''}
                                ${isAnswer ? 'bg-emerald-600 border border-emerald-700 text-white'
                                  : selected ? (submitted ? 'bg-rose-500 border border-rose-600 text-white' : 'bg-blue-600 border border-blue-700 text-white')
                                  : 'border border-slate-300 text-slate-700 bg-white hover:bg-slate-100'}
                                disabled:cursor-default`}>
              {o.label}
            </button>
          )
        })}
      </div>
      {submitted && (
        <p className="mt-2 text-[12.5px] leading-5 text-slate-700">
          {wrong && value === undefined && <span className="font-semibold text-rose-700">{t('dtm.history.school.noAnswer')} </span>}
          {wrong && <span className="font-semibold">{t('dtm.history.school.answerIs', { a: answerLabel })} </span>}
          <span lang="uz">{q.explain}</span>
        </p>
      )}
    </div>
  )
}
