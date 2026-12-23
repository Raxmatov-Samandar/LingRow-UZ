import { useEffect, useMemo, useRef, useState } from 'react';
import { Link, useNavigate, useParams } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { Play, Pause, ChartNoAxesColumnIncreasing, Check } from 'lucide-react';
import { Cosmos } from '@/components/layout/Cosmos';
import { Topbar } from '@/components/layout/Topbar';
import { AppShell } from '@/components/layout/AppShell';
import { SUBTITLE_CARDS } from '@/data/mock';
import { useActivity } from '@/store/activity';
import { useAuth } from '@/store/auth';
import { IELTS_SKILLS, LESSON_TRACKS, lessonSkill, lessonTrack } from '@/lib/lessonTracks';
import { learning } from '@/lib/api';
import type { IeltsSkill, LessonDetail, LessonTrack } from '@/types';
import { LessonPlayer, type LessonPlayerHandle } from '@/components/lesson/LessonPlayer';
import { SyncedTranscript } from '@/components/lesson/SyncedTranscript';
import { LessonQuiz } from '@/components/lesson/LessonQuiz';
import { findLessonQuiz, loadLessonPractice, type LessonPractice } from '@/lib/lessonQuiz';
import { videoStepId } from '@/lib/path/levels';
import { PathNext } from '@/components/path/parts';
import { useSteps } from '@/store/steps';
import './lesson.css';

interface VocabRow {
  word:   string;
  ipa:    string;
  uz:     string;     // Uzbek translation
  defEn:  string;
  defUz:  string;
  active?: boolean;
}

const VOCAB_ROWS: VocabRow[] = [
  { word: 'Hello',         ipa: '/həˈloʊ/',         uz: 'Salom',
    defEn: 'A common greeting used when meeting someone.',
    defUz: 'Birovni uchratganda aytiladigan oddiy salomlashish so‘zi.',
    active: true },
  { word: 'Hi',            ipa: '/haɪ/',            uz: 'Salom (do‘stona)',
    defEn: 'An informal, friendly greeting.',
    defUz: 'Norasmiy, do‘stona salomlashish.' },
  { word: 'Good morning',  ipa: '/ɡʊd ˈmɔːr.nɪŋ/',  uz: 'Xayrli tong',
    defEn: 'A polite greeting used in the morning.',
    defUz: 'Ertalab aytiladigan muloyim salomlashish.' },
  { word: 'Good afternoon',ipa: '/ɡʊd ˌæf.tɚˈnuːn/',uz: 'Xayrli kun',
    defEn: 'A polite greeting used after midday.',
    defUz: 'Tushdan keyin aytiladigan salomlashish.' },
  { word: 'Good evening',  ipa: '/ɡʊd ˈiːv.nɪŋ/',   uz: 'Xayrli kech',
    defEn: 'A polite greeting used in the evening.',
    defUz: 'Kechqurun aytiladigan salomlashish.' },
  { word: 'How are you?',  ipa: '/haʊ ɑːr juː/',    uz: 'Qalaysiz?',
    defEn: 'A polite question about someone’s wellbeing.',
    defUz: 'Birovning ahvolini so‘rovchi muloyim savol.' },
  { word: "I’m fine",      ipa: '/aɪm faɪn/',       uz: 'Yaxshi',
    defEn: 'A standard reply meaning you feel well.',
    defUz: 'Ahvolingiz yaxshi ekanini bildirish.' },
  { word: 'Nice to meet you', ipa: '/naɪs tuː miːt juː/', uz: 'Tanishganimdan xursandman',
    defEn: 'A polite phrase when meeting someone for the first time.',
    defUz: 'Birinchi marta tanishganda aytiladigan ibora.' },
  { word: 'Welcome',       ipa: '/ˈwel.kəm/',       uz: 'Xush kelibsiz',
    defEn: 'A warm phrase used to receive someone.',
    defUz: 'Mehmonni iliq qabul qilish iborasi.' },
  { word: 'Thank you',     ipa: '/θæŋk juː/',       uz: 'Rahmat',
    defEn: 'An expression of gratitude.',
    defUz: 'Minnatdorchilik bildirish.' },
  { word: "You’re welcome",ipa: '/jɔːr ˈwel.kəm/',  uz: 'Arzimaydi',
    defEn: 'A polite reply to “thank you”.',
    defUz: '"Rahmat"ga muloyim javob.' },
  { word: 'Please',        ipa: '/pliːz/',          uz: 'Iltimos',
    defEn: 'A polite word used in requests.',
    defUz: 'So‘rov yoki iltimosda ishlatiladigan muloyim so‘z.' },
  { word: 'Sorry',         ipa: '/ˈsɒr.i/',         uz: 'Kechirasiz',
    defEn: 'Used to express apology or regret.',
    defUz: 'Uzr so‘rash yoki afsus bildirish.' },
  { word: 'Excuse me',     ipa: '/ɪkˈskjuːz miː/',  uz: 'Kechiring',
    defEn: 'Used to politely get attention or pass by.',
    defUz: 'Diqqat tortish yoki yo‘l so‘rashda muloyim ibora.' },
  { word: 'Yes',           ipa: '/jes/',            uz: 'Ha',
    defEn: 'An affirmative reply.',
    defUz: 'Tasdiqlovchi javob.' },
  { word: 'No',            ipa: '/noʊ/',            uz: 'Yo‘q',
    defEn: 'A negative reply.',
    defUz: 'Inkor javob.' },
  { word: 'Goodbye',       ipa: '/ˌɡʊdˈbaɪ/',       uz: 'Xayr',
    defEn: 'A farewell used when leaving someone.',
    defUz: 'Birovdan ajralayotganda aytiladigan xayrlashish so‘zi.' },
  { word: 'See you later', ipa: '/siː juː ˈleɪ.tɚ/', uz: 'Keyin ko‘rishamiz',
    defEn: 'A casual farewell expecting to meet again.',
    defUz: 'Yana ko‘rishishni nazarda tutgan tasodifiy xayrlashish.' },
  { word: 'Take care',     ipa: '/teɪk keər/',      uz: 'O‘zingizga ehtiyot bo‘ling',
    defEn: 'A friendly farewell wishing wellbeing.',
    defUz: 'Sog‘lik tilab xayrlashish iborasi.' },
  { word: 'Have a nice day',ipa: '/hæv ə naɪs deɪ/', uz: 'Kuningiz xayrli o‘tsin',
    defEn: 'A polite phrase wishing someone a good day.',
    defUz: 'Birovga yaxshi kun tilash uchun ibora.' },
];

// Shown only in mock mode / when the backend has no lessons yet.
const DEMO_LESSONS: LessonDetail[] = [
  { id: 'demo-tobe', title: 'am / is / are', level: 'beginner', kind: 'video', track: 'grammar', blockId: 'beg-01', mediaUrl: 'https://youtu.be/KmWQJBGJRRc', body: '', orderIndex: 0, isPublished: true, createdAt: '' },
  { id: 'demo-greetings', title: 'Greetings in English', level: 'beginner', kind: 'video', track: 'grammar', body: '', orderIndex: 1, isPublished: true, createdAt: '' },
  { id: 'demo-story', title: 'Past tense storytelling', level: 'intermediate', kind: 'video', track: 'grammar', body: '', orderIndex: 2, isPublished: true, createdAt: '' },
  { id: 'demo-listening', title: 'Listening Part 1 — form completion', level: 'intermediate', kind: 'video', track: 'ielts', skill: 'listening', body: '', orderIndex: 3, isPublished: true, createdAt: '' },
  { id: 'demo-speaking', title: 'Speaking Part 2 — cue card', level: 'intermediate', kind: 'video', track: 'ielts', skill: 'speaking', body: '', orderIndex: 4, isPublished: true, createdAt: '' },
  { id: 'demo-reading', title: 'Mock IELTS — full reading', level: 'advanced', kind: 'video', track: 'ielts', skill: 'reading', body: '', orderIndex: 5, isPublished: true, createdAt: '' },
  { id: 'demo-essay', title: 'Argumentative essay', level: 'advanced', kind: 'video', track: 'ielts', skill: 'writing', body: '', orderIndex: 6, isPublished: true, createdAt: '' },
];

const EMPTY_ID = 'empty';

function speak(text: string) {
  if (!('speechSynthesis' in window)) return;
  window.speechSynthesis.cancel();
  const utterance = new SpeechSynthesisUtterance(text);
  utterance.lang = 'en-US'; utterance.rate = .85;
  window.speechSynthesis.speak(utterance);
}

/** Russian translations for the demo vocabulary, keyed by the English word. */
const VOCAB_RU: Record<string, [string, string]> = {
  'Hello':            ['Привет / Здравствуйте', 'Обычное приветствие при встрече.'],
  'Hi':               ['Привет (дружески)', 'Неформальное дружеское приветствие.'],
  'Good morning':     ['Доброе утро', 'Вежливое утреннее приветствие.'],
  'Good afternoon':   ['Добрый день', 'Вежливое приветствие после полудня.'],
  'Good evening':     ['Добрый вечер', 'Вежливое вечернее приветствие.'],
  'How are you?':     ['Как дела?', 'Вежливый вопрос о самочувствии.'],
  'Nice to meet you': ['Приятно познакомиться', 'Говорят при первом знакомстве.'],
  'Welcome':          ['Добро пожаловать', 'Приветствие гостя или нового человека.'],
  'Thank you':        ['Спасибо', 'Выражение благодарности.'],
  'Please':           ['Пожалуйста', 'Вежливое слово в просьбе.'],
  'Sorry':            ['Извините', 'Извинение или сожаление.'],
  'Excuse me':        ['Простите', 'Вежливая фраза, чтобы привлечь внимание или спросить дорогу.'],
  'Yes':              ['Да', 'Согласие или утвердительный ответ.'],
  'No':               ['Нет', 'Несогласие или отрицательный ответ.'],
  'Goodbye':          ['До свидания', 'Слово прощания.'],
  'See you later':    ['Увидимся', 'Непринуждённое прощание с надеждой на встречу.'],
  'Take care':        ['Береги себя', 'Прощание с пожеланием здоровья.'],
  'Have a nice day':  ['Хорошего дня', 'Пожелание хорошего дня.'],
};

export function Lesson() {
  const { id } = useParams<{ id: string }>();
  const { t, i18n } = useTranslation();
  const isRu = i18n.language?.startsWith('ru');
  const demoRows = useMemo(() => isRu
    ? VOCAB_ROWS.map(r => VOCAB_RU[r.word] ? { ...r, uz: VOCAB_RU[r.word][0], defUz: VOCAB_RU[r.word][1] } : r)
    : VOCAB_ROWS, [isRu]);
  const navigate = useNavigate();
  const userLevel = useAuth(s => s.onboarding.level);
  const [track, setTrack] = useState<LessonTrack>('grammar');
  const [skill, setSkill] = useState<IeltsSkill>('reading');
  const [lessons, setLessons] = useState<LessonDetail[]>([]);
  const [loadError, setLoadError] = useState('');
  const [query, setQuery] = useState('');
  const [activeIdx, setActiveIdx] = useState(0);
  const [activeWord, setActiveWord] = useState('');
  const [phase, setPhase] = useState(1);
  const [quizOpen, setQuizOpen] = useState(false);
  const [currentTime, setCurrentTime] = useState(0);
  const [syncable, setSyncable] = useState(true);
  const [playing, setPlaying] = useState(false);
  const [demoPosition, setDemoPosition] = useState(0);
  const playerRef = useRef<LessonPlayerHandle | null>(null);
  const log = useActivity(s => s.log);
  const saveStep = useSteps(s => s.save);
  // Read once: finishing the mini-test must not swap the open lesson for the next one.
  const [doneSteps] = useState(() => useSteps.getState().results);

  useEffect(() => {
    let cancelled = false;
    learning.getLessonsList().then(list => { if (!cancelled) setLessons(list); })
      .catch(() => { if (!cancelled) setLoadError('1'); });
    return () => { cancelled = true; };
  }, []);
  const catalog = lessons.length ? lessons : DEMO_LESSONS;
  // Only the learner's own level (chosen in onboarding), then the chosen section.
  const sectionLessons = useMemo(() => catalog.filter(l => (!userLevel || l.level === userLevel)
    && lessonTrack(l) === track && (track !== 'ielts' || lessonSkill(l) === skill)), [catalog, userLevel, track, skill]);
  const routedLesson = id ? catalog.find(l => l.id === id) : undefined;
  // Without an id the learner continues: the first video of the section not passed yet.
  const activeLesson = useMemo<LessonDetail>(() => routedLesson
    ?? sectionLessons.find(l => l.mediaUrl && !doneSteps[videoStepId(l)]) ?? sectionLessons.find(l => l.mediaUrl) ?? sectionLessons[0]
    ?? { id: EMPTY_ID, title: t('lessonPage.empty'), level: userLevel ?? 'beginner', kind: 'video', body: '', orderIndex: 0, isPublished: true, createdAt: '' },
  [routedLesson, sectionLessons, userLevel, t, doneSteps]);
  const isEmpty = activeLesson.id === EMPTY_ID;
  const stepId = videoStepId(activeLesson);
  const stepResult = useSteps(s => s.results[stepId]);
  const lessonQuiz = useMemo(() => findLessonQuiz(activeLesson), [activeLesson]);
  // The lesson's own words and phrases; lessons without them keep the greetings demo.
  const quizId = lessonQuiz?.id;
  const [practice, setPractice] = useState<{ id: string; data: LessonPractice | null } | null>(null);
  useEffect(() => {
    if (!quizId) return;
    let cancelled = false;
    loadLessonPractice(quizId).catch(() => null).then(data => { if (!cancelled) setPractice({ id: quizId, data }); });
    return () => { cancelled = true; };
  }, [quizId]);
  const own = quizId && practice?.id === quizId ? practice.data : null;
  const vocabRows = useMemo<VocabRow[]>(() => !quizId ? demoRows
    : (own?.words ?? []).map(({ ru, ...w }) => ({ ...w, uz: isRu ? ru : w.uz, defUz: isRu ? '' : w.defUz })), [quizId, own, demoRows, isRu]);
  const cards = useMemo<{ en: string; sub: string }[]>(() => !quizId ? SUBTITLE_CARDS.map(c => ({ en: c.en, sub: c.ipa }))
    : (own?.phrases ?? []).map(p => ({ en: p.en, sub: p.uz })), [quizId, own]);
  const title = activeLesson.title;
  const filteredLessons = sectionLessons.filter(l => l.title.toLowerCase().includes(query.toLowerCase()));

  // Opening /lesson/:id directly selects that lesson's section.
  useEffect(() => {
    if (!routedLesson) return;
    const routedTrack = lessonTrack(routedLesson);
    setTrack(routedTrack);
    if (routedTrack === 'ielts') setSkill(lessonSkill(routedLesson));
  }, [routedLesson]);
  function pickSection(nextTrack: LessonTrack, nextSkill: IeltsSkill = skill) {
    setTrack(nextTrack); setSkill(nextSkill);
    if (id) navigate('/lesson');
  }
  const words = vocabRows.filter(v => `${v.word} ${v.uz} ${v.defEn}`.toLowerCase().includes(query.toLowerCase()));
  const card = cards[activeIdx];

  useEffect(() => {
    window.speechSynthesis?.cancel();
    setActiveIdx(0); setActiveWord(''); setCurrentTime(0); setPlaying(false); setDemoPosition(0); setPhase(1);
    if (!isEmpty) log('lesson_started', { lesson: activeLesson.title });
  }, [activeLesson.id, log]); // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => {
    if (!playing || activeLesson.mediaUrl) return;
    const interval = window.setInterval(() => setDemoPosition(position => Math.min(1, position + .005)), 100);
    return () => window.clearInterval(interval);
  }, [playing, activeLesson.mediaUrl]);
  useEffect(() => {
    if (!playing || activeLesson.mediaUrl) return;
    const index = Math.min(SUBTITLE_CARDS.length - 1, Math.floor(demoPosition * SUBTITLE_CARDS.length));
    setActiveIdx(index);
    if (demoPosition >= 1) { setPlaying(false); setPhase(2); log('lesson_completed', { lesson: title }); }
  }, [demoPosition, playing, activeLesson.mediaUrl, title, log]);
  useEffect(() => () => { window.speechSynthesis?.cancel(); }, []);

  function choose(index: number) {
    setActiveIdx(index); setActiveWord(cards[index].en); setPhase(2);
    speak(cards[index].en);
    if (index === cards.length - 1 && index !== activeIdx) log('lesson_completed', { lesson: title });
  }
  function toggleDemo() {
    if (playing) { setPlaying(false); window.speechSynthesis?.cancel(); return; }
    if (demoPosition >= 1) setDemoPosition(0);
    setPlaying(true); setPhase(1);
    speak(SUBTITLE_CARDS.map(item => item.en).join('. '));
  }

  return <>
    <Cosmos />
    <AppShell><div className="lesson-page lesson-page-sidebar">
    <header className="lesson-header">
      <div className="lesson-topbar"><Topbar searchValue={query} onSearchChange={setQuery} searchPlaceholder={t('ui.lsn.searchPlaceholder')} /></div>
    </header>
    {loadError && <p role="status" className="lesson-load-notice">{t('ui.lesson.loadError')}</p>}
    <main className="lesson-workspace">
      <section className="lesson-main-card lesson-glass" aria-label={t('ui.quiz.playerLabel')}>
        <div className={`lesson-video ${activeLesson.mediaUrl ? 'lesson-video-real' : ''}`}>
          {activeLesson.mediaUrl ? <LessonPlayer ref={playerRef} url={activeLesson.mediaUrl} onTime={setCurrentTime} onSyncableChange={setSyncable} onPlayingChange={setPlaying} />
            : <img className="lesson-video-poster" src="/images/lesson/reading-poster.png" alt={t('ui.quiz.posterAlt')} />}
          {!activeLesson.mediaUrl && <div className="lesson-video-heading"><span>{t('ui.lsn.video')}</span><h1>{title}</h1></div>}
          {isEmpty && <p className="lesson-empty-hint">{t('lessonPage.emptyHint')}</p>}
          {!activeLesson.mediaUrl && !isEmpty && <>
            <button className="lesson-play" onClick={toggleDemo} aria-label={playing ? t('ui.lsn.pauseDemo') : t('ui.lsn.playDemo')}>
              {playing ? <Pause fill="currentColor" size={29} /> : <Play fill="currentColor" size={29} />}
            </button>
            <div className="lesson-demo-controls"><div className="lesson-demo-track"><span style={{width: `${demoPosition ? demoPosition * 100 : 69}%`}} /></div><span>Demo</span></div>
          </>}
        </div>
        {/* A real player shows its own picture edge to edge, so the title goes below it. */}
        {activeLesson.mediaUrl && <h1 className="lesson-video-title">{title}</h1>}
        {lessonQuiz && <button className="lesson-mini-test" onClick={() => { setPhase(4); setQuizOpen(true); }}>
          <span className="lesson-source-icon lesson-source-icon--gamepad" aria-hidden="true" />
          <span><strong>{t('ui.lsn.miniTest')}</strong><small>{t('ui.lsn.miniTestHint', { n: lessonQuiz.questions.length })}</small></span>
        </button>}
        {activeLesson.mediaUrl && !lessonQuiz && !stepResult && <button className="lesson-mini-test" onClick={() => { saveStep(stepId, 1, 1); log('lesson_completed', { lesson: title }); }}>
          <Check aria-hidden="true" size={26} />
          <span><strong>{t('path.markWatched')}</strong><small>{t('path.markWatchedHint')}</small></span>
        </button>}
        {activeLesson.mediaUrl && stepResult && <PathNext stageId={lessonTrack(activeLesson) === 'ielts' ? 'ielts' : activeLesson.level} stepId={stepId} />}
        <div className="lesson-filters">
          <div className="lesson-tabs" role="tablist" aria-label={t('lessonPage.sections')}>
            {LESSON_TRACKS.map(item => <button key={item} role="tab" aria-selected={track === item}
              className={track === item ? 'is-active' : ''} onClick={() => pickSection(item)}>{t(`lessonPage.${item}`)}</button>)}
          </div>
          {track === 'ielts' && <div className="lesson-skills" role="tablist" aria-label={t('lessonPage.skills')}>
            {IELTS_SKILLS.map(item => <button key={item} role="tab" aria-selected={skill === item}
              className={skill === item ? 'is-active' : ''} onClick={() => pickSection('ielts', item)}>{t(`lessonPage.${item}`)}</button>)}
          </div>}
          {userLevel && <span className="lesson-level-chip">{t('lessonPage.yourLevel', { level: t(`onboarding.level.${userLevel}`) })}</span>}
        </div>
        <nav className="lesson-switcher" aria-label={t('ui.lsn.chooseLesson')}>
          {filteredLessons.map((lesson, index) => <Link key={lesson.id} to={`/lesson/${lesson.id}`}
            className={`lesson-switch ${activeLesson.id === lesson.id ? 'is-active' : ''}`} aria-current={activeLesson.id === lesson.id ? 'page' : undefined}>
            <span className={`lesson-source-icon lesson-source-icon--${index === 0 ? 'brain' : lesson.kind === 'writing' ? 'arm' : 'book'}`} aria-hidden="true" />
            <span><strong>{lesson.title}</strong><small>{t(`onboarding.level.${lesson.level}`)}</small></span>
          </Link>)}
          {!filteredLessons.length && <p className="lesson-empty">{t('lessonPage.empty')}</p>}
        </nav>
        {activeLesson.cues?.length ? <div className="lesson-transcript"><SyncedTranscript cues={activeLesson.cues} currentTime={currentTime} syncable={syncable} onSeek={seconds => playerRef.current?.seekTo(seconds)} /></div>
          : card && <section className={`lesson-word-practice ${quizId ? 'lesson-phrase-practice' : ''}`} aria-label={t('ui.quiz.pronLabel')}>
            <span className="lesson-word-count">{String(activeIdx + 1).padStart(2, '0')} / {String(cards.length).padStart(2, '0')}</span>
            <button className="lesson-featured-word" onClick={() => speak(card.en)} aria-label={t('ui.lsn.hear', { w: card.en })}><strong lang="en">{card.en}</strong><em lang={quizId ? 'uz' : undefined}>{card.sub}</em></button>
            <div className="lesson-word-choices">{cards.map((item, index) => <button key={item.en} onClick={() => choose(index)} className={index === activeIdx ? 'is-active' : ''} aria-pressed={index === activeIdx}>
              <strong lang="en">{item.en}</strong><em lang={quizId ? 'uz' : undefined}>{item.sub}</em>
            </button>)}</div>
          </section>}
      </section>
      <aside className="lesson-rail">
        <section className="lesson-vocabulary lesson-glass" aria-labelledby="lesson-vocabulary-title">
          <div className="lesson-vocabulary-heading"><h2 id="lesson-vocabulary-title">{t('ui.lsn.vocabTitle')}</h2><span>{t('ui.lsn.wordsCount', { n: vocabRows.length })}</span></div>
          <div className="lesson-vocabulary-list" tabIndex={0} aria-label={t('ui.lsn.vocabTitle')}>
            {words.map(word => <button key={word.word} className={`lesson-vocab-word ${word.word === activeWord ? 'is-active' : ''}`} onClick={() => { setActiveWord(word.word); setPhase(2); const index = cards.findIndex(item => item.en === word.word); if (index >= 0) setActiveIdx(index); speak(word.word); }}>
              <span className="lesson-vocab-title"><i /><strong lang="en">{word.word}</strong><em>{word.ipa}</em><b lang={isRu && (quizId || VOCAB_RU[word.word]) ? 'ru' : 'uz'}>{word.uz}</b></span>
              <span className="lesson-definition"><small>EN</small><span lang="en">{word.defEn}</span></span>
              {word.defUz && <span className="lesson-definition"><small>{isRu ? 'RU' : 'UZ'}</small><span lang={isRu && VOCAB_RU[word.word] ? 'ru' : 'uz'}>{word.defUz}</span></span>}
            </button>)}
            {!words.length && <p className="lesson-empty">{t('ui.lsn.noWords')}</p>}
          </div>
        </section>
        <section className="lesson-progress lesson-glass" aria-labelledby="lesson-progress-title">
          <h2 id="lesson-progress-title"><ChartNoAxesColumnIncreasing size={26} fill="currentColor" />{t('ui.lsn.progress')}</h2>
          <ol>{[t('ui.lsn.stepIntro'), t('ui.lsn.stepLesson'), t('ui.lsn.stepVocab'), t('ui.lsn.stepReview'), t('ui.lsn.stepQuiz')].map((label, index) => <li key={label} className={index < phase ? 'is-done' : index === phase ? 'is-current' : ''} aria-current={index === phase ? 'step' : undefined}>
            <span className="lesson-step-dot">{index < phase && <Check size={16} strokeWidth={3} />}</span><span>{label}</span>
          </li>)}</ol>
          <div className="lesson-quiz-launch">
            <button onClick={() => { setPhase(4); setQuizOpen(true); }}><span className="lesson-source-icon lesson-source-icon--gamepad" aria-hidden="true" />{t('ui.lsn.playQuiz')}</button>
          </div>
          <p>{t('ui.lsn.earnXp')}</p>
        </section>
      </aside>
    </main>
    <LessonQuiz open={quizOpen} onClose={() => { setQuizOpen(false); setPhase(3); }} vocab={vocabRows} count={8}
      title={lessonQuiz ? title : t('ui.lsn.quizTitle')} questions={lessonQuiz?.questions} rule={lessonQuiz?.rule}
      onResult={lessonQuiz ? (correct, total) => saveStep(stepId, correct, total) : undefined} />
    </div></AppShell>
  </>;
}

