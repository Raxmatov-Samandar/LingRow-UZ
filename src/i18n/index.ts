// =============================================================================
// LingRow i18n entry — react-i18next setup with EN + UZ + RU.
// Uses the preference saved in localStorage; otherwise always starts in UZ.
// The browser language is deliberately ignored: many Uzbek users run their
// browser or phone in English or Russian. EN and RU are picked in the switcher.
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

// Brauzer tarjimasi va ekran o'qigich uchun <html lang> interfeys tiliga mos turadi.
i18n.on('languageChanged', () => { document.documentElement.lang = getLang() })

void i18n
  .use(LanguageDetector)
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
      order: ['localStorage'],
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
