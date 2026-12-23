// Eski Tilmo (kalit so'zlar bo'yicha qidiruv): faqat sinov.mjs dagi solishtirish uchun.
// Tilmo's offline brain: keyword intents from `data/tutor/tilmo-bot.json`.
// Used in mock mode and whenever the `ielts-tutor` AI is unreachable, so the
// tutor always answers. The Flutter app ports the same logic
// (lib/data/tilmo_bot.dart) over a copy of the same JSON.
import bank from '@/data/tutor/tilmo-bot.json';

type Lang = 'uz' | 'en' | 'ru';
type Section = 'listening' | 'reading' | 'writing' | 'speaking';

interface Intent {
  id: string;
  short?: boolean;
  section?: string;
  keywords: string[];
  replies: Partial<Record<Lang, string[]>> & { en: string[] };
}

const INTENTS = bank.intents as Intent[];
const turns: Record<string, number> = {};

function normalize(text: string): string {
  const t = text.toLowerCase()
    .replace(/[‘’ʻʼ`´]/g, "'")
    .replace(/ё/g, 'е')
    .replace(/[^\p{L}\p{N}'./ ]+/gu, ' ')
    .replace(/\s+/g, ' ');
  return ` ${t.trim()} `;
}

/** Short keywords ("hi", "idp") must be whole words; longer ones may be part of a word. */
function hasKeyword(text: string, kw: string): boolean {
  return kw.length <= 3 ? text.includes(` ${kw} `) : text.includes(kw);
}

export function detectLang(raw: string): Lang {
  const text = normalize(raw);
  if (bank.uzMarkers.some(m => text.includes(` ${m}`))) return 'uz';
  if (/[Ѐ-ӿ]/.test(raw)) {
    // Uzbek Cyrillic has its own letters (ў қ ғ ҳ) and common words; the rest is Russian.
    if (/[ўқғҳ]/i.test(raw) || bank.uzCyrMarkers.some(m => text.includes(` ${m}`))) return 'uz';
    return 'ru';
  }
  if (bank.enMarkers.some(m => text.includes(` ${m} `))) return 'en';
  const latinWords = text.trim().split(' ').filter(w => /^[a-z']+$/.test(w));
  return latinWords.length >= 2 ? 'en' : 'uz';
}

function pick(id: string, list: string[]): string {
  const i = turns[id] ?? 0;
  turns[id] = i + 1;
  return list[i % list.length];
}

function fill(template: string, values: Record<string, string | number>): string {
  return template.replace(/\{(\w+)\}/g, (_, k: string) => String(values[k] ?? ''));
}

function essayReply(raw: string, words: number, lang: Lang): string {
  const c = bank.essay.checks[lang];
  const blocks = raw.split(/\n\s*\n/).filter(b => b.trim());
  const paras = blocks.length > 1 ? blocks.length : raw.split('\n').filter(l => l.trim()).length;
  const lower = raw.toLowerCase();
  const repeat = bank.essay.overused
    .map(w => ({ w, n: (lower.match(new RegExp(`\\b${w}\\b`, 'g')) ?? []).length }))
    .filter(x => x.n >= 3)
    .map(x => `*${x.w}* ×${x.n}`)
    .join(', ');

  const lines = [
    fill(c.words, { words, wordsVerdict: words >= 250 ? c.wordsOkTask2 : words >= 150 ? c.wordsOkTask1 : c.wordsLow }),
    fill(c.paras, { paras, parasVerdict: paras >= 4 ? c.parasOk : c.parasLow }),
  ];
  if (repeat) lines.push(fill(c.repeat, { repeat }));
  return fill(bank.essay.replies[lang], { checks: lines.join('\n') });
}

/** Reply to the learner's last message without any AI call. */
export function tilmoReply(lastUserMessage: string, section?: Section): string {
  const lang = detectLang(lastUserMessage);
  const words = lastUserMessage.trim().split(/\s+/).filter(Boolean).length;
  if (words >= bank.essay.minWords) return essayReply(lastUserMessage, words, lang);

  const text = normalize(lastUserMessage);
  let best: Intent | undefined;
  let bestScore = 0;
  for (const intent of INTENTS) {
    if (intent.short && text.length > 60) continue;
    const score = intent.keywords.reduce((sum, kw) => sum + (hasKeyword(text, kw) ? kw.length : 0), 0);
    if (score > bestScore) { best = intent; bestScore = score; }
  }
  best ??= section ? INTENTS.find(i => i.section === section) : undefined;
  if (best) return pick(`${best.id}:${lang}`, best.replies[lang] ?? best.replies.en);
  return pick(`fallback:${lang}`, bank.fallback[lang]);
}
