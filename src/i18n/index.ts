// =============================================================================
// LingRow i18n entry — react-i18next setup with EN + UZ + RU.
// Detects saved preference from localStorage; falls back to UZ (primary user
// segment is Uzbek) when nothing is set.
// =============================================================================
import i18n from 'i18next'
import { initReactI18next } from 'react-i18next'
import LanguageDetector from 'i18next-browser-languagedetector'

import { en } from './locales/en'
import { uz } from './locales/uz'
import { ru } from './locales/ru'

export type Lang = 'en' | 'uz' | 'ru'
export const SUPPORTED_LANGS: Lang[] = ['en', 'uz', 'ru']
const STORAGE_KEY = 'lr-lang'

// Russian is opt-in only: many Uzbek users run their phones in Russian, but the
// product default stays Uzbek. So the browser language is consulted for every
// language except ru — Russian appears only after picking it in the switcher.
const detector = new LanguageDetector()
detector.addDetector({
  name: 'navigatorNoRu',
  lookup() {
    const nav = typeof navigator === 'undefined' ? undefined : (navigator.languages?.[0] ?? navigator.language)
    return nav && !nav.toLowerCase().startsWith('ru') ? nav : undefined
  },
})

void i18n
  .use(detector)
  .use(initReactI18next)
  .init({
    resources: {
      en: { translation: en },
      uz: { translation: uz },
      ru: { translation: ru },
    },
    fallbackLng: 'uz',
    supportedLngs: SUPPORTED_LANGS,
    defaultNS: 'translation',
    interpolation: { escapeValue: false }, // React already escapes
    detection: {
      order: ['localStorage', 'navigatorNoRu'],
      lookupLocalStorage: STORAGE_KEY,
      caches: ['localStorage'],
    },
    returnNull: false,
  })

export default i18n

export function setLang(lang: Lang) {
  void i18n.changeLanguage(lang)
  try { localStorage.setItem(STORAGE_KEY, lang) } catch { /* ignore */ }
}

export function getLang(): Lang {
  const l = (i18n.language || 'uz').slice(0, 2) as Lang
  return SUPPORTED_LANGS.includes(l) ? l : 'uz'
}
