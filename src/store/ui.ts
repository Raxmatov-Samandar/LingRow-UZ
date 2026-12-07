import { create } from 'zustand';
import { persist } from 'zustand/middleware';

interface UiState {
  sidebarCollapsed: boolean;
  toggleSidebar: () => void;
  setSidebar: (v: boolean) => void;
  /** Mobile-only: drawer overlay open/closed. Not persisted. */
  mobileNavOpen: boolean;
  toggleMobileNav: () => void;
  setMobileNav: (v: boolean) => void;
  /** Floating Tilmo mascot dismissed with its X. Persisted; restored from Profile. */
  tutorHidden: boolean;
  setTutorHidden: (v: boolean) => void;
}

export const useUi = create<UiState>()(
  persist(
    (set, get) => ({
      sidebarCollapsed: false,
      toggleSidebar: () => set({ sidebarCollapsed: !get().sidebarCollapsed }),
      setSidebar:    (v) => set({ sidebarCollapsed: v }),

      mobileNavOpen: false,
      toggleMobileNav: () => set({ mobileNavOpen: !get().mobileNavOpen }),
      setMobileNav:    (v) => set({ mobileNavOpen: v }),

      tutorHidden: false,
      setTutorHidden: (v) => set({ tutorHidden: v }),
    }),
    {
      name: 'lr-ui',
      partialize: (s) => ({ sidebarCollapsed: s.sidebarCollapsed, tutorHidden: s.tutorHidden }), // don't persist drawer
    }
  )
);
