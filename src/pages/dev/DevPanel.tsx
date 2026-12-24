import { InlineIcon } from '../../components/ui/InlineIcon'
import { BookOpen, ChartColumn, CircleHelp, Clapperboard, Compass, Flower2, GraduationCap, HardDrive, Headphones, KeyRound, Leaf, Library, MessageSquareQuote, Newspaper, RefreshCw, Repeat, Snowflake, Sun, Target, Ticket, TreePine, TrendingUp, Smartphone, TriangleAlert, UserRound, Users, Wrench, type LucideIcon } from 'lucide-react'
// =============================================================================
// Dev Panel — single-account content admin.
// Tabs:
//   • Audio    — upload Listening MP3s, mapped by slot key (c18-t1-p1)
//   • Articles — link to the existing public article editor
//   • Lessons  — create/edit custom lessons stored in localStorage
//   • Stats    — content counts + storage usage
// =============================================================================
import { useEffect, useMemo, useRef, useState } from 'react'
import { Link, Navigate, useNavigate } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { Cosmos } from '@/components/layout/Cosmos'
import { AppShell } from '@/components/layout/AppShell'
import { Topbar } from '@/components/layout/Topbar'
import { useAuth } from '@/store/auth'
import { useDevContent, type DtmSubject, type DtmDocument } from '@/store/devContent'
import { useUserArticles } from '@/store/userArticles'
import { isDevUser, DEV_EMAIL } from '@/lib/dev'
import { cn } from '@/lib/cn'
import { extractPdfText, parseCambridgeReading, parseCambridgeListening, looksScanned, ocrPdfPages, type OcrProgress, type PdfExtraction, type ParsedPart } from '@/lib/pdfParser'
import { MediaPlayer } from '@/components/ui/MediaPlayer'
import { admin, learning, isMockMode, levelTestStats, siteSettings } from '@/lib/api'
import { LOGIN_SCENES, isLoginScene, resolveScene, type LoginScene } from '@/components/login/seasons'
import { detectMedia } from '@/lib/media'
import type { RetentionRow, PresenceDaySummary, PresenceDayRow, UserRole, ListeningAudioRow, LessonDetail, LessonLevel, LessonKind, CambridgeBook, BookKind, TranscriptCue, LessonTrack, IeltsSkill } from '@/types'
import { WaitlistTab } from '@/pages/dev/WaitlistTab'
import { ReviewsTab } from '@/pages/dev/ReviewsTab'
import { QuestionsTab } from '@/pages/dev/QuestionsTab'
import { CodesTab } from '@/pages/dev/CodesTab'
import { TextbooksAdmin } from '@/pages/dev/TextbooksAdmin'
import { IELTS_SKILLS, LESSON_TRACKS } from '@/lib/lessonTracks'

type Tab = 'panels' | 'scene' | 'audio' | 'articles' | 'cambridge' | 'books' | 'dtm' | 'lessons' | 'stats' | 'retention' | 'waitlist' | 'reviews' | 'questions' | 'codes'

export function DevPanel() {
  const { t } = useTranslation()
  const user = useAuth(s => s.user)
  const [tab, setTab] = useState<Tab>('panels')

  if (!isDevUser(user)) {
    // Block non-dev users
    return <Navigate to="/home" replace />
  }

  return (
    <>
      <Cosmos />
      <AppShell>
        <div className="dev-panel contents text-white">
        <Topbar variant="banner" bannerEmoji={<Wrench size={24} aria-hidden="true" />} bannerTitle={t('dev.panel')} bannerSubtitle={t('dev.panelSub')} />

        {/* Tabs */}
        <div className="glass-panel px-4 py-3 flex items-center gap-2 flex-wrap">
          <span className="px-2 py-0.5 rounded-md text-[10px] font-bold bg-cosmic-mint/20 text-cosmic-mint border border-cosmic-mint/40 mr-2">{t('dev.badge')}</span>
          {([
            ['panels',   Compass, t('dev.tabs.panels')],
            ['scene',    TreePine, t('dev.tabs.scene')],
            ['audio',    Headphones, t('dev.tabs.audio')],
            ['articles', Newspaper, t('dev.tabs.articles')],
            ['cambridge', BookOpen, t('dev.tabs.cambridge')],
            ['books',    Library, t('dev.tabs.books')],
            ['dtm',      GraduationCap, t('dev.tabs.dtm')],
            ['lessons',  Clapperboard, t('dev.tabs.lessons')],
            ['stats',    ChartColumn, t('dev.tabs.stats')],
            ['retention', TrendingUp, t('dev.tabs.retention')],
            ['waitlist', Smartphone, t('dev.tabs.waitlist')],
            ['reviews',  MessageSquareQuote, t('dev.tabs.reviews')],
            ['questions', CircleHelp, t('dev.tabs.questions')],
            ['codes', Ticket, t('dev.tabs.codes')],
          ] as const).map(([id, Icon, label]) => (
            <button key={id} onClick={() => setTab(id as Tab)}
                    className={cn('px-3 py-1.5 rounded-full text-xs font-bold transition flex items-center gap-1.5',
                      tab === id
                        ? 'bg-cosmic-mint/15 border border-cosmic-mint/45 text-cosmic-mint'
                        : 'border border-white/10 text-slate-300 hover:bg-white/[0.05]')}>
              <Icon size={15} aria-hidden />{label}
            </button>
          ))}
          <span className="ml-auto text-[11px] text-slate-500 font-mono">
            {DEV_EMAIL}
          </span>
        </div>

        <section className="flex-1 min-h-0 overflow-auto">
          {tab === 'panels'   && <PanelsTab />}
          {tab === 'scene'    && <LoginSceneTab />}
          {tab === 'audio'    && <AudioTab />}
          {tab === 'articles' && <ArticlesTab />}
          {tab === 'cambridge' && <CambridgeTab />}
          {tab === 'books'    && <BooksTab />}
          {tab === 'dtm'      && <><DtmTab /><TextbooksAdmin /></>}
          {tab === 'lessons'  && <LessonsTab />}
          {tab === 'stats'    && <><LevelTestStats /><StatsTab /></>}
          {tab === 'retention' && <RetentionTab />}
          {tab === 'waitlist' && <WaitlistTab />}
          {tab === 'reviews' && <ReviewsTab />}
          {tab === 'questions' && <QuestionsTab />}
          {tab === 'codes' && <CodesTab />}
        </section>
        </div>
      </AppShell>
    </>
  )
}

// ───────────────────────── Panels (role switcher) ─────────────────────────
// Lets the single dev/founder account preview each role's panel without
// creating separate accounts. previewRole() overrides the role locally only
// (client-side) — the real profile in Supabase is untouched.

const PANEL_ROLES: {
  role: UserRole
  Icon: LucideIcon
  name: string
  desc: string
  home: string
  nav: string[]
  accent: string
}[] = [
  {
    role: 'student', Icon: UserRound, name: 'Student panel', home: '/home',
    desc: 'Umumiy ingliz tili — darslar, lug‘at, Error DNA, statistika.',
    nav: ['Dashboard', 'AI Tutor', 'Lesson', 'Listening', 'Reading', 'Speaking', 'Writing', 'Vocabulary', 'Error DNA', 'Stats'],
    accent: 'from-cosmic-mint/20 to-cosmic-sky/10 border-cosmic-mint/40',
  },
  {
    role: 'adult', Icon: GraduationCap, name: 'Adult / IELTS panel', home: '/home',
    desc: 'Kattalar / IELTS yo‘nalishi — bir xil o‘quv oqimi, IELTS urg‘usi bilan.',
    nav: ['Dashboard', 'AI Tutor', 'Lesson', 'Listening', 'Reading', 'Speaking', 'Writing', 'Vocabulary', 'Error DNA', 'Stats'],
    accent: 'from-violet-400/20 to-blue-500/10 border-violet-300/40',
  },
  {
    role: 'dtm', Icon: Target, name: 'DTM panel', home: '/dtm/home',
    desc: 'O‘zbekiston DTM tayyorgarligi — Matematika, Ingliz tili, Ona tili, Mock, Past Papers.',
    nav: ['DTM Home', 'Mathematics', 'English', 'Native language', 'History', 'Mock Tests', 'Past Papers', 'My Progress'],
    accent: 'from-emerald-400/20 to-teal-500/10 border-emerald-300/40',
  },
  {
    role: 'parent', Icon: Users, name: 'Parent panel', home: '/parent',
    desc: 'Ota-ona nazorati — farzand progressi, hisobotlar, nazorat sozlamalari, billing.',
    nav: ['Dashboard', 'Reports', 'Controls', 'Billing'],
    accent: 'from-amber-300/20 to-orange-500/10 border-amber-300/40',
  },
]

function PanelsTab() {
  const user = useAuth(s => s.user)
  const previewRole = useAuth(s => s.previewRole)
  const navigate = useNavigate()
  const activeRole = user?.role

  function switchTo(role: UserRole, home: string) {
    previewRole(role)
    navigate(home)
  }

  return (
    <div className="flex flex-col gap-5 p-1">
      <div className="glass-panel p-5">
        <h3 className="text-lg font-bold text-white">Panellar (rol almashtirish)</h3>
        <p className="text-xs text-slate-400 mt-1 leading-relaxed">
          Bitta dev akkaunt bilan har bir foydalanuvchi panelini ko‘rib chiqing. Faqat lokal
          ko‘rinishni o‘zgartiradi — Supabase’dagi haqiqiy profil (<span className="font-mono">{user?.role}</span>) o‘zgarmaydi.
          Dev Panel har doim ochiq qoladi, shuning uchun istalgan vaqtda qaytishingiz mumkin.
        </p>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
        {PANEL_ROLES.map(p => {
          const isActive = activeRole === p.role
          return (
            <div key={p.role}
                 className={cn('glass-panel p-5 flex flex-col gap-3 border bg-gradient-to-br',
                   isActive ? p.accent : 'from-white/[0.02] to-white/[0.01] border-white/10')}>
              <div className="flex items-center gap-3">
                <div className="w-11 h-11 rounded-xl grid place-items-center text-2xl border border-white/12 bg-white/[0.04] shrink-0">
                  <p.Icon size={26} aria-hidden />
                </div>
                <div className="min-w-0">
                  <p className="text-base font-bold text-white truncate">{p.name}</p>
                  <p className="text-[11px] text-slate-400 font-mono">role: {p.role}</p>
                </div>
                {isActive && (
                  <span className="ml-auto text-[10px] font-bold px-2 py-0.5 rounded-full bg-cosmic-mint/20 text-cosmic-mint border border-cosmic-mint/40 shrink-0">
                    HOZIRGI
                  </span>
                )}
              </div>

              <p className="text-xs text-slate-300 leading-relaxed">{p.desc}</p>

              <div className="flex flex-wrap gap-1.5">
                {p.nav.map(n => (
                  <span key={n} className="text-[10px] px-2 py-0.5 rounded-full border border-white/10 text-slate-400">{n}</span>
                ))}
              </div>

              <button
                onClick={() => switchTo(p.role, p.home)}
                disabled={isActive}
                className={cn('mt-auto w-full py-2.5 rounded-xl text-sm font-bold transition active:scale-[0.98]',
                  isActive
                    ? 'bg-white/[0.04] border border-white/10 text-slate-500 cursor-default'
                    : 'btn-mint')}>
                {isActive ? 'Hozir shu panel' : `${p.name}ga o‘tish →`}
              </button>
            </div>
          )
        })}
      </div>
    </div>
  )
}

// ───────────────────────── Audio ─────────────────────────

function AudioTab() {
  const { t } = useTranslation()

  const [audio, setAudio] = useState<ListeningAudioRow[]>([])
  const [loading, setLoading] = useState(true)
  const [slot, setSlot] = useState('')
  const [picked, setPicked] = useState<File | null>(null)
  const [uploading, setUploading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const fileRef = useRef<HTMLInputElement>(null)

  const ok = slot.trim().length >= 3 && !!picked && !isMockMode

  function refresh() {
    setLoading(true)
    admin.listListeningAudio().then(setAudio).finally(() => setLoading(false))
  }
  useEffect(refresh, [])

  async function upload() {
    if (!ok || !picked) return
    setUploading(true)
    setError(null)
    try {
      await admin.uploadListeningAudio(slot.trim(), picked)
      setSlot('')
      setPicked(null)
      if (fileRef.current) fileRef.current.value = ''
      refresh()
    } catch (e) {
      setError(e instanceof Error ? e.message : String(e))
    } finally {
      setUploading(false)
    }
  }

  async function remove(s: string) {
    try {
      await admin.removeListeningAudio(s)
      refresh()
    } catch (e) {
      setError(e instanceof Error ? e.message : String(e))
    }
  }

  return (
    <div className="grid grid-cols-1 lg:grid-cols-[1fr_1fr] gap-5 p-1">
      {/* Upload card */}
      <div className="glass-panel p-5 flex flex-col gap-3 h-fit">
        <header>
          <h3 className="text-lg font-bold text-white">{t('dev.audio.title')}</h3>
          <p className="text-xs text-slate-400 mt-1 leading-relaxed">{t('dev.audio.sub')}</p>
        </header>

        {isMockMode && (
          <p className="text-xs text-amber-300 bg-amber-500/10 border border-amber-500/30 rounded-lg p-2.5">
            {t('dev.audio.mockNotice')}
          </p>
        )}

        <label className="text-[11px] uppercase tracking-wider text-slate-300 font-semibold">
          {t('dev.audio.slotLabel')}
        </label>
        <input value={slot} onChange={e => setSlot(e.target.value)}
               placeholder={t('dev.audio.slotPlaceholder')}
               className="input-glass font-mono text-sm" />

        <label className="text-[11px] uppercase tracking-wider text-slate-300 font-semibold mt-2">
          MP3
        </label>
        <button type="button" onClick={() => fileRef.current?.click()}
                className="rounded-2xl border-2 border-dashed border-white/15 hover:border-cosmic-mint/50 hover:bg-white/[0.03] transition px-4 py-6 text-center">
          <p className="text-2xl mb-1"><Headphones aria-hidden className="inline-block align-middle" size="1em" /></p>
          {picked
            ? <p className="text-sm text-cosmic-mint font-semibold truncate">{picked.name}</p>
            : <p className="text-xs text-slate-400">{t('dev.audio.drop')}</p>}
          {picked && <p className="text-[10px] text-slate-500 mt-1">{formatBytes(picked.size)}</p>}
        </button>
        <input ref={fileRef} type="file" accept="audio/mpeg,audio/mp3,audio/*"
               className="hidden"
               onChange={e => setPicked(e.target.files?.[0] ?? null)} />

        <button onClick={upload} disabled={!ok || uploading}
                className="btn-mint disabled:opacity-40 disabled:cursor-not-allowed">
          {uploading ? '…' : t('dev.audio.uploadBtn')}
        </button>

        {error && (
          <p className="text-xs text-rose-300 bg-rose-500/10 border border-rose-500/30 rounded-lg p-2">
            {error}
          </p>
        )}
      </div>

      {/* Existing list */}
      <div className="glass-panel p-5">
        <h4 className="text-sm font-bold text-white mb-3">{t('dev.audio.uploaded')} ({audio.length})</h4>
        {loading ? (
          <p className="text-xs text-slate-400 italic">…</p>
        ) : audio.length === 0
          ? <p className="text-xs text-slate-400 italic">{t('dev.audio.noneYet')}</p>
          : (
            <div className="flex flex-col gap-2 max-h-[480px] overflow-auto pr-1">
              {audio.map(a => (
                <div key={a.slot} className="rounded-xl p-3 bg-white/[0.03] border border-white/8">
                  <div className="flex items-baseline gap-2 flex-wrap">
                    <span className="px-2 py-0.5 rounded text-[10px] font-bold bg-cosmic-sky/15 text-cosmic-sky border border-cosmic-sky/30 font-mono">{a.slot}</span>
                    <span className="text-xs text-white truncate flex-1 min-w-0">{a.filename}</span>
                    <span className="text-[10px] text-slate-500">{formatBytes(a.sizeBytes)}</span>
                  </div>
                  <audio controls preload="metadata" className="w-full mt-2 h-8" src={a.url} />
                  <div className="mt-2 flex items-center justify-between text-[10px] text-slate-500">
                    <span>{new Date(a.uploadedAt).toLocaleString()}</span>
                    <button onClick={() => remove(a.slot)}
                            className="text-rose-300 hover:text-rose-400">
                      {t('dev.audio.remove')}
                    </button>
                  </div>
                </div>
              ))}
            </div>
          )}
      </div>
    </div>
  )
}

// ───────────────────────── Articles ─────────────────────────

function ArticlesTab() {
  const { t } = useTranslation()
  const list = useUserArticles(s => s.list)
  return (
    <div className="grid grid-cols-1 lg:grid-cols-[1fr_1fr] gap-5 p-1">
      <div className="glass-panel p-6 flex flex-col gap-3">
        <h3 className="text-lg font-bold text-white">{t('dev.articles.title')}</h3>
        <p className="text-sm text-slate-300 leading-relaxed">{t('dev.articles.sub')}</p>
        <Link to="/library/new" className="btn-mint w-fit">{t('dev.articles.open')}</Link>
        <p className="text-xs text-slate-400 italic mt-2">{t('dev.articles.manage')}</p>
      </div>

      <div className="glass-panel p-5">
        <h4 className="text-sm font-bold text-white mb-3">{list.length} {t('dev.tabs.articles')}</h4>
        <div className="flex flex-col gap-2 max-h-[480px] overflow-auto pr-1">
          {list.map(a => (
            <Link key={a.id} to={`/library/${a.id}`}
                  className="rounded-xl p-3 bg-white/[0.03] border border-white/8 hover:bg-white/[0.06] transition">
              <p className="text-sm font-bold text-white">{a.title}</p>
              <p className="text-[10px] text-slate-400 mt-0.5">{a.cefr} · {a.readingMin} min · {a.topics.join(', ')}</p>
            </Link>
          ))}
          {list.length === 0 && <p className="text-xs text-slate-400 italic">—</p>}
        </div>
      </div>
    </div>
  )
}

// ───────────────────────── Cambridge Materials / Books (PDF) ─────────────────────────
// Both tabs share one backend (the cambridge_books table) and split purely by
// `kind`: 'cambridge_ielts' is official Cambridge Press content with its own
// dedicated tab (more kinds of Cambridge Press material land here over time);
// 'general' / 'other' are everything else, kept under the plain Books tab.

function CambridgeTab() {
  return <BookManager scope="cambridge" />
}

function BooksTab() {
  return <BookManager scope="other" />
}

function BookManager({ scope }: { scope: 'cambridge' | 'other' }) {
  const { t } = useTranslation()
  const kindOptions: BookKind[] = scope === 'cambridge' ? ['cambridge_ielts'] : ['general', 'other']

  const [books, setBooks] = useState<CambridgeBook[]>([])
  const [loading, setLoading] = useState(true)
  const [picked, setPicked] = useState<File | null>(null)
  const [kind, setKind] = useState<BookKind>(kindOptions[0])
  const [testNumber, setTestNumber] = useState<number | undefined>(scope === 'cambridge' ? 1 : undefined)
  const [title, setTitle] = useState('')
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [ocrFrom, setOcrFrom] = useState('')
  const [ocrTo, setOcrTo] = useState('')
  const [ocrProgress, setOcrProgress] = useState<OcrProgress | null>(null)
  const fileRef = useRef<HTMLInputElement>(null)

  const ok = !!picked && title.trim().length >= 2 && !busy && !isMockMode

  function refresh() {
    setLoading(true)
    admin.listCambridgeBooks()
      .then(all => setBooks(all.filter(b => (b.kind === 'cambridge_ielts') === (scope === 'cambridge'))))
      .finally(() => setLoading(false))
  }
  useEffect(refresh, []) // eslint-disable-line

  /** Falls back to OCR when the PDF has no real text layer (scanned/photocopied
   *  book) -- extractPdfText finds nothing to find in that case. OCR is slow
   *  client-side, so an optional page range keeps it fast when the dev only
   *  needs one section (e.g. just the Reading pages) rather than the whole book. */
  async function resolveExtraction(file: File): Promise<{ extraction: PdfExtraction; usedOcr: boolean }> {
    const extraction = await extractPdfText(file)
    if (!looksScanned(extraction)) return { extraction, usedOcr: false }

    setOcrProgress({ page: 0, totalPages: 0, status: 'rendering' })
    try {
      const ocred = await ocrPdfPages(file, {
        fromPage: ocrFrom ? Number(ocrFrom) : undefined,
        toPage: ocrTo ? Number(ocrTo) : undefined,
        onProgress: setOcrProgress,
      })
      return { extraction: ocred, usedOcr: true }
    } finally {
      setOcrProgress(null)
    }
  }

  function mapParsedParts(parts: ParsedPart[]) {
    return parts.map(p => ({
      partNum: p.partNum,
      title: p.title,
      intro: p.intro,
      passage: p.passage,
      questionRange: p.questionRange,
      questions: p.questions.map(q => ({
        num: q.num, kind: q.kind, prompt: q.prompt,
        options: q.options, answers: q.answers,
      })),
    }))
  }

  /** One OCR pass feeds both skills. A skill whose test was not in the
   *  extracted pages (e.g. OCR limited to the Reading pages) comes back null,
   *  so it never overwrites what an earlier pass stored. */
  function parseBothSkills(extraction: PdfExtraction, testNo: number, usedOcr: boolean) {
    const ocrNote = 'This PDF had no text layer -- OCR was used instead. Double-check the parsed passages/questions for recognition errors.'
    const run = (fn: typeof parseCambridgeReading) => {
      const parsed = fn(extraction, testNo)
      const found = !parsed.warnings.some(w => w.startsWith('Could not find')) &&
        parsed.parts.some(p => p.questions.length > 0)
      if (!found) return null
      return { ...parsed, warnings: usedOcr ? [ocrNote, ...parsed.warnings] : parsed.warnings }
    }
    return { reading: run(parseCambridgeReading), listening: run(parseCambridgeListening) }
  }

  async function uploadAndParse() {
    if (!picked || !ok) return
    setBusy(true)
    setError(null)
    try {
      const { extraction, usedOcr } = await resolveExtraction(picked)
      const both = kind === 'cambridge_ielts'
        ? parseBothSkills(extraction, testNumber ?? 1, usedOcr)
        : { reading: null, listening: null }
      const reading = both.reading
      const readingWarnings = reading?.warnings ??
        [kind === 'cambridge_ielts' ? 'No Reading test found in the extracted pages.' : 'Auto-parse skipped for non-Cambridge book.']

      await admin.uploadCambridgeBook({
        title: title.trim(),
        kind,
        module: reading?.module ?? both.listening?.module ?? 'unknown',
        source: (reading?.source || both.listening?.source) || undefined,
        testNumber,
        file: picked,
        numPages: extraction.numPages,
        rawText: extraction.fullText,
        parts: reading ? mapParsedParts(reading.parts) : [],
        warnings: readingWarnings,
        listeningParts: both.listening ? mapParsedParts(both.listening.parts) : undefined,
        listeningWarnings: both.listening?.warnings,
      })

      setPicked(null)
      setTitle('')
      if (fileRef.current) fileRef.current.value = ''
      refresh()
    } catch (e) {
      setError(e instanceof Error ? e.message : String(e))
    } finally {
      setBusy(false)
    }
  }

  async function reparse(book: CambridgeBook) {
    setBusy(true)
    setError(null)
    try {
      // Re-extract from the public PDF URL (bucket is public, so a plain fetch works).
      const res = await fetch(book.pdfUrl)
      if (!res.ok) throw new Error(t('dev.cambridge.pdfGone'))   // PDFs were removed on 2026-12-24 to free storage
      const file = new File([await res.blob()], book.pdfFilename, { type: 'application/pdf' })
      const { extraction, usedOcr } = await resolveExtraction(file)
      const { reading, listening } = parseBothSkills(extraction, book.testNumber ?? 1, usedOcr)
      if (!reading && !listening) throw new Error(t('dev.cambridge.nothingFound'))
      if (reading) {
        await admin.updateCambridgeBook(book.id, 'reading', {
          rawText: extraction.fullText,
          numPages: extraction.numPages,
          module: reading.module,
          source: reading.source || undefined,
          parts: mapParsedParts(reading.parts),
          warnings: reading.warnings,
        })
      }
      if (listening) {
        await admin.updateCambridgeBook(book.id, 'listening', {
          rawText: extraction.fullText,
          numPages: extraction.numPages,
          parts: mapParsedParts(listening.parts),
          warnings: listening.warnings,
        })
      }
      refresh()
    } catch (e) {
      setError(e instanceof Error ? e.message : String(e))
    } finally {
      setBusy(false)
    }
  }

  async function remove(id: string) {
    try {
      await admin.removeCambridgeBook(id)
      refresh()
    } catch (e) {
      setError(e instanceof Error ? e.message : String(e))
    }
  }

  return (
    <div className="grid grid-cols-1 lg:grid-cols-[1fr_1.2fr] gap-5 p-1">
      {/* Upload card */}
      <div className="glass-panel p-5 flex flex-col gap-3 h-fit">
        <header>
          <h3 className="text-lg font-bold text-white">
            {scope === 'cambridge' ? t('dev.cambridge.title') : t('dev.books.title')}
          </h3>
          <p className="text-xs text-slate-400 mt-1 leading-relaxed">
            {scope === 'cambridge' ? t('dev.cambridge.sub') : t('dev.books.sub')}
          </p>
        </header>

        {isMockMode && (
          <p className="text-xs text-amber-300 bg-amber-500/10 border border-amber-500/30 rounded-lg p-2.5">
            {scope === 'cambridge' ? t('dev.cambridge.mockNotice') : t('dev.books.mockNotice')}
          </p>
        )}

        <Field label={t('dev.lessons.lessonTitle')}>
          <input className="input-glass" value={title}
                 onChange={e => setTitle(e.target.value)}
                 placeholder={scope === 'cambridge' ? 'Cambridge IELTS 18 — GT' : 'My reading workbook'} />
        </Field>

        {kindOptions.length > 1 ? (
          <Field label={t('dev.books.pickKind')}>
            <select className="input-glass" value={kind} onChange={e => setKind(e.target.value as BookKind)}>
              {kindOptions.map(k => (
                <option key={k} value={k} className="bg-slate-900 text-white">
                  {t(`dev.books.kinds.${k}`)}
                </option>
              ))}
            </select>
          </Field>
        ) : (
          <Field label={t('dev.books.pickKind')}>
            <span className="px-2 py-0.5 rounded text-[10px] font-bold bg-cosmic-mint/15 text-cosmic-mint border border-cosmic-mint/30 w-fit">
              {t(`dev.books.kinds.${kindOptions[0]}`)}
            </span>
          </Field>
        )}

        {scope === 'cambridge' && (
          <Field label={t('dev.cambridge.testNumber')}>
            <div className="flex gap-1.5">
              {[1, 2, 3, 4].map(n => (
                <button key={n} type="button" onClick={() => setTestNumber(n)}
                        className={cn('flex-1 py-1.5 rounded-lg text-sm font-bold border transition',
                          testNumber === n
                            ? 'bg-cosmic-mint/15 border-cosmic-mint/45 text-cosmic-mint'
                            : 'border-white/10 text-slate-400 hover:bg-white/[0.05]')}>
                  {n}
                </button>
              ))}
            </div>
          </Field>
        )}


        <button type="button" onClick={() => fileRef.current?.click()}
                className="rounded-2xl border-2 border-dashed border-white/15 hover:border-cosmic-mint/50 hover:bg-white/[0.03] transition px-4 py-6 text-center mt-1">
          <p className="text-2xl mb-1">{scope === 'cambridge' ? <BookOpen aria-hidden /> : <Library aria-hidden />}</p>
          {picked
            ? <p className="text-sm text-cosmic-mint font-semibold truncate">{picked.name}</p>
            : <p className="text-xs text-slate-400">{t('dev.books.drop')}</p>}
          {picked && <p className="text-[10px] text-slate-500 mt-1">{formatBytes(picked.size)}</p>}
        </button>
        <input ref={fileRef} type="file" accept="application/pdf,.pdf"
               className="hidden"
               onChange={e => setPicked(e.target.files?.[0] ?? null)} />

        <Field label={t('dev.books.ocrRange')}>
          <div className="flex items-center gap-2">
            <input className="input-glass w-20" type="number" min={1} placeholder={t('dev.books.ocrFrom')}
                   value={ocrFrom} onChange={e => setOcrFrom(e.target.value)} />
            <span className="text-slate-500 text-xs">–</span>
            <input className="input-glass w-20" type="number" min={1} placeholder={t('dev.books.ocrTo')}
                   value={ocrTo} onChange={e => setOcrTo(e.target.value)} />
          </div>
          <p className="text-[10px] text-slate-500 mt-1">{t('dev.books.ocrRangeHint')}</p>
        </Field>

        <button onClick={uploadAndParse} disabled={!ok}
                className="btn-mint disabled:opacity-40 disabled:cursor-not-allowed">
          {ocrProgress
            ? `OCR: ${ocrProgress.page}/${ocrProgress.totalPages} (${ocrProgress.status === 'recognizing' ? t('dev.books.ocrRecognizing') : t('dev.books.ocrRendering')})…`
            : busy ? t('dev.books.parsing') : t('dev.books.uploadBtn')}
        </button>

        {error && (
          <p className="text-xs text-rose-300 bg-rose-500/10 border border-rose-500/30 rounded-lg p-2">
            {error}
          </p>
        )}
      </div>

      {/* Existing books */}
      <div className="glass-panel p-5">
        <h4 className="text-sm font-bold text-white mb-3">
          {t('dev.books.uploaded')} ({books.length})
        </h4>
        {loading ? (
          <p className="text-xs text-slate-400 italic">…</p>
        ) : books.length === 0
          ? <p className="text-xs text-slate-400 italic">{t('dev.books.noneYet')}</p>
          : (
            <div className="flex flex-col gap-3 max-h-[600px] overflow-auto pr-1">
              {books.map(b => <BookCard key={b.id} book={b}
                                        onRemove={() => remove(b.id)}
                                        onReparse={() => reparse(b)}
                                        onChanged={refresh}
                                        busy={busy}
                                        ocrProgress={ocrProgress}
                                        showAudio={scope === 'cambridge'} />)}
            </div>
          )}
      </div>
    </div>
  )
}

function BookCard({ book, onRemove, onReparse, onChanged, busy, ocrProgress, showAudio }: {
  book: CambridgeBook
  onRemove: () => void
  onReparse: () => void
  onChanged: () => void
  busy: boolean
  ocrProgress?: OcrProgress | null
  showAudio?: boolean
}) {
  const { t } = useTranslation()
  const [open, setOpen] = useState(false)
  const [openListening, setOpenListening] = useState(false)
  const [openKey, setOpenKey] = useState(false)
  const totalQ = book.parts.reduce((s, p) => s + p.questions.length, 0)
  const keyed = (parts: CambridgeBook['parts']) =>
    parts.reduce((s, p) => s + p.questions.filter(q => (q.answers ?? []).length > 0).length, 0)

  return (
    <div className="rounded-xl p-3 bg-white/[0.03] border border-white/8">
      <div className="flex items-baseline gap-2 flex-wrap">
        <span className="px-2 py-0.5 rounded text-[10px] font-bold bg-cosmic-sky/15 text-cosmic-sky border border-cosmic-sky/30">
          {book.kind === 'cambridge_ielts' ? 'CAMB' : book.kind.toUpperCase()}
        </span>
        {book.module && book.module !== 'unknown' && (
          <span className="px-2 py-0.5 rounded text-[10px] font-bold bg-cosmic-mint/15 text-cosmic-mint border border-cosmic-mint/30">
            {book.module}
          </span>
        )}
        {book.testNumber != null && (
          <span className="px-2 py-0.5 rounded text-[10px] font-bold bg-violet-400/15 text-violet-300 border border-violet-400/30">
            {t('dev.cambridge.testBadge', { n: book.testNumber })}
          </span>
        )}
        <p className="text-sm font-bold text-white truncate flex-1 min-w-0">{book.title}</p>
      </div>
      <p className="text-[10px] text-slate-500 mt-1 truncate">{book.pdfFilename} · {formatBytes(book.pdfSize)}</p>

      <div className="grid grid-cols-3 gap-2 mt-2">
        <Stat n={book.numPages} l={t('dev.books.pages')} />
        <Stat n={book.parts.length} l={t('dev.books.parts')} />
        <Stat n={totalQ} l={t('dev.books.questions')} />
      </div>

      <div className="mt-3 flex flex-wrap gap-2 text-[11px]">
        <button onClick={() => setOpen(o => !o)}
                className="px-2.5 py-1 rounded-md border border-white/15 text-slate-200 hover:bg-white/[0.05]">
          <InlineIcon>{open ? '▼' : '▶'}</InlineIcon> {t('dev.books.preview')}
        </button>
        {showAudio && (
          <button onClick={() => setOpenListening(o => !o)}
                  className="px-2.5 py-1 rounded-md border border-white/15 text-slate-200 hover:bg-white/[0.05]">
            <InlineIcon>{openListening ? '▼' : '▶'}</InlineIcon> <Headphones aria-hidden className="inline-block align-middle" size="1em" /> {t('dev.cambridge.listeningQuestions')} ({book.listeningParts.reduce((s, p) => s + p.questions.length, 0)})
          </button>
        )}
        {showAudio && (
          <button onClick={() => setOpenKey(o => !o)}
                  className="px-2.5 py-1 rounded-md border border-white/15 text-slate-200 hover:bg-white/[0.05]">
            <InlineIcon>{openKey ? '▼' : '▶'}</InlineIcon> <KeyRound aria-hidden className="inline-block align-middle" size="1em" /> {t('dev.cambridge.answerKey')} (R {keyed(book.parts)}/{totalQ} · L {keyed(book.listeningParts)}/{book.listeningParts.reduce((s, p) => s + p.questions.length, 0)})
          </button>
        )}
        <button onClick={onReparse} disabled={busy}
                className="px-2.5 py-1 rounded-md border border-cosmic-mint/40 text-cosmic-mint hover:bg-cosmic-mint/10 disabled:opacity-40">
          {busy && ocrProgress
            ? `OCR: ${ocrProgress.page}/${ocrProgress.totalPages}…`
            : t('dev.books.reparse')}
        </button>
        <a href={book.pdfUrl} target="_blank" rel="noopener noreferrer"
           className="px-2.5 py-1 rounded-md border border-white/15 text-slate-200 hover:bg-white/[0.05]">
          PDF <InlineIcon>↗</InlineIcon>
        </a>
        {book.rawText && (
          <button onClick={() => downloadText(book.rawText, `${book.title}${book.testNumber != null ? `-test${book.testNumber}` : ''}-ocr.txt`)}
                  className="px-2.5 py-1 rounded-md border border-white/15 text-slate-200 hover:bg-white/[0.05]">
            {t('dev.books.downloadText')}
          </button>
        )}
        <button onClick={onRemove}
                className="ml-auto text-rose-300 hover:text-rose-400 px-2 py-1">
          {t('dev.books.remove')}
        </button>
      </div>

      {showAudio && <BookAudioPanel bookId={book.id} />}

      {openKey && <AnswerKeyEditor book={book} onSaved={onChanged} />}

      {book.warnings.length > 0 && (
        <details className="mt-2">
          <summary className="text-[10px] text-amber-300 cursor-pointer">
            <TriangleAlert aria-hidden className="inline-block align-middle" size="1em" /> {t('dev.books.warnings')} ({book.warnings.length})
          </summary>
          <ul className="text-[10px] text-amber-200/80 mt-1 list-disc list-inside">
            {book.warnings.map((w, i) => <li key={i}>{w}</li>)}
          </ul>
        </details>
      )}

      {open && (
        <div className="mt-3 border-t border-white/8 pt-3 flex flex-col gap-3">
          {book.parts.map(p => (
            <div key={p.partNum} className="rounded-lg bg-white/[0.02] border border-white/5 p-3">
              <p className="text-xs font-bold text-cosmic-sky">Part {p.partNum} · {p.title}</p>
              <p className="text-[11px] text-slate-300 mt-1.5 line-clamp-4 whitespace-pre-line">{p.passage}</p>
              {p.questions.length > 0 && (
                <details className="mt-2">
                  <summary className="text-[10px] text-slate-400 cursor-pointer">
                    {p.questions.length} {t('dev.books.questions')}
                  </summary>
                  <ol className="text-[11px] text-slate-200 mt-1.5 space-y-1 pl-4 list-decimal">
                    {p.questions.slice(0, 20).map(q => (
                      <li key={q.num}>
                        <span className="text-[9px] text-slate-500 mr-1">[{q.kind}]</span>
                        {q.prompt}
                      </li>
                    ))}
                  </ol>
                </details>
              )}
            </div>
          ))}
          <details>
            <summary className="text-[10px] text-slate-500 cursor-pointer">{t('dev.books.raw')}</summary>
            <pre className="text-[10px] text-slate-400 mt-1 max-h-60 overflow-auto whitespace-pre-wrap">{book.rawText.slice(0, 5000)}{book.rawText.length > 5000 ? '\n…' : ''}</pre>
          </details>
        </div>
      )}

      {openListening && (
        <div className="mt-3 border-t border-white/8 pt-3 flex flex-col gap-3">
          {book.listeningWarnings.length > 0 && (
            <p className="text-[10px] text-amber-300"><TriangleAlert aria-hidden className="inline-block align-middle" size="1em" /> {book.listeningWarnings.join(' ')}</p>
          )}
          {book.listeningParts.length === 0
            ? <p className="text-[11px] text-slate-400 italic">{t('dev.cambridge.noListeningYet')}</p>
            : book.listeningParts.map(p => (
                <div key={p.partNum} className="rounded-lg bg-white/[0.02] border border-white/5 p-3">
                  <p className="text-xs font-bold text-cosmic-sky">Part {p.partNum} · {p.title}</p>
                  {p.questions.length > 0 && (
                    <ol className="text-[11px] text-slate-200 mt-1.5 space-y-1 pl-4 list-decimal">
                      {p.questions.slice(0, 20).map(q => (
                        <li key={q.num}>{q.prompt}</li>
                      ))}
                    </ol>
                  )}
                </div>
              ))}
        </div>
      )}
    </div>
  )
}

// Answer-key editor: the parser fills answers from the book's answer-key
// pages, but OCR can't read some (boxed letters, merged columns). The dev
// fills or corrects those here; saving writes the parts back unchanged
// except for `answers`.
function AnswerKeyEditor({ book, onSaved }: { book: CambridgeBook; onSaved: () => void }) {
  const { t } = useTranslation()
  const toText = (parts: CambridgeBook['parts']) => Object.fromEntries(
    parts.flatMap(p => p.questions.map(q => [q.num, (q.answers ?? []).join(' / ')] as const)))
  const [values, setValues] = useState({ reading: toText(book.parts), listening: toText(book.listeningParts) })
  const [saving, setSaving] = useState(false)
  const [saved, setSaved] = useState(false)
  const [error, setError] = useState<string | null>(null)

  const withAnswers = (parts: CambridgeBook['parts'], text: Record<number, string>) => parts.map(p => ({
    ...p,
    questions: p.questions.map(q => ({
      ...q,
      answers: (text[q.num] ?? '').split('/').map(a => a.trim()).filter(Boolean),
    })),
  }))
  // The parser's "Answer key: ..." notes are stale once the dev edits answers.
  const keepWarnings = (ws: string[]) => ws.filter(w => !w.startsWith('Answer key'))

  async function save() {
    setSaving(true)
    setError(null)
    setSaved(false)
    try {
      if (book.parts.length) {
        await admin.updateCambridgeBook(book.id, 'reading', {
          numPages: book.numPages, rawText: book.rawText, module: book.module, source: book.source,
          parts: withAnswers(book.parts, values.reading), warnings: keepWarnings(book.warnings),
        })
      }
      if (book.listeningParts.length) {
        await admin.updateCambridgeBook(book.id, 'listening', {
          numPages: book.numPages, rawText: book.rawText,
          parts: withAnswers(book.listeningParts, values.listening), warnings: keepWarnings(book.listeningWarnings),
        })
      }
      setSaved(true)
      onSaved()
    } catch (e) {
      setError(e instanceof Error ? e.message : String(e))
    } finally {
      setSaving(false)
    }
  }

  const column = (skill: 'reading' | 'listening', parts: CambridgeBook['parts']) => (
    <div className="flex flex-col gap-1">
      <p className="text-xs font-bold text-cosmic-sky">{skill === 'reading' ? 'Reading' : 'Listening'}</p>
      {parts.flatMap(p => p.questions).map(q => {
        const v = values[skill][q.num] ?? ''
        return (
          <label key={q.num} className="flex items-center gap-2 text-[11px]">
            <span className="w-6 text-right text-slate-400">{q.num}</span>
            <input value={v}
                   onChange={e => setValues(s => ({ ...s, [skill]: { ...s[skill], [q.num]: e.target.value } }))}
                   className={`input-glass !py-1 !text-[11px] flex-1 ${v ? '' : 'border-amber-400/50'}`} />
          </label>
        )
      })}
    </div>
  )

  return (
    <div className="mt-3 border-t border-white/8 pt-3 flex flex-col gap-3">
      <p className="text-[10px] text-slate-400">{t('dev.cambridge.answerKeyHint')}</p>
      <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
        {book.parts.length > 0 && column('reading', book.parts)}
        {book.listeningParts.length > 0 && column('listening', book.listeningParts)}
      </div>
      <div className="flex items-center gap-3">
        <button onClick={save} disabled={saving}
                className="px-3 py-1.5 rounded-md border border-cosmic-mint/40 text-cosmic-mint text-[11px] hover:bg-cosmic-mint/10 disabled:opacity-40">
          {saving ? '…' : t('dev.cambridge.answerKeySave')}
        </button>
        {saved && <span className="text-[11px] text-cosmic-mint">{t('dev.cambridge.answerKeySaved')}</span>}
        {error && <span className="text-[11px] text-rose-300">{error}</span>}
      </div>
    </div>
  )
}

// Per-book Listening audio — 4 sections (matches Cambridge's fixed 4-part
// Listening format). One physical Cambridge book = one row per test here
// (Test 1, Test 2, ...), so a book with 4 tests means 4 rows x 4 slots =
// 16 audio files total, uploaded 4-at-a-time per test. Reuses the same
// listening_audio table/bucket as the Audio tab (migration 0016) -- just a
// different slot naming scheme (`<bookId>-p<n>`) so it doesn't collide with
// the built-in Cambridge 18 Test 1 demo content's `c18-t1-p<n>` slots.
const AUDIO_SECTIONS = [1, 2, 3, 4] as const

function BookAudioPanel({ bookId }: { bookId: string }) {
  const { t } = useTranslation()
  const [audio, setAudio] = useState<ListeningAudioRow[]>([])
  const [loading, setLoading] = useState(true)
  const [uploadingPart, setUploadingPart] = useState<number | null>(null)
  const [error, setError] = useState<string | null>(null)
  const fileRefs = useRef<Record<number, HTMLInputElement | null>>({})

  function refresh() {
    setLoading(true)
    admin.listListeningAudio()
      .then(all => setAudio(all.filter(a => a.slot.startsWith(`${bookId}-p`))))
      .finally(() => setLoading(false))
  }
  useEffect(refresh, []) // eslint-disable-line

  async function upload(part: number, file: File) {
    setUploadingPart(part)
    setError(null)
    try {
      await admin.uploadListeningAudio(`${bookId}-p${part}`, file)
      refresh()
    } catch (e) {
      setError(e instanceof Error ? e.message : String(e))
    } finally {
      setUploadingPart(null)
    }
  }

  async function remove(slot: string) {
    try {
      await admin.removeListeningAudio(slot)
      refresh()
    } catch (e) {
      setError(e instanceof Error ? e.message : String(e))
    }
  }

  const bySlot = new Map(audio.map(a => [a.slot, a]))

  return (
    <div className="mt-3 border-t border-white/8 pt-3">
      <p className="text-[10px] uppercase tracking-wider text-slate-400 font-semibold mb-2">
        <Headphones aria-hidden className="inline-block align-middle" size="1em" /> {t('dev.cambridge.audioTitle')}
      </p>
      {loading ? (
        <p className="text-[11px] text-slate-500 italic">…</p>
      ) : (
        <div className="grid grid-cols-2 sm:grid-cols-4 gap-2">
          {AUDIO_SECTIONS.map(part => {
            const slot = `${bookId}-p${part}`
            const row = bySlot.get(slot)
            return (
              <div key={part} className="rounded-lg bg-white/[0.02] border border-white/5 p-2 flex flex-col gap-1.5">
                <div className="flex items-center justify-between">
                  <span className="text-[10px] font-bold text-cosmic-sky">{part}-{t('dev.cambridge.section')}</span>
                  {row && (
                    <button onClick={() => remove(slot)} className="text-[9px] text-rose-300 hover:text-rose-400">
                      {t('dev.books.remove')}
                    </button>
                  )}
                </div>
                {row ? (
                  <audio controls preload="metadata" className="w-full h-7" src={row.url} />
                ) : (
                  <>
                    <input ref={el => { fileRefs.current[part] = el }} type="file" accept="audio/mpeg,audio/mp3,audio/*"
                           className="hidden"
                           onChange={e => { const f = e.target.files?.[0]; if (f) upload(part, f) }} />
                    <button onClick={() => fileRefs.current[part]?.click()} disabled={uploadingPart === part}
                            className="text-[10px] px-2 py-1.5 rounded-md border border-dashed border-white/15 text-slate-400 hover:border-cosmic-mint/50 hover:text-cosmic-mint transition disabled:opacity-40">
                      {uploadingPart === part ? '…' : t('dev.cambridge.uploadAudio')}
                    </button>
                  </>
                )}
              </div>
            )
          })}
        </div>
      )}
      {error && <p className="text-[10px] text-rose-300 mt-2">{error}</p>}
    </div>
  )
}

function Stat({ n, l }: { n: number; l: string }) {
  return (
    <div className="rounded-md bg-white/[0.03] border border-white/8 px-2 py-1.5 text-center">
      <p className="text-base font-bold text-white leading-tight">{n}</p>
      <p className="text-[9px] uppercase tracking-wide text-slate-500">{l}</p>
    </div>
  )
}

// ───────────────────────── DTM ─────────────────────────

const DTM_SUBJECTS: DtmSubject[] = ['math', 'english', 'native', 'history']

function DtmTab() {
  const { t } = useTranslation()
  const docs = useDevContent(s => s.dtm)
  const addDtmDocument = useDevContent(s => s.addDtmDocument)
  const removeDtmDocument = useDevContent(s => s.removeDtmDocument)

  const [picked, setPicked] = useState<File | null>(null)
  const [subject, setSubject] = useState<DtmSubject>('math')
  const [title, setTitle] = useState('')
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const fileRef = useRef<HTMLInputElement>(null)

  const ok = !!picked && title.trim().length >= 2 && !busy

  async function upload() {
    if (!picked || !ok) return
    setBusy(true)
    setError(null)
    try {
      const dataUrl = await fileToDataUrl(picked)
      const extraction = await extractPdfText(picked)
      addDtmDocument({
        subject,
        title: title.trim(),
        pdfDataUrl: dataUrl,
        pdfFilename: picked.name,
        pdfSize: picked.size,
        numPages: extraction.numPages,
        rawText: extraction.fullText,
      })
      setPicked(null)
      setTitle('')
      if (fileRef.current) fileRef.current.value = ''
    } catch (e) {
      setError(e instanceof Error ? e.message : String(e))
    } finally {
      setBusy(false)
    }
  }

  return (
    <div className="grid grid-cols-1 lg:grid-cols-[1fr_1.2fr] gap-5 p-1">
      {/* Upload card */}
      <div className="glass-panel p-5 flex flex-col gap-3 h-fit">
        <header>
          <h3 className="text-lg font-bold text-white">{t('dev.dtm.title')}</h3>
          <p className="text-xs text-slate-400 mt-1 leading-relaxed">{t('dev.dtm.sub')}</p>
        </header>

        <Field label={t('dev.lessons.lessonTitle')}>
          <input className="input-glass" value={title}
                 onChange={e => setTitle(e.target.value)}
                 placeholder="DTM 2024 — Algebra past paper" />
        </Field>

        <Field label={t('dev.dtm.subject')}>
          <select className="input-glass" value={subject} onChange={e => setSubject(e.target.value as DtmSubject)}>
            {DTM_SUBJECTS.map(s => (
              <option key={s} value={s} className="bg-slate-900 text-white">{t(`dev.dtm.subjects.${s}`)}</option>
            ))}
          </select>
        </Field>

        <button type="button" onClick={() => fileRef.current?.click()}
                className="rounded-2xl border-2 border-dashed border-white/15 hover:border-cosmic-mint/50 hover:bg-white/[0.03] transition px-4 py-6 text-center mt-1">
          <p className="text-2xl mb-1"><GraduationCap aria-hidden className="inline-block align-middle" size="1em" /></p>
          {picked
            ? <p className="text-sm text-cosmic-mint font-semibold truncate">{picked.name}</p>
            : <p className="text-xs text-slate-400">{t('dev.dtm.drop')}</p>}
          {picked && <p className="text-[10px] text-slate-500 mt-1">{formatBytes(picked.size)}</p>}
        </button>
        <input ref={fileRef} type="file" accept="application/pdf,.pdf"
               className="hidden"
               onChange={e => setPicked(e.target.files?.[0] ?? null)} />

        <button onClick={upload} disabled={!ok}
                className="btn-mint disabled:opacity-40 disabled:cursor-not-allowed">
          {busy ? t('dev.dtm.uploading') : t('dev.dtm.uploadBtn')}
        </button>

        {error && (
          <p className="text-xs text-rose-300 bg-rose-500/10 border border-rose-500/30 rounded-lg p-2">
            {error}
          </p>
        )}
      </div>

      {/* Existing documents, grouped by subject */}
      <div className="glass-panel p-5">
        <h4 className="text-sm font-bold text-white mb-3">
          {t('dev.dtm.uploaded')} ({docs.length})
        </h4>
        {docs.length === 0
          ? <p className="text-xs text-slate-400 italic">{t('dev.dtm.noneYet')}</p>
          : (
            <div className="flex flex-col gap-3 max-h-[600px] overflow-auto pr-1">
              {DTM_SUBJECTS.map(s => {
                const subjectDocs = docs.filter(d => d.subject === s)
                if (subjectDocs.length === 0) return null
                return (
                  <div key={s}>
                    <p className="text-[10px] uppercase tracking-wider text-slate-500 mb-1.5">{t(`dev.dtm.subjects.${s}`)}</p>
                    <div className="flex flex-col gap-2">
                      {subjectDocs.map(d => (
                        <DtmDocCard key={d.id} doc={d} onRemove={() => removeDtmDocument(d.id)} />
                      ))}
                    </div>
                  </div>
                )
              })}
            </div>
          )}
      </div>
    </div>
  )
}

function DtmDocCard({ doc, onRemove }: { doc: DtmDocument; onRemove: () => void }) {
  const { t } = useTranslation()
  return (
    <div className="rounded-xl p-3 bg-white/[0.03] border border-white/8">
      <p className="text-sm font-bold text-white truncate">{doc.title}</p>
      <p className="text-[10px] text-slate-500 mt-1 truncate">{doc.pdfFilename} · {formatBytes(doc.pdfSize)} · {doc.numPages} {t('dev.books.pages')}</p>
      <div className="mt-2 flex items-center justify-between text-[11px]">
        <a href={doc.pdfDataUrl} target="_blank" rel="noopener noreferrer"
           className="px-2.5 py-1 rounded-md border border-white/15 text-slate-200 hover:bg-white/[0.05]">
          PDF <InlineIcon>↗</InlineIcon>
        </a>
        <button onClick={onRemove} className="text-rose-300 hover:text-rose-400 px-2 py-1">
          {t('dev.books.remove')}
        </button>
      </div>
    </div>
  )
}

// ───────────────────────── Lessons ─────────────────────────

const LEVELS: LessonLevel[] = ['beginner', 'elementary', 'intermediate', 'advanced']
const KINDS:  LessonKind[]  = ['video', 'reading', 'speaking', 'writing', 'quiz']

/** "Beg-1", " BEG-01 " → "beg-01"; empty → undefined. */
function normalizeBlockId(raw: string): string | undefined {
  const m = raw.trim().toLowerCase().match(/^([a-z]{3})-?(\d{1,2})$/)
  if (!m) return raw.trim() ? raw.trim().toLowerCase() : undefined
  return `${m[1]}-${m[2].padStart(2, '0')}`
}

function LessonBlockEditor({ lesson, onSaved, onError }: {
  lesson: LessonDetail; onSaved: () => void; onError: (e: string) => void
}) {
  const { t } = useTranslation()
  const [value, setValue] = useState(lesson.blockId ?? '')
  const [saving, setSaving] = useState(false)
  const [order, setOrder] = useState(String(lesson.orderIndex))
  const blockChanged = (normalizeBlockId(value) ?? '') !== (lesson.blockId ?? '')
  const orderChanged = /^\d+$/.test(order) && Number(order) !== lesson.orderIndex
  const changed = blockChanged || orderChanged

  async function save() {
    setSaving(true)
    try {
      if (blockChanged) await admin.setLessonBlock(lesson.id, normalizeBlockId(value) ?? '')
      if (orderChanged) await admin.setLessonOrder(lesson.id, Number(order))
      onSaved()
    } catch (e) {
      onError(e instanceof Error ? e.message : String(e))
    } finally {
      setSaving(false)
    }
  }

  return (
    <div className="flex items-center gap-2 mt-2">
      <span className="text-[10px] text-slate-400 shrink-0">{t('dev.lessons.blockId')}:</span>
      <input className="input-glass !py-1 !text-xs w-24" value={value} placeholder="beg-01"
             onChange={e => setValue(e.target.value)} />
      <label className="flex items-center gap-2 text-[10px] text-slate-400 shrink-0">
        {t('dev.lessons.order')}:
        <input type="number" min={0} className="input-glass !py-1 !text-xs w-20" value={order}
               onChange={e => setOrder(e.target.value)} />
      </label>
      {changed && (
        <button onClick={save} disabled={saving} className="btn-mint !py-1 !px-2.5 text-[11px] disabled:opacity-40">
          {saving ? '…' : t('dev.lessons.blockSave')}
        </button>
      )}
    </div>
  )
}

function LessonsTab() {
  const { t } = useTranslation()

  const [lessons, setLessons] = useState<LessonDetail[]>([])
  const [loading, setLoading] = useState(true)
  const [adding, setAdding] = useState(false)
  const [title, setTitle] = useState('')
  const [level, setLevel] = useState<LessonLevel>('beginner')
  const [kind,  setKind]  = useState<LessonKind>('video')
  const [desc,  setDesc]  = useState('')
  const [body,  setBody]  = useState('')
  const [mediaUrl, setMediaUrl] = useState('')
  const [blockId, setBlockId] = useState('')
  const [track, setTrack] = useState<LessonTrack>('grammar')
  const [skill, setSkill] = useState<IeltsSkill>('reading')
  const [cues, setCues] = useState<TranscriptCue[]>([])
  const [duration, setDuration] = useState<number | ''>('')
  const [publishing, setPublishing] = useState(false)
  const [error, setError] = useState<string | null>(null)

  function refresh() {
    setLoading(true)
    learning.getLessonsList().then(setLessons).finally(() => setLoading(false))
  }
  useEffect(refresh, [])

  async function publish() {
    if (!title.trim() || !body.trim() || isMockMode) return
    setPublishing(true)
    setError(null)
    try {
      await admin.publishLesson({
        title: title.trim(), level, kind,
        description: desc.trim() || undefined,
        body: body.trim(),
        mediaUrl: mediaUrl.trim() || undefined,
        durationMin: typeof duration === 'number' ? duration : undefined,
        cues: cues.length ? cues : undefined,
        blockId: normalizeBlockId(blockId),
        track, skill,
      })
      setTitle(''); setDesc(''); setBody(''); setMediaUrl(''); setDuration(''); setCues([]); setBlockId('')
      setAdding(false)
      refresh()
    } catch (e) {
      setError(e instanceof Error ? e.message : String(e))
    } finally {
      setPublishing(false)
    }
  }

  async function remove(id: string) {
    try {
      await admin.removeLesson(id)
      refresh()
    } catch (e) {
      setError(e instanceof Error ? e.message : String(e))
    }
  }

  return (
    <div className="grid grid-cols-1 lg:grid-cols-[1.1fr_1fr] gap-5 p-1">
      <div className="glass-panel p-5">
        <header className="flex items-center justify-between mb-3">
          <div>
            <h3 className="text-lg font-bold text-white">{t('dev.lessons.title')}</h3>
            <p className="text-xs text-slate-400 mt-1">{t('dev.lessons.sub')}</p>
          </div>
          {!adding && (
            <button onClick={() => setAdding(true)} className="btn-mint text-xs">{t('dev.lessons.addBtn')}</button>
          )}
        </header>

        {isMockMode && (
          <p className="text-xs text-amber-300 bg-amber-500/10 border border-amber-500/30 rounded-lg p-2.5 mb-3">
            {t('dev.lessons.mockNotice')}
          </p>
        )}

        {adding && (
          <div className="rounded-2xl p-4 bg-white/[0.03] border border-cosmic-mint/30 flex flex-col gap-2 mb-4">
            <Field label={t('dev.lessons.lessonTitle')}>
              <input className="input-glass" value={title} onChange={e => setTitle(e.target.value)} />
            </Field>
            <div className="grid grid-cols-3 gap-2">
              <Field label={t('dev.lessons.level')}>
                <select className="input-glass" value={level} onChange={e => setLevel(e.target.value as LessonLevel)}>
                  {LEVELS.map(l => <option key={l} value={l} className="bg-slate-900 text-white">{l}</option>)}
                </select>
              </Field>
              <Field label={t('dev.lessons.kind')}>
                <select className="input-glass" value={kind} onChange={e => setKind(e.target.value as LessonKind)}>
                  {KINDS.map(k => <option key={k} value={k} className="bg-slate-900 text-white">{k}</option>)}
                </select>
              </Field>
              <Field label={t('dev.lessons.duration')}>
                <input type="number" className="input-glass" min={1} max={120}
                       value={duration} onChange={e => setDuration(e.target.value ? Number(e.target.value) : '')} />
              </Field>
            </div>
            <div className="grid grid-cols-2 gap-2">
              <Field label={t('dev.lessons.track')}>
                <select className="input-glass" value={track} onChange={e => setTrack(e.target.value as LessonTrack)}>
                  {LESSON_TRACKS.map(x => <option key={x} value={x} className="bg-slate-900 text-white">{t(`lessonPage.${x}`)}</option>)}
                </select>
              </Field>
              {track === 'ielts' && (
                <Field label={t('dev.lessons.skill')}>
                  <select className="input-glass" value={skill} onChange={e => setSkill(e.target.value as IeltsSkill)}>
                    {IELTS_SKILLS.map(x => <option key={x} value={x} className="bg-slate-900 text-white">{t(`lessonPage.${x}`)}</option>)}
                  </select>
                </Field>
              )}
            </div>
            <Field label={t('dev.lessons.blockId')}>
              <input className="input-glass" value={blockId} onChange={e => setBlockId(e.target.value)}
                     placeholder="beg-01" />
              <p className="text-[10px] text-slate-500 mt-1">{t('dev.lessons.blockIdHint')}</p>
            </Field>
            <Field label={t('dev.lessons.desc')}>
              <input className="input-glass" value={desc} onChange={e => setDesc(e.target.value)} />
            </Field>
            <Field label={t('dev.lessons.bodyLabel')}>
              <textarea rows={5} className="input-glass resize-none" value={body} onChange={e => setBody(e.target.value)} />
            </Field>
            <Field label={t('dev.lessons.mediaUrl')}>
              <input className="input-glass" value={mediaUrl} onChange={e => setMediaUrl(e.target.value)}
                     placeholder="YouTube / Vimeo / mp3 / mp4 URL" />
              <MediaPreview url={mediaUrl} />
            </Field>

            <TranscriptField
              mediaUrl={mediaUrl}
              cues={cues}
              setCues={setCues}
            />
            <div className="flex gap-2 justify-end mt-1">
              <button onClick={() => setAdding(false)} className="btn-ghost px-4 py-2 text-xs">×</button>
              <button onClick={publish} disabled={!title.trim() || !body.trim() || publishing || isMockMode}
                      className="btn-mint text-xs disabled:opacity-40">
                {publishing ? '…' : t('dev.lessons.save')}
              </button>
            </div>
            {error && (
              <p className="text-xs text-rose-300 bg-rose-500/10 border border-rose-500/30 rounded-lg p-2">
                {error}
              </p>
            )}
          </div>
        )}

        {loading ? (
          <p className="text-xs text-slate-400 italic">…</p>
        ) : lessons.length === 0 && !adding
          ? <p className="text-xs text-slate-400 italic">{t('dev.lessons.noneYet')}</p>
          : (
            <div className="flex flex-col gap-2 max-h-[480px] overflow-auto pr-1">
              {lessons.map(l => (
                <div key={l.id} className="rounded-xl p-3 bg-white/[0.03] border border-white/8 group">
                  <div className="flex items-center gap-2 flex-wrap mb-1">
                    <span className="px-2 py-0.5 rounded text-[9px] font-bold bg-cosmic-sky/15 text-cosmic-sky border border-cosmic-sky/30 capitalize">{l.level}</span>
                    <span className="px-2 py-0.5 rounded text-[9px] font-bold bg-white/[0.06] text-slate-300 border border-white/10 capitalize">{l.kind}</span>
                    {l.durationMin && <span className="text-[10px] text-slate-500">{l.durationMin} min</span>}
                    <button onClick={() => remove(l.id)}
                            className="ml-auto text-rose-300 hover:text-rose-400 text-xs opacity-0 group-hover:opacity-100 transition">
                      ×
                    </button>
                  </div>
                  <p className="text-sm font-bold text-white">{l.title}</p>
                  {l.description && <p className="text-[11px] text-slate-300 mt-0.5">{l.description}</p>}
                  <p className="text-[11px] text-slate-400 mt-1 line-clamp-2">{l.body}</p>
                  {l.mediaUrl && <MediaPreview url={l.mediaUrl} compact />}
                  <LessonBlockEditor lesson={l} onSaved={refresh} onError={setError} />
                </div>
              ))}
            </div>
          )}
      </div>

      <div className="glass-panel p-5 h-fit">
        <h4 className="text-sm font-bold text-white mb-2"><BookOpen aria-hidden className="inline-block align-middle" size="1em" /> Quick reference</h4>
        <ul className="text-[11px] text-slate-300 space-y-1.5 leading-relaxed">
          <li>• <b className="text-white">video</b> — paste mediaUrl + transcript in body</li>
          <li>• <b className="text-white">reading</b> — passage text in body, mediaUrl optional</li>
          <li>• <b className="text-white">speaking</b> — cue card / prompts in body</li>
          <li>• <b className="text-white">writing</b> — task description in body</li>
          <li>• <b className="text-white">quiz</b> — questions JSON in body</li>
        </ul>
      </div>
    </div>
  )
}

// ───────────────────────── Stats ─────────────────────────

/** Ochiq daraja testi: boshlagan → tugatgan → ulashgan → ro'yxatdan o'tgan (migratsiya 0045). */
function LevelTestStats() {
  const { t } = useTranslation()
  const [data, setData] = useState<Awaited<ReturnType<typeof levelTestStats.report>> | null>(null)
  const [error, setError] = useState('')
  useEffect(() => { levelTestStats.report().then(setData).catch(e => setError((e as { message?: string }).message ?? String(e))) }, [])
  const levels = data ? Object.entries(data.levels).sort(([a], [b]) => a.localeCompare(b)) : []
  return (
    <div className="glass-panel mb-5 p-5">
      <h3 className="text-lg font-bold text-white">{t('levelTest.dev.title')}</h3>
      {error && <p className="mt-2 break-all text-xs text-amber-300">{error}</p>}
      {data && (
        <>
          <dl className="mt-3 grid grid-cols-2 gap-2 sm:grid-cols-5">
            {(['shared_visit', 'start', 'finish', 'share', 'signup'] as const).map(e => (
              <div key={e} className="rounded-xl border border-white/10 bg-white/[0.03] px-3.5 py-3">
                <dt className="text-xs text-slate-400">{t(`levelTest.dev.${e}`)}</dt>
                <dd className="mt-0.5 text-xl font-bold tabular-nums text-white">{data.events[e] ?? 0}</dd>
              </div>
            ))}
          </dl>
          {levels.length > 0 && <p className="mt-3 text-sm text-slate-300">{t('levelTest.dev.levels')}: {levels.map(([l, n]) => `${l} — ${n}`).join(', ')}</p>}
        </>
      )}
    </div>
  )
}

function StatsTab() {
  const { t } = useTranslation()
  const dtm = useDevContent(s => s.dtm)
  const articles = useUserArticles(s => s.list)
  const [audio, setAudio] = useState<ListeningAudioRow[]>([])
  const [lessons, setLessons] = useState<LessonDetail[]>([])
  const [books, setBooks] = useState<CambridgeBook[]>([])

  useEffect(() => { admin.listListeningAudio().then(setAudio) }, [])
  useEffect(() => { learning.getLessonsList().then(setLessons) }, [])
  useEffect(() => { admin.listCambridgeBooks().then(setBooks) }, [])

  const totalSize = useMemo(
    () => audio.reduce((sum, a) => sum + a.sizeBytes, 0)
        + dtm.reduce((sum, d) => sum + d.pdfSize, 0)
        + books.reduce((sum, b) => sum + b.pdfSize, 0),
    [audio, dtm, books]
  )

  const cambridgeCount = books.filter(b => b.kind === 'cambridge_ielts').length
  const otherBookCount = books.length - cambridgeCount

  return (
    <div className="grid grid-cols-2 lg:grid-cols-7 gap-5 p-1">
      <StatCard label={t('dev.stats.audio')}    value={audio.length}    Icon={Headphones} />
      <StatCard label={t('dev.tabs.cambridge')} value={cambridgeCount}  Icon={BookOpen} />
      <StatCard label={t('dev.tabs.books')}     value={otherBookCount}  Icon={Library} />
      <StatCard label={t('dev.tabs.dtm')}       value={dtm.length}      Icon={GraduationCap} />
      <StatCard label={t('dev.stats.articles')} value={articles.length} Icon={Newspaper} />
      <StatCard label={t('dev.stats.lessons')}  value={lessons.length}  Icon={Clapperboard} />
      <StatCard label={t('dev.stats.sizeUsed')} value={formatBytes(totalSize)} Icon={HardDrive} />
    </div>
  )
}

// ───────────────────────── Retention (14-day pilot) ─────────────────────────

const ROLE_FILTERS: (UserRole | 'all')[] = ['all', 'student', 'adult', 'parent', 'dtm']
const MATURE_DAYS = 14
const RECENT_WINDOW_DAYS = 2 // "still coming back" = active within the last 2 days
const RETENTION_REFRESH_MS = 30_000

const retentionColumns = 'minmax(125px,1fr) minmax(200px,1.4fr) 80px 90px 60px 100px 60px 100px'

function RetentionTab() {
  const { t } = useTranslation()
  const [rows, setRows] = useState<RetentionRow[] | null>(null)
  const [roleFilter, setRoleFilter] = useState<UserRole | 'all'>('all')
  const [loading, setLoading] = useState(false)
  const [onlineOnly, setOnlineOnly] = useState(false)

  // Rol o'zgarganda to'liq yuklash; keyin har 30 soniyada jim yangilash —
  // "Onlayn" holati heartbeat'dan (ping_online, har ~60 s) keladi.
  useEffect(() => {
    let cancelled = false
    const role = roleFilter === 'all' ? undefined : roleFilter
    setLoading(true)
    admin.getRetentionSummary(role)
      .then(r => { if (!cancelled) setRows(r) })
      .finally(() => { if (!cancelled) setLoading(false) })
    const id = window.setInterval(() => {
      if (document.visibilityState !== 'visible') return
      admin.getRetentionSummary(role)
        .then(r => { if (!cancelled) setRows(r) })
        .catch(() => {})
    }, RETENTION_REFRESH_MS)
    return () => { cancelled = true; window.clearInterval(id) }
  }, [roleFilter])

  const onlineCount = useMemo(() => (rows ?? []).filter(r => r.online).length, [rows])
  const visibleRows = useMemo(
    () => (onlineOnly ? (rows ?? []).filter(r => r.online) : rows ?? []),
    [rows, onlineOnly],
  )

  const statusOf = (r: RetentionRow): { label: string; tone: 'online' | 'today' | 'off' } => {
    if (r.online) return { label: t('dev.retention.online'), tone: 'online' }
    if (r.lastSeenAt) {
      const min = Math.floor((Date.now() - new Date(r.lastSeenAt).getTime()) / 60_000)
      if (min < 60) return { label: t('dev.retention.minutesAgo', { n: Math.max(min, 1) }), tone: 'today' }
      if (min < 24 * 60) return { label: t('dev.retention.hoursAgo', { n: Math.floor(min / 60) }), tone: r.activeToday ? 'today' : 'off' }
    }
    return r.activeToday
      ? { label: t('dev.retention.activeToday'), tone: 'today' }
      : { label: t('dev.retention.inactive'), tone: 'off' }
  }

  const { matureCohort, stillActive, retentionPct } = useMemo(() => {
    const mature = (rows ?? []).filter(r => r.daysSinceSignup >= MATURE_DAYS)
    const active = mature.filter(r => {
      if (!r.lastActiveDate) return false
      const days = (Date.now() - new Date(r.lastActiveDate).getTime()) / 86_400_000
      return days <= RECENT_WINDOW_DAYS
    })
    return {
      matureCohort: mature,
      stillActive: active,
      retentionPct: mature.length ? Math.round((active.length / mature.length) * 100) : null,
    }
  }, [rows])

  return (
    <div className="flex flex-col gap-5 p-1">
      <div className="glass-panel p-5">
        <h3 className="text-lg font-bold text-white">{t('dev.retention.title')}</h3>
        <p className="text-xs text-slate-400 mt-1 leading-relaxed">{t('dev.retention.sub')}</p>

        <div className="flex items-center gap-2 flex-wrap mt-3">
          {ROLE_FILTERS.map(r => (
            <button key={r} onClick={() => setRoleFilter(r)}
                    className={cn('px-3 py-1.5 rounded-full text-xs font-bold border transition capitalize',
                      roleFilter === r
                        ? 'bg-cosmic-mint/15 border-cosmic-mint/45 text-cosmic-mint'
                        : 'border-white/10 text-slate-300 hover:bg-white/[0.05]')}>
              {r === 'all' ? t('dev.retention.filterAll') : r}
            </button>
          ))}
          <span className="w-px h-5 bg-white/10 mx-1" aria-hidden />
          <button onClick={() => setOnlineOnly(v => !v)} aria-pressed={onlineOnly}
                  className={cn('flex items-center gap-1.5 px-3 py-1.5 rounded-full text-xs font-bold border transition',
                    onlineOnly
                      ? 'bg-emerald-500/15 border-emerald-400/50 text-emerald-300'
                      : 'border-white/10 text-slate-300 hover:bg-white/[0.05]')}>
            <span className="relative flex h-2 w-2">
              {onlineCount > 0 && <span className="absolute inline-flex h-full w-full rounded-full bg-emerald-400 opacity-60 animate-ping" />}
              <span className={cn('relative inline-flex h-2 w-2 rounded-full', onlineCount > 0 ? 'bg-emerald-400' : 'bg-slate-500')} />
            </span>
            {t('dev.retention.onlineOnly')} · {onlineCount}
          </button>
        </div>

        {isMockMode && (
          <p className="text-xs text-amber-300 bg-amber-500/10 border border-amber-500/30 rounded-lg p-2.5 mt-3">
            {t('dev.retention.mockNotice')}
          </p>
        )}
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-3 gap-5">
        <StatCard label={t('dev.retention.matureCohort')} value={matureCohort.length} Icon={Users} />
        <StatCard label={t('dev.retention.stillActive')} value={stillActive.length} Icon={Repeat} />
        <StatCard label={t('dev.retention.retentionRate')}
                  value={retentionPct === null ? '—' : `${retentionPct}%`} Icon={TrendingUp} />
      </div>

      {matureCohort.length === 0 && !loading && (
        <p className="text-xs text-slate-400 italic px-1">{t('dev.retention.noMatureCohort')}</p>
      )}

      <div className="glass-panel p-5">
        {loading ? (
          <p className="text-xs text-slate-400 italic">…</p>
        ) : !rows || rows.length === 0 ? (
          <p className="text-xs text-slate-400 italic">{t('dev.retention.noUsers')}</p>
        ) : visibleRows.length === 0 ? (
          <p className="text-xs text-slate-400 italic">{t('dev.retention.noOnline')}</p>
        ) : (
          <div className="overflow-x-auto">
            <div className="flex flex-col gap-1.5 max-h-[560px] overflow-y-auto pr-1 min-w-[920px]">
              <div className="grid gap-2 text-[10px] uppercase tracking-wide text-slate-500 px-2 pb-2 border-b border-white/5"
                   style={{ gridTemplateColumns: retentionColumns }}>
                <span>{t('dev.retention.table.name')}</span>
                <span>Email</span>
                <span>{t('dev.retention.table.role')}</span>
                <span>{t('dev.retention.table.signedUp')}</span>
                <span>{t('dev.retention.table.days')}</span>
                <span>{t('dev.retention.table.lastActive')}</span>
                <span>{t('dev.retention.table.streak')}</span>
                <span>{t('dev.retention.table.status')}</span>
              </div>
              {visibleRows.map(r => {
                const st = statusOf(r)
                return (
                <div key={r.userId}
                     className="grid items-center gap-2 px-2 py-2 text-[12px] rounded-lg hover:bg-white/[0.04]"
                     style={{ gridTemplateColumns: retentionColumns }}>
                  <span className="text-white break-words">{r.name}</span>
                  <span className="text-white break-all">{r.email || '—'}</span>
                  <span className="text-slate-300 capitalize">{r.role}</span>
                  <span className="text-slate-400">{new Date(r.signedUpAt).toLocaleDateString()}</span>
                  <span className="text-slate-300 tabular-nums">{r.daysSinceSignup}</span>
                  <span className="text-slate-400">{r.lastActiveDate ? new Date(r.lastActiveDate).toLocaleDateString() : '—'}</span>
                  <span className="text-slate-300 tabular-nums">{r.streak}</span>
                  <span className={cn('flex items-center gap-1.5 text-[10px] px-2 py-0.5 rounded-full border font-bold w-fit whitespace-nowrap',
                    st.tone === 'online'
                      ? 'bg-emerald-500/15 text-emerald-300 border-emerald-400/45'
                      : st.tone === 'today'
                        ? 'bg-cosmic-mint/10 text-cosmic-mint border-cosmic-mint/30'
                        : 'bg-white/[0.04] text-slate-400 border-white/10')}>
                    {st.tone === 'online' && <span className="h-1.5 w-1.5 rounded-full bg-emerald-400" aria-hidden />}
                    {st.label}
                  </span>
                </div>
                )
              })}
            </div>
          </div>
        )}
      </div>

      <PresenceHistory />
    </div>
  )
}

// Kunlik tarix (migratsiya 0026): kim qaysi kuni kirgan — onlayndan chiqib ketganlar ham qoladi.
const TZ = 'Asia/Tashkent'
const historyColumns = 'minmax(125px,1fr) minmax(200px,1.4fr) 80px 70px 70px 70px 110px'
const tashkentDay = (d: Date) => d.toLocaleDateString('en-CA', { timeZone: TZ })   // YYYY-MM-DD
const tashkentTime = (iso: string) =>
  new Date(iso).toLocaleTimeString('en-GB', { timeZone: TZ, hour: '2-digit', minute: '2-digit' })

function PresenceHistory() {
  const { t, i18n } = useTranslation()
  const [days, setDays] = useState<PresenceDaySummary[] | null>(null)
  // null — xato yo'q; aks holda serverning xato matni (migratsiya yo'qmi yoki ruxsat/sessiya muammosi).
  const [failed, setFailed] = useState<string | null>(null)
  const [day, setDay] = useState(() => tashkentDay(new Date()))
  const [rows, setRows] = useState<PresenceDayRow[] | null>(null)
  const today = tashkentDay(new Date())

  // Kunlar ro'yxati va tanlangan kun; bugun tanlangan bo'lsa har 30 s jim yangilanadi.
  useEffect(() => {
    let cancelled = false
    const load = () => Promise.all([admin.getPresenceHistory(14), admin.getPresenceDay(day)])
      .then(([d, r]) => { if (!cancelled) { setDays(d); setRows(r); setFailed(null) } })
      .catch((e: { code?: string; message?: string }) => {
        if (!cancelled) setFailed(`${e?.code ?? ''} ${e?.message ?? String(e)}`.trim())
      })
    setRows(null)
    load()
    const id = window.setInterval(() => {
      if (document.visibilityState === 'visible' && day === tashkentDay(new Date())) load()
    }, RETENTION_REFRESH_MS)
    return () => { cancelled = true; window.clearInterval(id) }
  }, [day])

  const dayLabel = (d: string) => d === today
    ? t('dev.retention.history.today')
    : new Date(`${d}T12:00:00`).toLocaleDateString(i18n.language, { day: 'numeric', month: 'short' })

  return (
    <div className="glass-panel p-5">
      <h3 className="text-lg font-bold text-white">{t('dev.retention.history.title')}</h3>
      <p className="text-xs text-slate-400 mt-1 leading-relaxed">{t('dev.retention.history.sub')}</p>

      {failed ? (
        <p className="text-xs text-amber-300 bg-amber-500/10 border border-amber-500/30 rounded-lg p-2.5 mt-3">
          {/PGRST202|could not find the function|does not exist/i.test(failed)
            ? t('dev.retention.history.notReady')
            : t('dev.retention.history.noAccess')}
          <span className="block mt-1 font-mono text-[11px] text-amber-200/70 break-all">{failed}</span>
        </p>
      ) : (
        <>
          <div className="flex gap-1.5 flex-wrap mt-3">
            {(days ?? []).map(d => (
              <button key={d.day} onClick={() => setDay(d.day)}
                      title={`${t('dev.retention.history.app')} ${d.appUsers} · ${t('dev.retention.history.web')} ${d.webUsers}`}
                      className={cn('px-3 py-1.5 rounded-full text-xs font-bold border transition active:scale-[0.97]',
                        d.day === day
                          ? 'bg-cosmic-mint/15 border-cosmic-mint/45 text-cosmic-mint'
                          : d.users > 0
                            ? 'border-white/15 text-slate-200 hover:bg-white/[0.05]'
                            : 'border-white/5 text-slate-500 hover:bg-white/[0.03]')}>
                {dayLabel(d.day)} · {d.users}
              </button>
            ))}
          </div>

          <div className="mt-4">
            {rows === null ? (
              <p className="text-xs text-slate-400 italic">…</p>
            ) : rows.length === 0 ? (
              <p className="text-xs text-slate-400 italic">{t('dev.retention.history.empty')}</p>
            ) : (
              <div className="overflow-x-auto">
                <div className="flex flex-col gap-1.5 max-h-[480px] overflow-y-auto pr-1 min-w-[820px]">
                  <div className="grid gap-2 text-[10px] uppercase tracking-wide text-slate-500 px-2 pb-2 border-b border-white/5"
                       style={{ gridTemplateColumns: historyColumns }}>
                    <span>{t('dev.retention.table.name')}</span>
                    <span>Email</span>
                    <span>{t('dev.retention.table.role')}</span>
                    <span>{t('dev.retention.history.first')}</span>
                    <span>{t('dev.retention.history.last')}</span>
                    <span>{t('dev.retention.history.minutes')}</span>
                    <span>{t('dev.retention.history.platform')}</span>
                  </div>
                  {rows.map(r => (
                    <div key={r.userId}
                         className="grid items-center gap-2 px-2 py-2 text-[12px] rounded-lg hover:bg-white/[0.04]"
                         style={{ gridTemplateColumns: historyColumns }}>
                      <span className="text-white break-words flex items-center gap-1.5">
                        {r.online && day === today && <span className="h-1.5 w-1.5 rounded-full bg-emerald-400 shrink-0" aria-label={t('dev.retention.online')} />}
                        {r.name}
                      </span>
                      <span className="text-white break-all">{r.email || '—'}</span>
                      <span className="text-slate-300 capitalize">{r.role ?? '—'}</span>
                      <span className="text-slate-300 tabular-nums">{tashkentTime(r.firstSeen)}</span>
                      <span className="text-slate-300 tabular-nums">{tashkentTime(r.lastSeen)}</span>
                      <span className="text-slate-300 tabular-nums">{r.pings > 0 ? `~${r.pings}` : '—'}</span>
                      <span className="flex gap-1 flex-wrap">
                        {r.platforms.length === 0 ? <span className="text-slate-500">—</span> : r.platforms.map(pl => (
                          <span key={pl} className={cn('text-[10px] px-2 py-0.5 rounded-full border font-bold',
                            pl === 'app' ? 'bg-sky-500/10 text-sky-300 border-sky-400/30' : 'bg-violet-500/10 text-violet-300 border-violet-400/30')}>
                            {pl === 'app' ? t('dev.retention.history.app') : t('dev.retention.history.web')}
                          </span>
                        ))}
                      </span>
                    </div>
                  ))}
                </div>
              </div>
            )}
          </div>
        </>
      )}
    </div>
  )
}

// ───────────────────────── helpers ─────────────────────────

function StatCard({ label, value, Icon }: { label: string; value: string | number; Icon: LucideIcon }) {
  return (
    <div className="glass-panel p-5">
      <div className="text-3xl mb-1.5"><Icon size={28} aria-hidden /></div>
      <p className="text-3xl font-extrabold text-white">{value}</p>
      <p className="text-xs text-slate-400 mt-0.5">{label}</p>
    </div>
  )
}

function Field({ label, children }: { label: string; children: React.ReactNode }) {
  return (
    <label className="block">
      <span className="text-[10px] uppercase tracking-wide text-slate-400 font-semibold">{label}</span>
      <div className="mt-1">{children}</div>
    </label>
  )
}

// ─── Timed transcript builder ────────────────────────────────────────────────
// Whisper turns audio into cues with real start/end seconds, which is what lets
// the lesson transcript follow playback. Streaming pages (YouTube/Vimeo) don't
// serve their media at the page URL, so those need the audio uploaded instead —
// the video still plays from YouTube, this is only for the timings.

function fmt(s: number): string {
  const m = Math.floor(s / 60)
  const sec = Math.floor(s % 60)
  return `${m}:${sec.toString().padStart(2, '0')}`
}

function TranscriptField({
  mediaUrl, cues, setCues,
}: {
  mediaUrl: string
  cues: TranscriptCue[]
  setCues: (c: TranscriptCue[]) => void
}) {
  const [busy, setBusy] = useState(false)
  const [err, setErr] = useState<string | null>(null)
  const fileRef = useRef<HTMLInputElement | null>(null)

  const info = detectMedia(mediaUrl)
  const isStream = info.kind === 'youtube' || info.kind === 'vimeo'
  const canUseUrl = !!mediaUrl.trim() && !isStream && info.kind !== 'unknown'

  async function run(source: File | string) {
    setBusy(true); setErr(null)
    try {
      const res = await learning.transcribeLesson(source)
      setCues(res.cues)
    } catch (e) {
      setErr(e instanceof Error ? e.message : String(e))
    } finally {
      setBusy(false)
    }
  }

  return (
    <Field label="Transkript (vaqt bilan)">
      <input
        ref={fileRef}
        type="file"
        accept="audio/*,video/*"
        className="hidden"
        onChange={e => {
          const f = e.target.files?.[0]
          if (f) run(f)
          e.target.value = ''
        }}
      />

      <div className="flex flex-wrap gap-2">
        <button
          type="button"
          onClick={() => fileRef.current?.click()}
          disabled={busy}
          className="btn-ghost text-xs px-3 py-1.5 disabled:opacity-40"
        >
          {busy ? 'Yaratilmoqda…' : 'Audio yuklab yaratish'}
        </button>
        <button
          type="button"
          onClick={() => run(mediaUrl.trim())}
          disabled={busy || !canUseUrl}
          className="btn-ghost text-xs px-3 py-1.5 disabled:opacity-40"
          title={isStream ? 'YouTube/Vimeo havolasidan server audio ololmaydi — faylni yuklang' : undefined}
        >
          URL dan yaratish
        </button>
        {cues.length > 0 && (
          <button
            type="button"
            onClick={() => setCues([])}
            className="btn-ghost text-xs px-3 py-1.5 text-rose-300"
          >
            Tozalash
          </button>
        )}
      </div>

      {isStream && (
        <p className="mt-2 text-[11px] text-amber-300/80">
          YouTube/Vimeo uchun audio faylni alohida yuklang — video baribir o'sha
          yerdan o'ynaydi, bu faqat vaqt belgilari uchun.
        </p>
      )}

      {err && (
        <p className="mt-2 text-[11px] text-rose-300 bg-rose-500/10 border border-rose-500/30 rounded-lg p-2">
          {err}
        </p>
      )}

      {cues.length > 0 && (
        <div className="mt-2 rounded-lg border border-white/10 bg-black/20">
          <div className="px-3 py-1.5 text-[11px] text-slate-400 border-b border-white/10">
            {cues.length} qator · {fmt(cues[cues.length - 1].end)} davomiylik
          </div>
          <div className="max-h-40 overflow-y-auto px-3 py-2 space-y-1">
            {cues.map((c, i) => (
              <div key={i} className="flex gap-2 text-[11px]">
                <span className="flex-none font-mono tabular-nums text-cosmic-mint">{fmt(c.start)}</span>
                <span className="text-slate-300">{c.text}</span>
              </div>
            ))}
          </div>
        </div>
      )}
    </Field>
  )
}

function MediaPreview({ url, compact }: { url: string; compact?: boolean }) {
  if (!url || url.trim().length < 4) return null
  return (
    <div className={cn('mt-2', compact && 'max-w-md')}>
      <MediaPlayer url={url} />
    </div>
  )
}

function fileToDataUrl(file: File): Promise<string> {
  return new Promise((resolve, reject) => {
    const reader = new FileReader()
    reader.onload  = () => resolve(reader.result as string)
    reader.onerror = () => reject(reader.error ?? new Error('read failed'))
    reader.readAsDataURL(file)
  })
}

function downloadText(text: string, filename: string) {
  const url = URL.createObjectURL(new Blob([text], { type: 'text/plain;charset=utf-8' }))
  const a = document.createElement('a')
  a.href = url
  a.download = filename.replace(/[\\/:*?"<>|]+/g, '_')
  a.click()
  setTimeout(() => URL.revokeObjectURL(url), 1000)
}

function formatBytes(b: number): string {
  if (b < 1024)        return `${b} B`
  if (b < 1024 * 1024) return `${(b / 1024).toFixed(1)} KB`
  return `${(b / 1024 / 1024).toFixed(1)} MB`
}

// =============================================================================
// Login manzarasi — kirish sahifasi uchun fasl. "Avtomatik" joriy oyga qarab
// (Yangi yil avtomatik yoqilmaydi); Yangi yilni egasi shu yerdan qo'lda yoqadi.
// Hammaga ta'sir qiladi: site_settings.login_scene (migratsiya 0023).
// =============================================================================
const SCENE_ICONS: Record<LoginScene, LucideIcon> = {
  auto: RefreshCw, spring: Flower2, summer: Sun, autumn: Leaf, winter: Snowflake, 'new-year': TreePine,
}

function SceneIcon({ scene }: { scene: LoginScene }) {
  const Icon = SCENE_ICONS[scene]
  return <Icon size={16} aria-hidden />
}

function LoginSceneTab() {
  const { t } = useTranslation()
  const [current, setCurrent] = useState<LoginScene | null>(null)
  const [busy, setBusy] = useState(false)
  const [msg, setMsg] = useState<{ ok: boolean; text: string } | null>(null)

  useEffect(() => {
    siteSettings.getLoginScene().then(v => setCurrent(isLoginScene(v) ? v : 'auto'))
  }, [])

  const label = (s: LoginScene) =>
    s === 'auto' ? t('ui.season.auto') : s === 'new-year' ? t('ui.season.newYear') : t(`ui.season.${s}`)

  async function pick(scene: LoginScene) {
    setBusy(true); setMsg(null)
    try {
      await siteSettings.setLoginScene(scene)
      localStorage.setItem('lr-login-scene-cache', scene)
      setCurrent(scene)
      setMsg({ ok: true, text: t('dev.scene.saved', { scene: label(scene) }) })
    } catch (e) {
      setMsg({ ok: false, text: `${t('dev.scene.error')} ${(e as Error)?.message ?? ''}` })
    } finally {
      setBusy(false)
    }
  }

  return (
    <div className="glass-panel p-5 space-y-4 max-w-2xl">
      <div>
        <h2 className="text-lg font-bold text-white">{t('dev.scene.title')}</h2>
        <p className="text-sm text-slate-400 mt-1">{t('dev.scene.desc')}</p>
      </div>
      <div className="grid grid-cols-2 sm:grid-cols-3 gap-2">
        {LOGIN_SCENES.map(s => (
          <button key={s} type="button" disabled={busy || current === null} onClick={() => pick(s)}
                  aria-pressed={current === s}
                  className={cn('px-3 py-3 rounded-xl text-sm font-semibold border transition flex items-center gap-2 disabled:opacity-60',
                    current === s
                      ? 'bg-cosmic-mint/15 border-cosmic-mint/50 text-cosmic-mint'
                      : 'border-white/10 text-slate-200 hover:bg-white/[0.05]')}>
            <SceneIcon scene={s} />{label(s)}
          </button>
        ))}
      </div>
      {current && (
        <p className="text-xs text-slate-400">
          {t('dev.scene.now', { scene: label(resolveScene(current)) })}
          {current === 'auto' && ` · ${t('dev.scene.autoNote')}`}
        </p>
      )}
      {msg && <p className={cn('text-sm', msg.ok ? 'text-emerald-300' : 'text-rose-300')}>{msg.text}</p>}
    </div>
  )
}
