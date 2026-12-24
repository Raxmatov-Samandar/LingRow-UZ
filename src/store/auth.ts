import { create } from 'zustand';
import { persist } from 'zustand/middleware';
import type { OnboardingState, User, UserRole } from '@/types';
import { auth } from '@/lib/api';

interface AuthState {
  user: User | null;
  onboarding: OnboardingState;
  selectedRole: UserRole | null;
  /** True only between a fresh sign-up and finishing the onboarding questions. */
  needsOnboarding: boolean;
  /** The server ended the session: the page it happened on ('' — before any page opened), else null.
   *  That page stays open so an unfinished test or essay is not lost; the next one is the login page. */
  sessionEndedAt: string | null;

  setRole: (role: UserRole) => void;
  setOnboarding: (patch: Partial<OnboardingState>) => void;
  finishOnboarding: (answers: OnboardingState) => void;
  /** New level (level exam passed, placement test) — saved on the profile too. */
  setLevel: (level: NonNullable<OnboardingState['level']>) => void;
  /** Re-reads the profile answers: the app or another device may have changed the level. */
  refreshOnboarding: () => Promise<void>;
  signIn: (email: string, password: string, role?: UserRole) => Promise<User>;
  signUp: (opts: { name: string; email: string; password: string; role: UserRole; age?: number }) => Promise<User>;
  signOut: () => Promise<void>;
  loseSession: (path: string) => void;
  /** Dev-only: locally override the signed-in user's role to preview another
   *  panel (student / adult / dtm / parent). Client-side only — never touches
   *  the real profile in Supabase. Guarded in the UI by the Dev Panel. */
  previewRole: (role: UserRole) => void;
}

export const useAuth = create<AuthState>()(
  persist(
    (set, get) => ({
      user: null,
      onboarding: {},
      selectedRole: null,
      needsOnboarding: false,
      sessionEndedAt: null,

      setRole: role => set({ selectedRole: role }),
      setOnboarding: patch => set({ onboarding: { ...get().onboarding, ...patch } }),
      finishOnboarding: answers => {
        set({ onboarding: answers, needsOnboarding: false });
        const user = get().user;
        if (user) void auth.saveOnboarding(user.id, answers);
      },

      setLevel: level => {
        const onboarding = { ...get().onboarding, level };
        set({ onboarding });
        const user = get().user;
        if (user) void auth.saveOnboarding(user.id, onboarding);
      },

      async refreshOnboarding() {
        const user = get().user;
        if (!user || get().needsOnboarding) return;
        const before = get().onboarding;
        const saved = await auth.loadOnboarding(user.id).catch(() => null);
        // Skip if the learner changed something (or signed out) while this was loading.
        if (saved && get().user?.id === user.id && get().onboarding === before) set({ onboarding: saved });
      },

      async signIn(email, password, role) {
        const user = await auth.signIn(email, password, role ?? get().selectedRole ?? 'student');
        const saved = await auth.loadOnboarding(user.id).catch(() => null);
        set({ user, needsOnboarding: false, sessionEndedAt: null, ...(saved ? { onboarding: saved } : {}) });
        return user;
      },

      async signUp(opts) {
        const user = await auth.signUp(opts);
        set({ user, onboarding: {}, needsOnboarding: true, sessionEndedAt: null });
        return user;
      },

      async signOut() {
        await auth.signOut();
        set({ user: null, onboarding: {}, selectedRole: null, needsOnboarding: false, sessionEndedAt: null });
      },

      loseSession(path) { if (get().user) set({ sessionEndedAt: path }); },

      previewRole(role) {
        const user = get().user;
        if (!user) return;
        set({ user: { ...user, role } });
      },
    }),
    { name: 'lr-auth' }
  )
);
