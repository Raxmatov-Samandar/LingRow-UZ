import { lazy, Suspense, type ComponentType } from 'react';
import { Routes, Route, Navigate } from 'react-router-dom';
import { ProtectedRoute } from '@/components/layout/ProtectedRoute';
import { canShowPayments } from '@/lib/platform';
import { useAuth } from '@/store/auth';
import { useOnlineHeartbeat } from '@/lib/presence';
import { useSessionWatch } from '@/lib/session';
import { loadPage } from '@/lib/loadPage';
import { useLearningSync } from '@/lib/learningSync';
import { useMemorySync } from '@/lib/memorySync';
import { useCalibrationSync } from '@/lib/calibration';
import { LANGS, testPath, useAdoptLevelTest } from '@/lib/levelTest';
import { PageTitle } from '@/components/layout/PageTitle';
import { getLang } from '@/i18n';
import { PageErrorBoundary } from '@/components/layout/PageErrorBoundary';

// Eager — these sit on the first-paint path. Anyone opening the app lands on one
// of them, so splitting them would only add a round trip before anything shows.
import { Landing }   from '@/pages/Landing';
import { ValleyAuthLayout } from '@/components/login/ValleyAuthLayout';
import { Login }     from '@/pages/Login';
import { Register }  from '@/pages/Register';
import { ForgotPassword } from '@/pages/ForgotPassword';
import { ResetPassword }  from '@/pages/ResetPassword';
import { NotFound }  from '@/pages/NotFound';

/**
 * Everything else loads on demand. Without this, opening the login screen also
 * downloaded the PDF parser, the Dev Panel, the DTM track and the parent
 * dashboard — one 2.1 MB chunk for a page that needs none of it.
 *
 * `lazy` expects a default export, so named ones are unwrapped here.
 */
const named = <K extends string, M extends Record<K, ComponentType>>(
  load: () => Promise<M>,
  key: K,
) => lazy(() => loadPage(load).then((m) => ({ default: m[key] })));

const Onboarding = named(() => import('@/pages/Onboarding'), 'Onboarding');
const Dashboard  = named(() => import('@/pages/Dashboard'), 'Dashboard');
const LearnPage   = named(() => import('@/pages/learn/StagePage'), 'LearnPage');
const TestsPage   = named(() => import('@/pages/learn/StagePage'), 'TestsPage');
const BlockLesson = named(() => import('@/pages/learn/BlockLesson'), 'BlockLesson');
const LevelExam   = named(() => import('@/pages/learn/LevelExam'), 'LevelExam');
const Practice   = named(() => import('@/pages/Practice'), 'Practice');
const Placement   = named(() => import('@/pages/learn/Placement'), 'Placement');
const Lesson     = named(() => import('@/pages/Lesson'), 'Lesson');
const Listening  = named(() => import('@/pages/Listening'), 'Listening');
const Reading    = named(() => import('@/pages/Reading'), 'Reading');
const BlockPractice = named(() => import('@/pages/BlockPractice'), 'BlockPractice');
const Speaking   = named(() => import('@/pages/Speaking'), 'Speaking');
const Writing    = named(() => import('@/pages/Writing'), 'Writing');
const Stats      = named(() => import('@/pages/Stats'), 'Stats');
const Vocabulary  = named(() => import('@/pages/Vocabulary'), 'Vocabulary');
const VocabReview = named(() => import('@/pages/VocabReview'), 'VocabReview');
const MemoryLab   = named(() => import('@/pages/MemoryLab'), 'MemoryLab');
const Idioms      = named(() => import('@/pages/Idioms'), 'Idioms');
const ErrorDNA        = named(() => import('@/pages/ErrorDNA'), 'ErrorDNA');
const ErrorDiagnostic = named(() => import('@/pages/ErrorDiagnostic'), 'ErrorDiagnostic');
const Profile    = named(() => import('@/pages/Profile'), 'Profile');
const AiTutor    = named(() => import('@/pages/AiTutor'), 'AiTutor');
const Library       = named(() => import('@/pages/Library'), 'Library');
const ArticleDetail = named(() => import('@/pages/ArticleDetail'), 'ArticleDetail');
const ArticleEditor = named(() => import('@/pages/ArticleEditor'), 'ArticleEditor');

const ParentDashboard = named(() => import('@/pages/parent/ParentDashboard'), 'ParentDashboard');
const ChildProfile    = named(() => import('@/pages/parent/ChildProfile'), 'ChildProfile');
const Reports         = named(() => import('@/pages/parent/Reports'), 'Reports');
const ParentSettings  = named(() => import('@/pages/parent/ParentSettings'), 'ParentSettings');
const Billing         = named(() => import('@/pages/parent/Billing'), 'Billing');

// The Dev Panel drags in pdfjs-dist; keeping it out of the main chunk is the
// single biggest win here.
const DevPanel = named(() => import('@/pages/dev/DevPanel'), 'DevPanel');
const MobileConceptIOS = lazy(() => loadPage(() => import('@/pages/dev/MobileConceptIOS')));

const LevelTest = named(() => import('@/pages/LevelTest'), 'LevelTest');
const Certificate = named(() => import('@/pages/certificate/Certificate'), 'Certificate');
const CertificatePart = named(() => import('@/pages/certificate/CertificatePart'), 'CertificatePart');
const CertificateMock = named(() => import('@/pages/certificate/CertificateMock'), 'CertificateMock');
const AppPage = named(() => import('@/pages/AppPage'), 'AppPage');
const ReviewPage = named(() => import('@/pages/ReviewPage'), 'ReviewPage');
const PlanPage = named(() => import('@/pages/PlanPage'), 'PlanPage');
const Privacy = named(() => import('@/pages/Legal'), 'Privacy');
const Terms   = named(() => import('@/pages/Legal'), 'Terms');
// Play needs this reachable without the app installed, so it is public.
const DeleteAccount = named(() => import('@/pages/Legal'), 'DeleteAccount');

const DtmHome       = named(() => import('@/pages/dtm/DtmHome'), 'DtmHome');
const DtmMath       = named(() => import('@/pages/dtm/DtmSubjects'), 'DtmMath');
const DtmMathLesson = named(() => import('@/pages/dtm/DtmMathLesson'), 'DtmMathLesson');
const DtmMathLab    = named(() => import('@/pages/dtm/DtmMathLab'), 'DtmMathLab');
const DtmEnglishLesson = named(() => import('@/pages/dtm/DtmEnglishLesson'), 'DtmEnglishLesson');
const DtmNativeLesson = named(() => import('@/pages/dtm/DtmNativeLesson'), 'DtmNativeLesson');
const DtmDaily = named(() => import('@/pages/dtm/DtmDaily'), 'DtmDaily');
const DtmEnglish    = named(() => import('@/pages/dtm/DtmSubjects'), 'DtmEnglish');
const DtmNative     = named(() => import('@/pages/dtm/DtmSubjects'), 'DtmNative');
const DtmHistory    = named(() => import('@/pages/dtm/DtmSubjects'), 'DtmHistory');
const DtmHistoryTest = lazy(() => loadPage(() => import('@/pages/dtm/DtmHistoryTest')));
const DtmHistorySchool = named(() => import('@/pages/dtm/DtmHistorySchool'), 'DtmHistorySchool');
const DtmHistorySchoolTopic = named(() => import('@/pages/dtm/DtmHistorySchool'), 'DtmHistorySchoolTopic');
const DtmMock       = named(() => import('@/pages/dtm/DtmMock'), 'DtmMock');
const DtmMockExam   = named(() => import('@/pages/dtm/DtmMockExam'), 'DtmMockExam');
const DtmPastPapers = named(() => import('@/pages/dtm/DtmPast'), 'DtmPastPapers');
const DtmPastPaper  = named(() => import('@/pages/dtm/DtmPast'), 'DtmPastPaper');
const DtmStats      = named(() => import('@/pages/dtm/DtmStats'), 'DtmStats');

const GlassSignInDemo = lazy(() => loadPage(() => import('@/pages/GlassSignInDemo')));

/**
 * Deliberately plain. A chunk usually arrives in well under a frame on a warm
 * connection, and a spinner that appears and vanishes that fast reads as a
 * flicker — worse than a brief empty panel.
 */
function RouteFallback() {
  return <div className="min-h-[100dvh]" aria-busy="true" aria-live="polite" />;
}

export default function App() {
  useSessionWatch();
  // Dev Panel "onlayn" holati uchun: kirgan foydalanuvchi har daqiqada ping yuboradi.
  useOnlineHeartbeat(useAuth(s => s.user?.id));
  // Natijalar akkauntga yoziladi, boshqa qurilmadan ham to'xtagan joyidan davom etadi.
  useLearningSync();
  useMemorySync();
  useCalibrationSync();
  // Akkauntsiz ishlangan daraja testi natijasi yangi akkauntga o'tadi.
  useAdoptLevelTest(getLang());
  return (
    <PageErrorBoundary>
    <PageTitle />
    <Suspense fallback={<RouteFallback />}>
      <Routes>
        {/* Public */}
        <Route path="/"          element={<Landing />} />
        <Route element={<ValleyAuthLayout />}>
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Register />} />
          <Route path="/forgot-password" element={<ForgotPassword />} />
          <Route path="/reset-password" element={<ResetPassword />} />
        </Route>
        <Route path="/demo/sign-in" element={<GlassSignInDemo />} />
        <Route path="/concept"   element={<MobileConceptIOS />} />
        <Route path="/app"       element={<AppPage />} />
        {LANGS.map(l => <Route key={l} path={`${testPath(l)}/:level?`} element={<LevelTest />} />)}
        <Route path="/milliy-sertifikat" element={<Certificate />} />
        <Route path="/r/:id"     element={<ReviewPage />} />
        <Route path="/legal/privacy" element={<Privacy />} />
        <Route path="/legal/terms"   element={<Terms />} />
        <Route path="/legal/delete-account" element={<DeleteAccount />} />

        {/* Authenticated (any role) */}
        <Route element={<ProtectedRoute />}>
          <Route path="/onboarding" element={<Onboarding />} />
          <Route path="/profile"    element={<Profile />} />
        </Route>

        {/* Student / Adult routes */}
        <Route element={<ProtectedRoute roles={['student', 'adult', 'dtm']} />}>
          <Route path="/home"        element={<Dashboard />} />
          <Route path="/learn"           element={<LearnPage />} />
          <Route path="/learn/:stage"    element={<LearnPage />} />
          <Route path="/learn/:stage/:blockId" element={<BlockLesson />} />
          <Route path="/tests"           element={<TestsPage />} />
          <Route path="/tests/:stage"    element={<TestsPage />} />
          <Route path="/exam/:level"     element={<LevelExam />} />
          <Route path="/placement"       element={<Placement />} />
          <Route path="/practice"        element={<Practice />} />
          <Route path="/milliy-sertifikat/mashq/:variant/:part" element={<CertificatePart />} />
          <Route path="/milliy-sertifikat/sinov/:skill" element={<CertificateMock />} />
          <Route path="/lesson"      element={<Lesson />} />
          <Route path="/lesson/:id"  element={<Lesson />} />
          <Route path="/listening"   element={<Listening />} />
          <Route path="/reading"     element={<Reading />} />
          <Route path="/blocks"      element={<BlockPractice />} />
          <Route path="/blocks/:blockId/:part" element={<BlockPractice />} />
          <Route path="/speaking"    element={<Speaking />} />
          <Route path="/writing"     element={<Writing />} />
          <Route path="/vocabulary"      element={<Vocabulary />} />
          <Route path="/vocabulary/lab"    element={<MemoryLab />} />
          <Route path="/vocabulary/idioms" element={<Idioms />} />
          <Route path="/vocabulary/review" element={<VocabReview />} />
          <Route path="/dna"             element={<ErrorDNA />} />
          <Route path="/dna/diagnostic"  element={<ErrorDiagnostic />} />
          <Route path="/library"          element={<Library />} />
          <Route path="/library/new"      element={<ArticleEditor />} />
          <Route path="/library/edit/:id" element={<ArticleEditor />} />
          <Route path="/library/:id"      element={<ArticleDetail />} />
          <Route path="/stats"       element={<Stats />} />
          <Route path="/tutor"       element={<AiTutor />} />
          {/* Tariff and code entry are web-only, like Billing below. */}
          <Route path="/tarif"       element={canShowPayments() ? <PlanPage /> : <Navigate to="/home" replace />} />
        </Route>

        {/* DTM routes — separate landing for the Uzbekistan university entrance exam track */}
        <Route element={<ProtectedRoute roles={['dtm']} />}>
          <Route path="/dtm/home"        element={<DtmHome />} />
          <Route path="/dtm/daily"       element={<DtmDaily />} />
          <Route path="/dtm/math"        element={<DtmMath />} />
          <Route path="/dtm/math/lab"    element={<DtmMathLab />} />
          <Route path="/dtm/math/:n"     element={<DtmMathLesson />} />
          <Route path="/dtm/english"     element={<DtmEnglish />} />
          <Route path="/dtm/english/:id" element={<DtmEnglishLesson />} />
          <Route path="/dtm/native"      element={<DtmNative />} />
          <Route path="/dtm/native/:id"  element={<DtmNativeLesson />} />
          <Route path="/dtm/history"     element={<DtmHistory />} />
          <Route path="/dtm/history/test" element={<DtmHistoryTest />} />
          <Route path="/dtm/history/school" element={<DtmHistorySchool />} />
          <Route path="/dtm/history/school/:book/:n" element={<DtmHistorySchoolTopic />} />
          <Route path="/dtm/mock"        element={<DtmMock />} />
          <Route path="/dtm/mock/exam"   element={<DtmMockExam />} />
          <Route path="/dtm/past-papers" element={<DtmPastPapers />} />
          <Route path="/dtm/past-papers/:id" element={<DtmPastPaper />} />
          <Route path="/dtm/stats"       element={<DtmStats />} />
        </Route>

        {/* Parent routes */}
        <Route element={<ProtectedRoute roles={['parent']} />}>
          <Route path="/parent"            element={<ParentDashboard />} />
          <Route path="/parent/child/:id"  element={<ChildProfile />} />
          <Route path="/parent/reports"    element={<Reports />} />
          <Route path="/parent/settings"   element={<ParentSettings />} />
          {/* Billing is web-only. Google Play requires digital subscriptions to
              use Play Billing, so the Payme/Click checkout must not be reachable
              inside the native app — not even by typing the URL. */}
          <Route
            path="/parent/billing"
            element={canShowPayments() ? <Billing /> : <Navigate to="/parent" replace />}
          />
        </Route>

        {/* Dev route — gating happens inside DevPanel via isDevUser(email).
            The route is registered for ANY authenticated user so the
            friendly redirect inside DevPanel runs instead of a 404. */}
        <Route element={<ProtectedRoute />}>
          <Route path="/dev" element={<DevPanel />} />
        </Route>

        {/* Convenience redirect */}
        <Route path="/dashboard" element={<Navigate to="/home" replace />} />

        <Route path="*" element={<NotFound />} />
      </Routes>
    </Suspense>
    </PageErrorBoundary>
  );
}
