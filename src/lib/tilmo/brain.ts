// Tilmo'ning AI'siz miyasi. Savol → tahlil → bazadan aniq javob: so'z ma'nosi, ikki so'z farqi, shakl, predlog, gap tekshirish,
// qoida (o'qitilgan model mavzuni topadi), mashq va o'quvchining o'z holati. Bilmasa — ochiq aytadi, o'ylab topmaydi.
import bank from '@/data/tutor/tilmo-bot.json'
import { FEE, SESSIONS } from '@/data/multilevel'
import type { LessonLevel } from '@/types'
import { explain, ruleLesson, type Lang } from './explain'
import { checkSentence, type Checked } from './grammar'
import { article, commonWord, compare, distance, irregular, irregularPlural, plural, UNCOUNTABLE, verbIng, verbPast, verbPp, verbS, Words, type Entry } from './words'

export type { Lang } from './explain'
type Section = 'listening' | 'reading' | 'writing' | 'speaking'
interface Pair { t: string[]; uz: string; ru: string; en: string; ex: string[] }
type Phrase = [uz: string, ru: string, en: string, ex: string]
interface Lesson { id: string; level: string; title: string; intro: string; s: [heading: string, text: string, table: string[][], examples: string[][]][]; m: string[][]; q: [q: string, options: string[], answer: number, explain: string][]; en: string; ru: string; web: boolean }
export interface Bilim { pairs: Pair[]; phrases: Record<string, Phrase>; more: Record<string, Phrase>; preps: [string, string, string][]; lessons: Lesson[]; wrong: Record<string, [string, string]> }
export interface Model { dim: number; emb: number; classes: string[]; e: string; es: number; c: string; cs: number; b: number[]; alias: Record<string, string[]>; keys: Record<string, string> }

export interface Quiz { q: string; options: string[]; answer: string; explain: string; lesson?: string }
export interface Action { label: string; send?: string; to?: string; add?: string }
/** Xabar bilan saqlanadi: keyingi "misol ber", "A" kabi qisqa javoblar shunga tayanadi. */
export interface Meta { kind: string; topic?: string; /** Mavzu so'ralgan savol — keyingi misollar shunga mos tanlanadi. */ ask?: string; graded?: { lesson: string; q: string; options: number; ok: boolean }; focus?: string; quiz?: Quiz; actions?: Action[]; sure?: boolean }
export interface Answer extends Meta { text: string }
export interface Turn { role: 'user' | 'assistant'; content: string; meta?: Meta }
export interface Learner { level?: LessonLevel; weak: { lesson: string; title: string; known: number }[]; words: string[]; learned: number; slips: number; /** IELTS prognozi (yetarli javob bo'lsa): "6.0–6.5". */ band?: { reading?: string; listening?: string } }
export interface Ask { text: string; history?: Turn[]; ui?: Lang; section?: Section; learner?: Learner; now?: number }

const LEVEL_NAME: Record<string, string> = { beginner: 'A1', elementary: 'A2', intermediate: 'B1–B2', advanced: 'C1' }
const say = (lang: Lang, uz: string, ru: string, en: string) => (lang === 'uz' ? uz : lang === 'ru' ? ru : en)
const plain = (s: string) => s.toLowerCase().replace(/ё/g, 'е').replace(/[‘’ʻʼ`´']/g, '').replace(/[^0-9a-zа-яўқғҳ /.-]/g, ' ').replace(/\s+/g, ' ').trim()
const has = (s: string, w: string) => ` ${s} `.includes(` ${w} `)
/** Kirillcha o'zbek matni lotinga: ў → o' (belgisiz), қ → q. */
const CYR: Record<string, string> = { а: 'a', б: 'b', в: 'v', г: 'g', д: 'd', е: 'e', ж: 'j', з: 'z', и: 'i', й: 'y', к: 'k', л: 'l', м: 'm', н: 'n', о: 'o', п: 'p', р: 'r', с: 's', т: 't', у: 'u', ф: 'f', х: 'x', ц: 's', ч: 'ch', ш: 'sh', ъ: '', ь: '', э: 'e', ю: 'yu', я: 'ya', ў: 'o', қ: 'q', ғ: 'g', ҳ: 'h' }
const latin = (s: string) => s.replace(/[а-яўқғҳ]/gi, c => CYR[c.toLowerCase()] ?? c)

const UZ_WORDS = new Set("men sen biz siz ular bu shu u va bilan yoki ham lekin uchun nega nima nimani qanday qaysi qachon qancha necha nechta kim qayer togri togrimi xato xatosi bormi bor yoq kerak kerakmi mumkin bolsa boladi boladimi deb degan degani edi ekan iltimos ayt ayting ber bering berib tekshir tekshiring tekshirib ishlat ishlatiladi ishlataman farqi farq gap gapni gapim sozi soz sozini manosi tarjima tarjimasi misol mashq qoida yana yozdim yozdimmi yozaman yozaman dan ga da ni ning mi emas emasmi oldin keyin keyingi oldidan doim shunday haqida togrilab tuzatib tuzat shuni menga menda meni qilib qil shart hozir bugun ertaga kecha faqat juda kop oz bir ikki uch on ol ot at to ish kun yil oy tun".split(' '))
const META_EN = /\b(?:what(?:'s| is| are| does| do)? (?:the )?(?:difference|meaning)|difference between|mean(?:s|ing)?\b|how (?:do|can|should|to) (?:i |you |we )?(?:use|say|make|form|pronounce|spell|write|learn|improve)|when (?:do|should|to) (?:i |we |you )?use|explain|^(?:please )?tell me (?:the|about|what|how|when)|give me (?:a|an|some|the)|past (?:form|tense|participle|simple|perfect|continuous)|plural (?:of|form)|synonym|translate|teach me|rules?\b|what is [a-z]+ (?:tense|clause|verb)|correct my|check (?:my|this)|quiz me|test me|example of|examples of|what should i|what are|what is a|forms? of|when is|who are you|how many words|how much is)/i

/** Turg'un predlogli iboralar: [ot, to'g'ri shakli, o'zbekcha, ruscha]. */
const FIXED: [string, string, string, string][] = [['home', 'at home', 'uyda', 'дома'], ['school', 'at school', 'maktabda', 'в школе'], ['work', 'at work', 'ishda', 'на работе'], ['university', 'at university', 'universitetda', 'в университете'], ['foot', 'on foot', 'piyoda', 'пешком'], ['car', 'by car', 'mashinada', 'на машине'], ['bus', 'by bus', 'avtobusda', 'на автобусе'], ['train', 'by train', 'poyezdda', 'на поезде'], ['taxi', 'by taxi', 'taksida', 'на такси'], ['plane', 'by plane', 'samolyotda', 'на самолёте'], ['holiday', 'on holiday', "ta'tilda", 'в отпуске'], ['tv', 'on TV', 'televizorda', 'по телевизору'], ['phone', 'on the phone', 'telefonda', 'по телефону'], ['internet', 'on the internet', 'internetda', 'в интернете'], ['english', 'in English', 'ingliz tilida', 'на английском'], ['weekend', 'at the weekend', 'dam olish kunlari (AQShda on the weekend)', 'на выходных (в США on the weekend)'], ['hospital', 'in hospital', 'kasalxonada (bemor)', 'в больнице (пациент)'], ['mistake', 'by mistake', 'adashib', 'по ошибке'], ['opinion', 'in my opinion', 'menimcha', 'по-моему'], ['moment', 'at the moment', 'hozir', 'в данный момент'], ['party', 'at a party', 'bazmda', 'на вечеринке'], ['picture', 'in the picture', 'rasmda', 'на картинке'], ['way', 'on the way', "yo'lda", 'по пути'], ['love', 'in love', 'sevib qolgan', 'влюблён']]
const COMMON = new Set('nima qanday qachon qaysi necha nechta qancha kerak uchun bilan haqida menga men mening boladi bolsa ber bering ayt qil qilib qilay the is are what how when who why which do does in on of to a an i my me for and win won что как когда какой какая сколько мне мой в на и для это'.split(' '))
/** Shaxsiy va imtihon savollari: so'zlarning birga kelishi yetarli belgi (modeldan oldin tekshiriladi). */
const CERT = /sertifikat|multilevel|сертификат|certificate/, INTENTS: [id: string, ...RegExp[]][] = [
  ['cert_valid', CERT, /necha yil|amal|muddati|valid|действ|срок/], ['cert_fee', CERT, /narx|necha pul|tolov|turadi|\bcost|price|стоит|цена/], ['cert_score', CERT, /\bball|score|point|балл/],
  ['cert_dates', CERT, /qachon|sana|yozil|royxat|when|\bdate|когда|дат[аы]|регистр/], ['cert_format', CERT, /nechta|qism|tuzil|format|savol|daqiqa|parts|qanday imtihon|\bnima\b|what is|структур|формат|вопрос/],
  ['cert_score', /\b(?:b1|b2|c1)\b/, /\bball|балл|points/],
  ['band_count', /nechta|qancha|how many|сколько/, /togri|topish|topsam|correct|верн|правильн/, /ielts|listening|reading|band|\b[4-9](?:\.5)?\b/],
  ['tfng', /true false|not given|tfng/], ['site_error_dna', /error dna/], ['site_parent', /ota ?-?ona|\bonam|\bdadam|\botam|parent|родител/, /\bkor|natija|\bsee|result|progress|видеть|видят|результат/], ['cefr', /cefr|\b[abc][12]\b/, /ielts/, /\bmos|teng|equal|equiv|соответ|nechchi|necha|band|qancha/],
  ['me_band', /taxmin|bashorat|predict|estimate|предска|прогноз/, /\bband|\bball|score|балл|ielts/],
  ['stuck_band', /toxta|stuck|qotib|osmayapti|oshmayapti|застря|подняться выше|не расте|not improving|cant get past/, /\bband|\bball|score|балл|\d\.5|ielts/],
  ['fluency', /ravon|fluen|беглост/], ['first_answer', /birinchi javob|first answer|первый ответ/], ['part1', /part ?1/, /speaking|examiner|imtihonchi|экзаменатор|shahr|hometown|savol|question|город|вопрос/],
  ['intro', /kirish|\bintro|вступлен|вводн/, /paragraf|namuna|sample|model|yaxshila|improve|\byoz|write|\bband|qism|абзац|образец|улучш/],
  ['essay_help', /bahola|\bgrade|\bmark\b|оцен|\bcheck|tekshir|провер/, /essay|insho|\bess[ea]|эссе/], ['time_management', /\bskim|\bscan|kozdan kechir|koz yugurt|просмотр/],
  ['me_plan', /\breja|\bplan\b|план/, /hafta|week|недел|\b7\b|kunlik|дней|tuzib|build|состав|month|oylik/], ['target', /\bband|\bball|балл/, /\d+ ?(?:oy|month|месяц)|real/],
  ['writing_task2', /task ?2|insho|\besse|essay/, /nechta|necha|qancha|qanday|soz|vaqt|how|structure|tuzil|yoz/], ['writing_task1', /task ?1|grafik|diagramma/, /nechta|necha|qancha|qanday|soz|vaqt|how|structure|tuzil|yoz/],
  ['me_words', /nechta|necha|qancha|how many|сколько/, /\bsoz|word|слов/, /bilaman|organ|yodla|know|learn|знаю|выучил/],
  ['me_weak', /zaif|sust|weakest|qiynal|oqsa|bilmayman|weak|bad at|слаб|не знаю/, /mavzu|joy|tomon|nimani|nimada|nimalar|topic|area|point|where|тем|мест|сторон|что у меня/],
  ['me_level', /darajam|darajadaman|my level|level am i|мой уровень|у меня уровень/],
  ['me_review', /takrorla|unut|esdan chiq|review|repeat|повтор|забы/, /nimani|qaysi|kerak|soz|what|which|words|что|какие/],
  ['me_today', /bugun|bugungi|hozir|\bendi\b|\bkeyin\b|today|\bnow\b|\bnext\b|сегодня|сейчас|дальше/, /nima|qaysi|reja|what|plan|что|чем|план/, /organ|qilay|qilsa|oqiy|oqisam|shugullan|boshla|reja|study|learn|should i|plan|дела|учить|заня|план/],
]
let nGramCache: { E: Int8Array; C: Int8Array } | null = null
const bytes = (b: string) => new Int8Array(Uint8Array.from(atob(b), c => c.charCodeAt(0)).buffer)
const fnv = (s: string) => { let h = 2166136261; for (const c of s) h = Math.imul(h ^ c.codePointAt(0)!, 16777619) >>> 0; return h }

export class Tilmo {
  private W: Words
  private uz = new Map<string, Entry[]>()
  private ru = new Map<string, Entry[]>()
  private byLesson = new Map<string, Lesson>()
  private alias = new Map<string, string>()
  private phraseKeys: string[]
  private keywords = new Map<string, Set<string>>()
  private turns: Record<string, number> = {}
  /** Bitta gapni tekshirish (og'zaki javoblar uchun). */
  check(sentence: string): Checked { return checkSentence(sentence, this.W) }
  isTopic(word: string): boolean { const e = this.W.lookup(word); return e?.pos === 'noun' && (e.en !== word || UNCOUNTABLE.has(word)) }
  constructor(dict: Entry[], private K: Bilim, private M: Model, private ruFor: (en: string) => string | undefined = () => undefined) {
    this.W = new Words(dict)
    const add = (map: Map<string, Entry[]>, text: string | undefined, e: Entry) => text?.split(/[;,/]/).forEach((part, i) => {
      const k = plain(part.replace(/\(.*?\)/g, ''))
      if (!k || k.split(' ').length > 4) return
      const list = map.get(k) ?? []
      list.push({ ...e, rank: (e.rank ?? 7000) + i * 1500 })
      map.set(k, list)
    })
    for (const e of dict) { add(this.uz, e.uz, e); add(this.ru, e.ru ?? ruFor(e.en), e) }
    for (const m of [this.uz, this.ru]) for (const l of m.values()) l.sort((a, b) => a.rank! - b.rank!)
    for (const l of K.lessons) this.byLesson.set(l.id, l)
    for (const [id, list] of Object.entries(M.alias)) for (const a of list) if (!this.alias.has(plain(a))) this.alias.set(plain(a), id)
    this.phraseKeys = Object.keys(K.phrases)
    for (const [id, list] of Object.entries(M.keys)) this.keywords.set(id, new Set(list.split(' ')))
  }

  // ── Til ────────────────────────────────────────────────────────────────────
  detect(raw: string, ui: Lang): Lang {
    const p = ` ${plain(latin(raw))} `
    if (/[ўқғҳ]/i.test(raw)) return 'uz'
    if (/[а-я]/i.test(raw)) return bank.uzCyrMarkers.some(m => ` ${raw.toLowerCase()}`.includes(` ${m}`)) ? 'uz' : 'ru'
    if (p.trim().split(' ').some(w => /^(?:nima|qanday|farqi|togrimi|qachon|qaysi|nega|degani|tarjima|manosi|bilan|yoki|haqida|misol|mashq|kerak|uchun|tekshir|menga|qilay)/.test(w) || (/(?:ning|larni|ladi|laman|dimi|likmi)$/.test(w) && w.length > 6 && !this.W.known(w)))) return 'uz'
    if (bank.uzMarkers.some(m => p.includes(` ${plain(m)}`) && plain(m).length > 3)) return 'uz'
    if (META_EN.test(raw)) return 'en'
    return ui
  }

  // ── O'qitilgan model: savol → mavzu ────────────────────────────────────────
  topic(text: string): { id: string; p: number }[] {
    const { dim, emb, classes, es, cs, b } = this.M
    nGramCache ??= { E: bytes(this.M.e), C: bytes(this.M.c) }
    const { E, C } = nGramCache, words = plain(text).split(' ').slice(0, 24), f = new Set<string>()
    words.forEach((w, i) => { if (!w) return; f.add('=' + w); const p = `<${w}>`; for (let n = 3; n <= 5; n++) for (let k = 0; k + n <= p.length; k++) f.add(p.slice(k, k + n)); if (i) f.add(words[i - 1] + '_' + w) })
    const h = new Float32Array(emb)
    for (const x of f) { const r = (fnv(x) % dim) * emb; for (let d = 0; d < emb; d++) h[d] += E[r + d] * es }
    const s = Math.sqrt(f.size || 1), z = classes.map((_, k) => { let v = b[k]; for (let d = 0; d < emb; d++) v += (h[d] / s) * C[k * emb + d] * cs; return v }), top = Math.max(...z), e = z.map(v => Math.exp(v - top)), sum = e.reduce((a, c) => a + c, 0)
    return classes.map((id, k) => ({ id, p: e[k] / sum })).sort((a, c) => c.p - a.p).slice(0, 4)
  }

  // ── Asosiy yo'l ────────────────────────────────────────────────────────────
  answer({ text: raw, history = [], ui = 'uz', section, learner, now = Date.now() }: Ask): Answer {
    const text = raw.trim(), lang = this.detect(text, ui), p = plain(lang === 'ru' ? text : latin(text)), last = [...history].reverse().find(t => t.role === 'assistant' && t.meta)?.meta
    const quiz = this.checkQuiz(text, last, lang)
    if (quiz) return quiz
    const words = text.split(/\s+/).length
    if (words >= bank.essay.minWords || (words > 45 && !/[а-яўқғҳ]/i.test(text))) return this.essay(text, words, lang)
    const follow = this.followUp(p, last, history, lang, learner)
    if (follow) return follow

    // Buyruq va kontekst: "He have two brother" kabi gapning o'zi yoki "… to'g'rimi?"
    const askCheck = /\b(?:tekshir\w*|togrimi|togri (?:yoz|gap|ayt)\w*|xato(?:si|mi|larim)?\b|tuzat\w*|togrila\w*)|correct|check (?:this|my)|is (?:it|this) (?:right|correct)|провер|исправ|ошибк|правильно/i.test(p + ' ' + text), sentence = this.english(text)
    const found = this.prepositions(text, p, sentence, lang) ?? this.articles(text, p, lang) ?? this.timePreps(text, p, lang)
    if (found) return found
    const whole = !!sentence && sentence.whole && sentence.text.split(' ').length > 2 && !META_EN.test(text)
    if (sentence && (askCheck || whole)) {
      const known = this.K.wrong[sentence.text.toLowerCase().replace(/[‘’ʻʼ`´]/g, "'").replace(/[^a-z' ]/g, '').trim()], c = checkSentence(sentence.text, this.W)
      if (c.fixes.length) return this.corrected(sentence.text, c, lang)
      if (known) return { kind: 'gap', sure: true, text: `${say(lang, 'Tuzatilgani', 'Исправлено', 'Corrected')}: **${known[0]}**\n\n${known[1]}` }
      if (askCheck) return { kind: 'gap', sure: true, text: `✅ **${c.fixed.replace(/^./, x => x.toUpperCase())}**\n\n${say(lang, "Men xato topmadim, gap to'g'ri ko'rinadi. Murakkab gaplarda men sezmagan xato qolishi mumkin.", 'Ошибок я не нашёл, предложение выглядит правильным. В сложных предложениях я могу что-то пропустить.', "I found no mistakes; the sentence looks right. I can miss something in complex sentences.")}` }
    }
    const intent = INTENTS.find(([, ...all]) => all.every(r => r.test(p)))
    if (intent && !(!/^(?:tfng|site_|cert_)/.test(intent[0]) && this.lone(text) && /\b(?:nima degani|manosi|tarjima\w*|farqi)\b/.test(p))) { const a = this.topicAnswer(intent[0], p, lang, history, learner, now); if (a) return a }
    const direct = this.compareWords(text, p, lang) ?? this.forms(text, p, lang) ?? this.sayWord(text, p, lang) ?? this.reverse(text, p, lang) ?? this.meaning(text, p, lang)
    if (direct) return direct

    const picked = this.route(p, section), command = /^(?:please |can you |could you )?(?:build|give|show|help|make|write|predict|grade|improve|explain|teach|tell|create|find|recommend|suggest|check|practi[cs]e)\b|^(?:how|what|why|when|which)\b/i.test(text), best = whole && !command && picked && picked.p < 0.97 ? null : picked
    if (best && best.p >= 0.5) { const a = this.topicAnswer(best.id, p, lang, history, learner, now); if (a) return a }
    // Yolg'iz inglizcha so'z yoki ibora
    const foreign = this.topic(p)[0], only = (foreign.id === 'unknown' && foreign.p > 0.6 && words > 2) || words > 6 ? null : this.meaning(text, p, lang, true)
    if (only) return only
    if (best && best.p >= 0.33) { const a = this.topicAnswer(best.id, p, lang, history, learner, now); if (a) return { ...a, sure: false } }
    if (whole && sentence && !command && !/^(?:who|what|when|where|why|how|which|is|are|do|does|did|can|will)\b/i.test(sentence.text)) return { kind: 'gap', sure: false, text: `✅ ${say(lang, "Gapda xato ko'rmadim.", 'Ошибок в предложении не вижу.', "I don't see a mistake in this sentence.")} ${say(lang, "Boshqa narsa so'ramoqchi bo'lsangiz, o'zbekcha yozing.", 'Если вы спрашивали о другом, напишите по-русски.', 'If you meant something else, ask me in another way.')}` }
    return this.unknown(p, whole && lang === 'uz' && !/[а-я]/i.test(text) ? 'en' : lang)
  }

  private route(p: string, section?: Section) {
    const key = p.replace(/\b(?:nima(?:ni)?|degani|degan|qanday|qachon|ishlatiladi|ishlataman|qoidasi(?:ni)?|haqida|tushuntir(?:ib|ing)?|ber(?:ing)?|ni|ning|mavzusi|qilib|what is|what are|explain|how to use|что такое|объясни|правило|va)\b/g, ' ').replace(/\s+/g, ' ').trim()
    const exact = this.alias.get(key)
    if (exact) return { id: exact, p: 1 }
    // Savol ichidagi grammatik atama ("o'zlashtirma gapda…"): eng uzuni.
    let term = '', id = ''
    for (const [a, k] of this.alias) if (a.length > term.length && a.length >= 5 && (` ${p}`.includes(` ${a}`)) && !/^(?:question|answer|would)$/.test(a)) { term = a; id = k }
    const [a] = this.topic(p)
    if (term && (term.length >= 9 || !a || a.p < 0.75 || a.id === 'unknown' || a.id === id)) return { id, p: 0.9 }
    if (a?.id === 'unknown' && section && a.p < 0.6) return { id: 'section:' + section, p: 0.5 }
    const skill = /\b(listening|reading|writing|speaking)/.exec(p)?.[1]
    if (skill && !/sayt|ilova|site|app\b|сайт|прилож/.test(p) && (!a || a.p < 0.8 || a.id === 'unknown' || (a.id.startsWith('site_') || a.id === 'apology'))) return { id: skill === 'writing' ? 'writing_task2' : skill, p: 0.7 }
    return !a || a.id === 'unknown' || !this.supported(a.id, p) ? null : a
  }
  /** Model topgan mavzuning biror kalit so'zi savolda haqiqatan bormi: begona savolga tasodifiy javob bermaslik uchun. */
  private supported(id: string, p: string): boolean {
    const keys = this.keywords.get(id)
    return !keys || p.split(' ').some(w => w.length > 1 && !COMMON.has(w) && (keys.has(w) || (w.length > 3 && [...keys].some(k => k.length > 3 && (k.startsWith(w.slice(0, 5)) || w.startsWith(k.slice(0, 5)) || distance(w, k, 1) <= 1)))))
  }

  // ── Matndan inglizcha qismini ajratish ─────────────────────────────────────
  private english(text: string): { text: string; whole: boolean } | null {
    const quoted = /["“«]([^"”»]{5,})["”»]/.exec(text)
    let s = quoted ? quoted[1] : text
    const colon = /^[^:]{4,40}:\s*(.+)$/s.exec(s)
    if (!quoted && colon && /[A-Za-z]{2,}/.test(colon[1])) s = colon[1]
    const toks = [...s.matchAll(/[A-Za-zА-Яа-яЎўҚқҒғҲҳЁё‘’ʻʼ`´'-]+|\d+(?::\d+)?/g)].map(m => ({ w: m[0], i: m.index, e: m.index + m[0].length }))
    const isEn = toks.map(({ w }) => { const k = plain(w), a = w.toLowerCase().replace(/[‘’ʻʼ`´]/g, "'"); if (/[а-яўқғҳё]/i.test(w)) return false; if (/^\d/.test(w)) return null; if (/n't$|'(?:m|re|s|ve|ll|d)$/.test(a)) return true; if (/^(?:i|a|an)$/.test(a)) return true; if (UZ_WORDS.has(k)) return /^(?:on|at|to|bir|ish)$/.test(k) && k !== 'bir' && k !== 'ish' ? null : false; if (/(?:ning|ligi|mi|man|san|siz|dan|ni|ga|da|lar)$/.test(k) && !this.W.verb(k) && !this.W.byEn.has(k) && !this.W.singular(k)) return false; return this.W.known(a) || (/^[A-Z]/.test(w) ? null : k.length > 4 && !/(?:ish|moq|gan|di|yapti|adi|roq|lik|cha|day|gich|kor|imiz)$/.test(k) && !!this.W.nearest(k, 1)) })
    let best: [number, number] = [0, -1]
    for (let i = 0; i < toks.length; i++) { if (isEn[i] === false) continue; let j = i; while (j + 1 < toks.length && isEn[j + 1] !== false) j++; let k = j; while (k > i && isEn[k] === null && !/^[A-Z\d]/.test(toks[k].w)) k--; const real = isEn.slice(i, k + 1).filter(x => x).length; if (real >= 2 && k - i > best[1] - best[0]) best = [i, k]; i = j }
    if (best[1] < 0) return null
    const [i, j] = best, tail = /^[.!?]+/.exec(s.slice(toks[j].e))?.[0] ?? ''
    return { text: s.slice(toks[i].i, toks[j].e) + tail, whole: i === 0 && j === toks.length - 1 && s === text }
  }
  /** Savoldagi inglizcha "nishon" so'zlar (grammatik atamalarsiz). */
  private targets(text: string): string[] {
    const META = /^(?:past|present|future|simple|perfect|continuous|participle|form|forms|forma|plural|third|second|first|and|of|the|a|an|is|what|how|to|do|does|i|verb|noun|adjective|word|ing|ed|in|english|for|please|use|with|or|mean|meaning|pronounce|say|you|it|s|es|v|v2|v3|shakl|tense|degree|comparative|superlative|difference|between)$/
    return [...text.matchAll(/[A-Za-z][A-Za-z'-]*/g)].map(m => m[0].toLowerCase()).filter(w => !META.test(w) && !UZ_WORDS.has(plain(w)) && !!this.W.lookup(w) && !(/(?:ning|dan|lar|mi|ni)$/.test(w) && !this.W.byEn.has(w)))
  }

  // ── Ikki so'z farqi ────────────────────────────────────────────────────────
  private compareWords(text: string, p: string, lang: Lang): Answer | null {
    const q = p.replace(/perfekt/g, 'perfect').replace(/prezent/g, 'present').replace(/\bsimpl\b/g, 'simple').replace(/kontinius|continius/g, 'continuous'), asked = /farq|bir xil|difference|differ|разниц|отлич|\bvs\b/.test(q), or = /\b(?:yoki|or|или|vs|va|bilan|and|и)\b/.test(q) || asked
    const bare = q.split(' ').length <= 6 && this.K.pairs.some(x => x.t.filter(t => has(q, plain(t))).length >= 2 && q.split(' ').every(w => x.t.some(t => plain(t).split(' ').includes(w)) || /^(?:a|lot|of|and|va|the)$/.test(w)))
    if (!or && !bare) return null
    const phrases = [...new Set(this.phrasesIn(q))]
    if (phrases.length >= 2 && asked) return { kind: 'farq', focus: phrases[0], sure: true, text: phrases.slice(0, 3).map(k => this.phraseText(k, lang)).join('\n\n') }
    const rawText = ` ${text.toLowerCase().replace(/[‘’ʻʼ`´]/g, "'").replace(/[^a-z' -]/g, ' ').replace(/\s+/g, ' ')} `, lemmas = new Set(q.split(' ').flatMap(w => [w, this.W.verb(w)?.base ?? w, this.W.singular(w) ?? w]))
    if (has(q, 'present perfect') && /\b(?:yesterday|ago|last (?:week|year|night|month))\b/.test(q)) return this.pairAnswer(this.K.pairs.find(x => x.t[0] === 'present perfect' && x.t[1] === 'past simple')!, lang)
    let best: Pair | null = null, score = 0
    for (const pr of this.K.pairs) {
      const hit = pr.t.filter(t => (t.includes("'") || pr.t.some(o => o !== t && plain(o) === t) ? rawText.includes(` ${t} `) : t.includes(' ') ? has(q, t) : lemmas.has(t) && has(q, t) || (lemmas.has(t) && t.length > 3)))
      if (hit.length < 2) continue
      // "will and going to", "in on at": uzunroq mos kelgan juftlik ustun
      const s = hit.join('').length + (hit.length === pr.t.length ? 5 : 0)
      if (s > score) { best = pr; score = s }
    }
    if (best && (asked || best.t.filter(t => has(q, plain(t))).length >= 2) && !(best.t[0] === 'a' && !asked && !/\bqachon|when|когда/.test(q))) return this.pairAnswer(best, lang)
    if (!asked) return null
    const [a, b] = this.targets(text).map(w => this.W.lookup(w)!).filter((e, i, l) => l.findIndex(x => x.en === e.en) === i)
    if (!a || !b) return null
    return { kind: 'farq', focus: a.en, sure: false, text: `${this.entryLine(a, lang)}\n\n${this.entryLine(b, lang)}\n\n${say(lang, "Farqini misollardan solishtiring.", 'Сравните по примерам.', 'Compare them in the examples.')}`, actions: this.wordActions(a.en, lang) }
  }
  private pairAnswer(pr: Pair, lang: Lang): Answer {
    return { kind: 'farq', focus: pr.t.join('|'), sure: true, text: `${pr[lang]}\n\n${pr.ex.map(e => `• *${e}*`).join('\n')}`, actions: [{ label: say(lang, 'Mashq', 'Упражнение', 'Practise'), send: say(lang, 'mashq ber', 'дай упражнение', 'give me an exercise') }] }
  }
  private phrasesIn(q: string): string[] {
    q = q.replace(/\b(?:my|his|her|our|their)\b/g, 'your')
    const s = ` ${q.replace(/\b[a-z]+\b/g, w => this.W.verb(w)?.base ?? w)} `, r = ` ${q} `
    const found = this.phraseKeys.filter(k => { const x = ` ${plain(k).replace(/^(?:an?|the|be) (?=.* )/, '')} `; return r.includes(x) || s.includes(x) })
    return found.filter(k => !found.some(o => o !== k && o.includes(k))).sort((a, b) => b.length - a.length)
  }
  private phraseText(k: string, lang: Lang): string {
    const [uz, ru, en, ex] = this.K.phrases[k] ?? this.K.more[k]
    return `**${k}** — ${say(lang, uz, ru || uz, en || uz)}${lang !== 'en' && en ? `\n_${en}_`.replace(/_/g, '') : ''}${ex ? `\n• *${ex}*` : ''}`
  }

  // ── So'z ma'nosi ───────────────────────────────────────────────────────────
  private entryLine(e: Entry, lang: Lang): string {
    const pos = ({ noun: ['ot', 'сущ.', 'noun'], verb: ["fe'l", 'глагол', 'verb'], adj: ['sifat', 'прил.', 'adjective'], adjective: ['sifat', 'прил.', 'adjective'], adv: ['ravish', 'наречие', 'adverb'], prep: ['predlog', 'предлог', 'preposition'], conj: ["bog'lovchi", 'союз', 'conjunction'], pron: ['olmosh', 'местоимение', 'pronoun'] } as Record<string, string[]>)[e.pos]?.[lang === 'uz' ? 0 : lang === 'ru' ? 1 : 2]
    const ru = e.ru ?? this.ruFor(e.en), main = lang === 'uz' ? e.uz : lang === 'ru' ? ru ?? e.uz : e.defEn ?? e.uz
    return `**${e.en}**${e.ipaUk ? ` ${e.ipaUk}` : ''}${pos ? ` (${pos})` : ''} — ${main}${lang === 'uz' && e.defUz ? `\n${e.defUz}` : lang === 'ru' && e.defEn ? `\n${e.defEn}` : lang === 'en' ? `\n${e.uz}` : ''}${e.exampleEn ? `\n• *${e.exampleEn}*${lang === 'uz' && e.exampleUz ? ` — ${e.exampleUz}` : ''}` : ''}`
  }
  private wordActions(en: string, lang: Lang): Action[] {
    return [{ label: say(lang, 'Takrorlashga qo\'shish', 'Добавить в повторение', 'Add to my words'), add: en }, { label: say(lang, 'Yana misol', 'Ещё пример', 'Another example'), send: say(lang, 'yana misol', 'ещё пример', 'another example') }, { label: say(lang, 'Mashq', 'Упражнение', 'Practise'), send: say(lang, 'mashq ber', 'дай упражнение', 'give me an exercise') }]
  }
  private wordAnswer(typed: string, e: Entry, lang: Lang): Answer {
    const w = typed.toLowerCase(), k = e.en.toLowerCase(), v = this.W.verb(k), extra: string[] = []
    if (w !== k && this.W.singular(w) !== k && !this.W.verb(w)?.forms.size) extra.push(say(lang, `To'g'ri yozilishi: **${e.en}**`, `Правильное написание: **${e.en}**`, `Correct spelling: **${e.en}**`))
    if (v?.base === k && irregular(k)) extra.push(`${say(lang, 'Shakllari', 'Формы', 'Forms')}: ${k} — ${verbPast(k)} — ${verbPp(k)}`)
    else if (this.W.nouns.has(k) && irregularPlural(k)) extra.push(`${say(lang, "Ko'pligi", 'Множественное число', 'Plural')}: ${plural(k)}`)
    if (UNCOUNTABLE.has(k) && e.pos === 'noun') extra.push(say(lang, "Sanalmaydigan ot: a / an va -s qo'yilmaydi.", 'Неисчисляемое: без a / an и -s.', 'Uncountable: no a / an and no plural.'))
    return { kind: "so'z", focus: e.en, sure: true, text: [this.entryLine(e, lang), ...extra].join('\n'), actions: this.wordActions(e.en, lang) }
  }
  private meaning(text: string, p: string, lang: Lang, bare = false): Answer | null {
    const ask = /\b(?:nima|nma|degani|degan|manosi\w*|tarjima\w*|anglatadi|bildiradi|mano|o?zbekcha\w*|ruscha\w*)\b|\bmeans?\b|\bmeaning\b|\btranslat|\bdefine\b|что (?:значит|означает|такое)|перев[оe]д|значени/i.test(p + ' ' + text.toLowerCase())
    if (!ask && !bare && !(/misol|gap tuz|gapda|пример/.test(p) && this.lone(text) && !this.alias.has(plain(this.lone(text)!)))) return null
    const core = text.toLowerCase().replace(/[‘’ʻʼ`´]/g, "'").replace(/["“”«»?!.,()]/g, ' ')
      .replace(/(?:^|\s)(?:so'z(?:i|ini|ining|lar)?|soz(?:i|ini)?|nima(?:ni)?|nma|degani|degan|deganda|ma'nosi(?:ni)?|manosi(?:ni)?|tarjima(?:si|sini)?|qilib|ber(?:ing)?|anglatadi|bildiradi|edi|ekan|idiomasi|iborasi|iboraning|ruscha|o'zbekcha|uzbekcha|inglizcha|menga|iltimos|ayting|ayt|what|does|do|is|the|meaning|of|mean|means|define|translate|tell|me|word|phrase|please|слово|слова|как|переводится|перевод|перевести|что|значит|означает|такое|фраза|значение|фразы|выражение)(?=\s|$)/g, ' ').replace(/(?:^|\s)(?:so'z|soz|of|the)(?=\s|$)/g, ' ').replace(/\s+/g, ' ').trim()
    if (this.alias.has(plain(core)) && !/tarjima|перевод|translat|manosi|mean/.test(p) && !bare) return null
    const single = lang === 'en' ? null : this.lone(text), target = single && !this.W.lookup(core) ? single : core
    if (!target) return null
    const rl: Lang = /\bruscha|rus tilida|по-русски/.test(p) ? 'ru' : lang
    // Grammatik atama bo'lsa ("inversion nima"), dars javobi yaxshiroq — lekin tarjima aniq so'ralsa, lug'at.
    if (this.alias.has(plain(target)) && !/tarjima|перевод|translat|manosi|degani|mean/.test(p) && !bare) return null
    // "by the way", "run out of": yordamchi so'zlar olib tashlanmasdan oldingi matndan ham qidiriladi.
    const [ph] = [...this.phrasesIn(plain(text)), ...this.phrasesIn(plain(target))].sort((a, b) => b.length - a.length)
    if (ph && plain(target).split(' ').length <= ph.split(' ').length + 2) return { kind: 'ibora', focus: ph, sure: true, text: this.phraseText(ph, rl), actions: this.wordActions(ph, lang).slice(1) }
    if (target.split(' ').length > 5) return null
    const more = this.K.more[target]
    if (/[а-я]/i.test(target)) return null
    const e = this.W.lookup(target)
    if (e) return this.wordAnswer(target, e, rl)
    if (more) return { kind: 'ibora', focus: target, sure: true, text: this.phraseText(target, rl) }
    if (!target.includes(' ') && (ask || target.length > 4) && !this.uz.has(plain(target)) && !/(?:ish|moq|gan|yapti|adi|adim|dim|roq|lik|cha)$/.test(target)) { const near = this.W.nearest(target); if (near && (ask || near.en[0].toLowerCase() === target[0])) return this.wordAnswer(target, near, rl) }
    if (ask && /^[a-z'-]{3,}$/.test(target) && !this.uz.has(plain(target)) && commonWord(target)) return { kind: "lug'atda yo'q", sure: true, text: say(lang, `**${target}** — bunday inglizcha so'z bor, lekin u hozircha mening lug'atimda yo'q (${this.W.list.length} ta so'z bor). Uni gap ichida yozsangiz, gapni tekshirib bera olaman.`, `**${target}** — такое слово есть, но его пока нет в моём словаре (в нём ${this.W.list.length} слов).`, `**${target}** is an English word, but it isn't in my dictionary yet (${this.W.list.length} words).`) }
    return null
  }
  /** O'zbekcha yoki ruscha savol ichidagi yagona inglizcha so'z yoki ibora. */
  private lone(text: string): string | null {
    const run: string[][] = [[]]
    for (const m of text.toLowerCase().replace(/[‘’ʻʼ`´]/g, "'").matchAll(/[a-zа-яўқғҳё'-]+/g)) {
      const w = m[0], k = plain(w), en = /^[a-z'-]+$/.test(w) && !UZ_WORDS.has(k) && !this.uz.has(k) && !COMMON.has(k) && !/(?:ning|larni|lar|dan|mi|ni|ladi|gan|moq|ish|man|san|miz|siz|ib|ing|chi|cha|dagi)$/.test(k.length > 5 && !this.W.byEn.has(k) && !this.W.verb(k) ? k : '-') && !!(this.W.lookup(w) || this.W.verb(w))
      if (en) run.at(-1)!.push(w); else if (run.at(-1)!.length) run.push([])
    }
    const found = run.filter(r => r.length)
    return found.length === 1 ? found[0].join(' ') : null
  }
  /** O'zbekcha yoki ruscha so'zning inglizchasi. */
  private reverse(text: string, p: string, lang: Lang): Answer | null {
    const ask = /\b(?:ingliz\w*|ingiliz\w*|inglis\w*)\b|in english|по.?английски|на английск/i.test(p + ' ' + text.toLowerCase())
    if (!ask) return null
    const cyr = /[а-яё]/i.test(text) && lang === 'ru', src = cyr ? plain(text) : p
    const core = src.replace(/(?:^|\s)(?:ingliz\w*|ingiliz\w*|inglis\w*|tilida|tiliga|tilda|qanday|qanaqa|qande|aytiladi|boladi|bolardi|deyiladi|deyishadi|nima|nma|sozi|sozini|sozining|soz|degani|tarjimasi|tarjima|qil|qilib|ber|how|do|you|say|in|english|what|is|как|будет|сказать|по-английски|по|английски|на|английском|английский|слово|перевод|перевести)(?=\s|$)/g, ' ').replace(/(?:^|\s)(?:ingliz\w*|tilida|sozi|say|is|на|слово)(?=\s|$)/g, ' ').replace(/\s+/g, ' ').trim()
    if (!core) return null
    const map = cyr ? this.ru : this.uz, tries = [core, core.replace(/ (?:bolish|bolmoq|qilish|qilmoq|etish|etmoq|odam|narsa)$/, ''), core.replace(/(?:ning|larni|lar|ni|ga|da|dan|i|si)$/, ''), core + 'moq', core.replace(/ish$/, 'moq')]
    const list = tries.map(k => map.get(k)).find(Boolean) ?? this.stem(core, map), phrase = this.phraseKeys.filter(k => (this.K.phrases[k][cyr ? 1 : 0] ?? '').split(/[;,]/).some(x => plain(x.replace(/\(.*?\)|\d\)/g, '')) === core))
    if (!list && !phrase.length) { const e = this.W.lookup(core); return e && /^[a-z]/.test(core) ? this.wordAnswer(core, e, lang) : null }
    const top = (list ?? []).filter((e, i, l) => l.findIndex(x => x.en === e.en) === i).slice(0, 4), main = top[0]
    const lines = [main && this.entryLine(main, lang), phrase.length ? phrase.slice(0, 2).map(k => this.phraseText(k, lang)).join('\n\n') : '', top.length > 1 ? `${say(lang, 'Yana', 'Также', 'Also')}: ${top.slice(1).map(e => `**${e.en}** (${lang === 'ru' ? e.ru ?? e.uz : e.uz})`).join(', ')}` : ''].filter(Boolean)
    return { kind: "so'z", focus: main?.en ?? phrase[0], sure: true, text: lines.join('\n\n'), actions: main && this.wordActions(main.en, lang) }
  }
  /** Tuslangan so'z: charchadim → charchagan (eng uzun umumiy bosh qism). */
  private stem(w: string, map: Map<string, Entry[]>): Entry[] | undefined {
    if (w.length < 5 || w.includes(' ')) return undefined
    let best: Entry[] | undefined, len = Math.max(4, Math.ceil(w.length * 0.6)) - 1, short = 99
    for (const [k, list] of map) {
      if (k.includes(' ') || k[0] !== w[0]) continue
      let i = 0
      while (i < k.length && k[i] === w[i]) i++
      if (i > len || (i === len && k.length < short)) { best = list; len = i; short = k.length }
    }
    return best
  }
  private sayWord(text: string, p: string, lang: Lang): Answer | null {
    if (!/talaffuz|oqiladi|aytiladi|\bpronounc|pronunciation|произн|читается/.test(p) || /ingliz\w*da|tilida|in english/.test(p)) return null
    const t = this.targets(text)
    if (t.length !== 1) return null
    const e = this.W.lookup(t[0])!
    if (!e.ipaUk && !e.ipaUs) return null
    const same = e.ipaUk === e.ipaUs
    return { kind: 'talaffuz', focus: e.en, sure: true, text: `**${e.en}**\n${same ? `${e.ipaUk}` : `🇬🇧 ${e.ipaUk}\n🇺🇸 ${e.ipaUs}`}\n\n${say(lang, "Lug'atda shu so'zni ochib, ovozini eshitishingiz mumkin.", 'В словаре можно послушать это слово.', 'Open the word in the dictionary to hear it.')}`, actions: [{ label: say(lang, "Lug'atda ochish", 'Открыть в словаре', 'Open in the dictionary'), to: '/vocabulary' }] }
  }

  // ── Shakllar ───────────────────────────────────────────────────────────────
  private forms(text: string, p: string, lang: Lang): Answer | null {
    const past = /\bpast\b|otgan zamon|v2\b|2.?(?:-|\s)?(?:chi |nchi )?(?:shakl|forma)|ikkinchi (?:shakl|forma)|second|прошедш|вторая форма/.test(p), pp = /participle|v3\b|3.?(?:-|\s)?(?:chi |nchi )?(?:shakl|forma)|uchinchi (?:shakl|forma)|third|третья форма/.test(p)
    const pl = /kopli[gk]|plural|множествен/.test(p), cmp = /qiyosiy|orttirma|daraja(?:lari|si)|comparative|superlative|сравнит|превосход|степен/.test(p), ing = /\bing\b/.test(p), count = /sanal|countable|исчисл/.test(p), third = /\bhe she it\b|\bs qoshi/.test(p), one = /birlig|singular|единственн/.test(p), more = /\bmore\b|\bmost\b/.test(p) && /yoki|\bor\b|или|\bmi\b/.test(p), three = /\bfel\w*|verb|глагол|shakl|forma|форм/.test(p)
    if (one) { const s = this.targets(text).map(w => [w, this.W.singular(w)] as const).find(([, s]) => s); if (s) return { kind: 'shakl', focus: s[1]!, sure: true, text: `**${s[1]}** → **${s[0]}**\n${say(lang, 'Birligi', 'Единственное число', 'Singular')}: ${article(s[1]!)} ${s[1]}`, actions: this.wordActions(s[1]!, lang) } }
    if (!(past || pp || pl || cmp || ing || count || third || more || three || /dan keyin/.test(p)) && !this.sameVerb(text)) return null
    const t = this.targets(text).filter(w => !/^(?:degree|count|countable|uncountable)$/.test(w))
    if (!t.length) return null
    const w = t[0], v = this.W.verb(w), e = this.W.lookup(w)!, base = (pl || count) ? this.W.singular(w) ?? w : cmp ? e.en.toLowerCase() : v?.base ?? w
    const out = (body: string, focus = base): Answer => ({ kind: 'shakl', focus, sure: true, text: body, actions: this.wordActions(focus, lang) })
    if (count || pl) {
      if (!this.W.nouns.has(base)) return pl || count ? null : null
      if (UNCOUNTABLE.has(base)) return out(`**${base}** — ${say(lang, `sanalmaydigan ot: ko'pligi yo'q, a / an ham qo'yilmaydi. ${base}s xato.\nMiqdor uchun: *some ${base}*, *a lot of ${base}*${/^(?:advice|information|news|furniture|luggage|bread|homework)$/.test(base) ? `, *a piece of ${base}*` : ''}.`, `неисчисляемое: множественного числа нет, a / an не ставится. ${base}s — ошибка.\nКоличество: *some ${base}*, *a lot of ${base}*.`, `uncountable: it has no plural and takes no a / an. ${base}s is wrong.\nFor quantity: *some ${base}*, *a lot of ${base}*.`)}`)
      return out(`**${base}** → **${plural(base)}**${irregularPlural(base) ? `\n${say(lang, "Bu ot qoidadan tashqari o'zgaradi, -s qo'shilmaydi.", 'Исключение: -s не добавляется.', 'Irregular: no -s.')}` : `\n${say(lang, `Sanaladigan ot: a ${base}, two ${plural(base)}.`, `Исчисляемое: two ${plural(base)}.`, `Countable: two ${plural(base)}.`)}`.replace(/\ba (?=[aeiou])/, 'an ')}`)
    }
    const family = t.length > 1 && !!v && irregular(v.base) && t.slice(0, 3).every(x => this.W.verb(x)?.base === v.base)
    if (three && !family && !(past || pp || cmp || ing || third || more) && !(v && irregular(v.base) && t.length >= 1 && (t.length > 1 || /shakl|forma|форм|forms/.test(p)))) return null
    if (cmp || more) { if (!this.W.adjs.has(base) && !this.W.advs.has(base)) return null; const [c, s] = compare(base); return out(`**${base}** → **${c}** → **${s.startsWith('the ') ? s : 'the ' + s}**\n• *${say('en', '', '', `This one is ${c.split('/')[0]} than that one.`)}*`) }
    if (!v) return null
    if (ing && !past && !pp) return out(`**${v.base}** → **${verbIng(v.base)}**${verbIng(v.base).length > v.base.length + 3 ? `\n${say(lang, "Bitta qisqa unlidan keyin bitta undosh bo'lsa, undosh ikkilanadi.", 'После одной краткой гласной согласная удваивается.', 'One short vowel + one consonant: double the consonant.')}` : /e$/.test(v.base) && !/ee$/.test(v.base) ? `\n${say(lang, "Oxiridagi o'qilmaydigan e tushib qoladi.", 'Немая e на конце выпадает.', 'The silent e is dropped.')}` : ''}`)
    if (third) return out(`he / she / it **${verbS(v.base)}**`)
    return out(`**${v.base} — ${verbPast(v.base)} — ${verbPp(v.base)}**\n• ${say(lang, "2-shakl (past simple)", 'вторая форма (past simple)', 'past simple')}: *I ${verbPast(v.base).split('/')[0]} yesterday.*\n• ${say(lang, '3-shakl (V3)', 'третья форма (V3)', 'past participle')}: *I have ${verbPp(v.base).split('/')[0]}.*\n${irregular(v.base) ? say(lang, "Bu noto'g'ri fe'l, yodlab olish kerak.", 'Это неправильный глагол.', 'This verb is irregular.') : say(lang, "Bu to'g'ri fe'l: -ed qo'shiladi.", 'Это правильный глагол: + -ed.', 'This verb is regular: add -ed.')}`.replace(/\*I ([a-z]+) yesterday\.\*/, (_m, x) => `*${this.example(v.base, x) ?? `I ${x} … yesterday.`}*`).replace(/\*I have ([a-z]+)\.\*/, (_m, x) => `*I have ${x} …*`))
  }
  /** "write wrote written" — bitta fe'lning shakllari ketma-ket yozilgan. */
  private sameVerb(text: string): boolean {
    const b = this.targets(text).slice(0, 3).map(w => this.W.verb(w)?.base)
    return b.length > 1 && !!b[0] && b.every(x => x === b[0]) && irregular(b[0])
  }
  private example(base: string, form: string): string | undefined {
    for (const l of this.K.lessons) for (const s of l.s) for (const e of s[3]) if (new RegExp(`\\b${form}\\b`, 'i').test(e[0]) && e[0].length < 70 && base !== form) return e[0]
    return undefined
  }

  // ── Predlog, artikl, vaqt ──────────────────────────────────────────────────
  private prepositions(text: string, p: string, sentence: { text: string } | null, lang: Lang): Answer | null {
    const preps = /\b(?:in|on|at|of|to|for|with|from|about|by)\b/, ws = p.split(' '), hit = this.K.preps.filter(([w]) => ws.some(x => x === w || this.W.verb(x)?.base === w))
    if (!hit.length) return null
    const ask = /predlog|preposition|предлог/.test(p) || (/dan keyin|после/.test(p) && preps.test(p)), or = /\b(?:yoki|or|или)\b|\bmi\b.*\bmi\b|keladimi/.test(p) && preps.test(p), short = !!sentence && sentence.text.split(' ').length <= 3 && preps.test(sentence.text.toLowerCase()) && /togri|xato|correct|правильно/.test(p) || (!!sentence && sentence.text.split(' ').length === 2 && /togri|xato/.test(p))
    if (!(ask || or || short)) return null
    // "arrive at / in", "discuss" — predlogsiz ham shu jadvalda.
    const typed = ws.filter(w => preps.test(w)), [w] = hit.map(h => h[0]), all = hit.filter(h => h[0] === w), list = all.length > 1 && typed.length ? all.filter(h => typed.some(x => h[1].split(' / ').includes(x))).concat(all).slice(0, 1) : all.slice(0, 1), [, pr, uz] = list[0], ex = this.corpus(new RegExp(`\\b${w}\\w* ${pr.split(' ')[0] || ''}\\b`, 'i'))[0]
    const body = pr ? `✅ **${w} ${pr}** — ${lang === 'uz' ? uz : this.ruFor(w) && lang === 'ru' ? this.ruFor(w) : this.W.lookup(w)?.defEn ?? uz}` : `✅ **${w}** — ${say(lang, uz, 'без предлога: ' + (uz.split(': ')[1] ?? '').replace(/ \(.*/, ''), 'no preposition: ' + (uz.split(': ')[1] ?? '').replace(/ \(.*/, ''))}`
    return { kind: 'predlog', topic: 'g-dep-prep', focus: w, sure: true, text: `${body}${ex ? `\n• *${ex[0]}*` : ''}\n\n${say(lang, 'Predlogni so\'z bilan birga yodlang.', 'Учите предлог вместе со словом.', 'Learn the preposition together with the word.')}`, actions: this.topicActions('g-dep-prep', lang) }
  }
  private articles(text: string, p: string, lang: Lang): Answer | null {
    if (!has(p, 'a') || !has(p, 'an') || /farq|difference|разниц/.test(p) || !/yoki|\bor\b|или|\bmi\b|oldi(?:dan|da)|qaysi|which|before|перед|kerak/.test(p)) return null
    const w = this.targets(text).filter(x => x !== 'an' && x !== 'a').find(x => !/^(?:use|article)$/.test(x)) ?? [...text.toLowerCase().matchAll(/[a-z]{3,}/g)].map(m => m[0]).find(x => !UZ_WORDS.has(x) && !this.uz.has(x) && x !== 'yoki' && commonWord(x) && !/(?:dan|mi|ni)$/.test(x))
    if (!w) return null
    const a = article(w), e = this.W.lookup(w), ipa = e?.ipaUk?.replace(/^\/[ˈˌ]?/, '/')
    return { kind: 'artikl', topic: 'g-articles', focus: w, sure: true, text: `✅ **${a} ${w}**\n\n${say(lang, `Harfga emas, tovushga qaraladi: ${w}${ipa ? ` ${ipa}` : ''} ${a === 'an' ? 'unli' : 'undosh'} tovush bilan boshlanadi, shuning uchun ${a}.`, `Важен звук, а не буква: ${w}${ipa ? ` ${ipa}` : ''} начинается с ${a === 'an' ? 'гласного' : 'согласного'} звука, поэтому ${a}.`, `The sound matters, not the letter: ${w}${ipa ? ` ${ipa}` : ''} starts with a ${a === 'an' ? 'vowel' : 'consonant'} sound, so it takes ${a}.`)}\n• *an hour, an honest man, a university, a European city*`, actions: this.topicActions('g-articles', lang) }
  }
  private timePreps(_text: string, p: string, lang: Lang): Answer | null {
    const used = [...new Set(p.match(/\b(?:in|on|at|by|with)\b/g) ?? [])]
    if (used.length < 2 || !/yoki|\bor\b|или|\bmi\b|boladimi/.test(p) || /farq|difference|разниц/.test(p)) return null
    const fixed = FIXED.find(([w]) => new RegExp(`\\b(?:in|on|at|by|with|for|to) (?:the |a |my )?${w}\\b`).test(p))
    if (fixed) return { kind: 'predlog', topic: 'g-dep-prep', sure: true, text: `✅ **${fixed[1]}**${lang === 'en' ? '' : ` — ${lang === 'uz' ? fixed[2] : fixed[3]}`}\n\n${say(lang, 'Bu tayyor ibora, predlogi bilan birga yodlanadi.', 'Это готовое сочетание, учите его вместе с предлогом.', 'This is a fixed phrase; learn it with its preposition.')}\n• *at home, at school, at work, on foot, by car, by bus, on holiday, on TV, in English*`, actions: this.topicActions('g-dep-prep', lang) }
    const day = /\b(monday|tuesday|wednesday|thursday|friday|saturday|sunday|birthday)\b/.exec(p) ?? /\b(dushanba|seshanba|chorshanba|payshanba|juma|shanba|yakshanba)\b/.exec(p), month = /\b(january|february|march|april|may|june|july|august|september|october|november|december|summer|winter|spring|autumn|20\d\d|19\d\d)\b/.exec(p), part = /\b(morning|afternoon|evening)\b/.exec(p), hour = /\b(?:in|on|at) (\d{1,2}(?::\d\d)?)\b/.exec(p) ?? /\bsoat (\d{1,2})/.exec(p) ?? (/\bnoon|midnight|night\b/.exec(p))
    const [pr, what] = day ? ['on', day[1]] : month ? ['in', month[1]] : part ? ['in', 'the ' + part[1]] : hour ? ['at', hour[1] ?? hour[0]] : ['', '']
    if (!pr) return null
    const cap = /^(?:[a-z]+day|january|february|march|april|may|june|july|august|september|october|november|december)$/.test(what) && what !== 'birthday' ? what[0].toUpperCase() + what.slice(1) : what
    return { kind: 'predlog', topic: 'g-dep-prep', sure: true, text: `✅ **${pr} ${cap}**\n\n${say(lang, 'at — soat (at 7), on — kun va sana (on Monday), in — oy, yil, fasl, kun qismi (in May, in the morning).', 'at — час (at 7), on — день и дата (on Monday), in — месяц, год, часть дня (in May, in the morning).', 'at + clock time (at 7), on + day and date (on Monday), in + month, year, part of the day (in May, in the morning).')}`, actions: this.topicActions('g-dep-prep', lang) }
  }

  // ── Gap tekshirish ─────────────────────────────────────────────────────────
  private corrected(source: string, c: Checked, lang: Lang): Answer {
    const seen = new Set<string>(), lines = c.fixes.filter(f => !seen.has(f.rule + f.to) && seen.add(f.rule + f.to)).slice(0, 5).map(f => `• ${f.from} → **${f.to}**: ${explain(f.rule, lang)}`), main = ruleLesson(c.fixes[0].rule)
    return { kind: 'gap', topic: main, focus: source, sure: true, text: `${say(lang, 'Tuzatilgani', 'Исправлено', 'Corrected')}: **${c.fixed}**\n\n${lines.join('\n')}`, actions: this.topicActions(main, lang) }
  }
  private essay(text: string, words: number, lang: Lang): Answer {
    const c = bank.essay.checks[lang], fill = (s: string, v: Record<string, string | number>) => s.replace(/\{(\w+)\}/g, (_, k: string) => String(v[k] ?? '')), blocks = text.split(/\n\s*\n/).filter(b => b.trim()), paras = blocks.length > 1 ? blocks.length : text.split('\n').filter(l => l.trim()).length
    const lines = [fill(c.words, { words, wordsVerdict: words >= 250 ? c.wordsOkTask2 : words >= 150 ? c.wordsOkTask1 : c.wordsLow }), fill(c.paras, { paras, parasVerdict: paras >= 4 ? c.parasOk : c.parasLow })]
    const lower = text.toLowerCase(), repeat = bank.essay.overused.map(w => ({ w, n: (lower.match(new RegExp(`\\b${w}\\b`, 'g')) ?? []).length })).filter(x => x.n >= 3).map(x => `*${x.w}* ×${x.n}`).join(', ')
    if (repeat) lines.push(fill(c.repeat, { repeat }))
    const wrong = (text.match(/[^.!?\n]+[.!?]*/g) ?? []).map(s => s.trim()).filter(s => s.split(' ').length > 2).map(s => [s, checkSentence(s, this.W)] as const).filter(([, r]) => r.fixes.length)
    const found = wrong.slice(0, 6).map(([, r]) => `• **${r.fixed}**\n${r.fixes.slice(0, 2).map(f => `${f.from} → ${f.to}: ${explain(f.rule, lang)}`).join('\n')}`).join('\n')
    return { kind: 'insho', sure: true, text: `${fill(bank.essay.replies[lang], { checks: lines.join('\n') })}${found ? `\n\n**${say(lang, `Topilgan xatolar (${wrong.length} ta gapda)`, `Найденные ошибки (в ${wrong.length} предл.)`, `Mistakes found (in ${wrong.length} sentences)`)}:**\n${found}` : ''}` }
  }

  // ── Mavzu (dars) ───────────────────────────────────────────────────────────
  private topicActions(id: string, lang: Lang): Action[] {
    const l = this.byLesson.get(id)
    if (!l) return []
    return [{ label: say(lang, 'Misol', 'Пример', 'Example'), send: say(lang, 'yana misol', 'ещё пример', 'another example') }, ...(l.q.length ? [{ label: say(lang, 'Mashq', 'Упражнение', 'Practise'), send: say(lang, 'mashq ber', 'дай упражнение', 'give me an exercise') }] : []), ...(l.web ? [{ label: say(lang, 'Darsni ochish', 'Открыть урок', 'Open the lesson'), to: /^(?:beg|ele|int|adv)-/.test(id) ? `/learn/${l.level}/${id}` : `/practice?focus=${id}` }] : [])]
  }
  /** Savolga eng mos bo'lim: "qanday yasaladi" → Yasalishi, "qachon" → ishlatilishi. */
  private sectionsFor(l: Lesson, p: string): Lesson['s'] {
    const want = /yasal|formula|tuzil|образу|\bform\b|how to make|структур/.test(p) ? /yasal|shakl|formula|tasdiq|tuzil|v3|\+/i : /qachon|when|когда|ishlatil/.test(p) ? /qachon|ishlatil|kerak|ma.no|vazifa/i : /inkor|negative|отриц/.test(p) ? /inkor/i : /soroq|savol|question|вопрос/.test(p) ? /so.roq|savol/i : null
    const ws = p.split(' ').filter(w => w.length > 2 && !UZ_WORDS.has(w)), score = l.s.map((s, i) => { const h = plain(s[0]), b = plain(s[0] + ' ' + s[1] + ' ' + s[2].flat().join(' ') + ' ' + s[3].flat().join(' ')); return (want?.test(s[0]) ? (/yasal|образу|how to make/.test(p) ? 16 : 7) : 0) + ws.filter(w => has(h, w) || (w.length > 4 && h.includes(w))).length * 3 + (has(h.split(' ').slice(0, 2).join(' '), ws.find(w => /^[a-z]+$/.test(w) && this.W.known(w)) ?? '-') ? 9 : 0) + ws.filter(w => b.includes(w)).length * 0.8 - i * 0.3 })
    return l.s.map((s, i) => [s, score[i]] as const).sort((a, b) => b[1] - a[1]).map(x => x[0])
  }
  /** Misollar: savoldagi inglizcha atama (would rather, unless…) qatnashgan gaplar oldinda. */
  private about(l: Lesson, p: string): string[] {
    const all = [...l.s.flatMap(x => [...x[3].map(e => e[0]), ...x[2].slice(1).flat().filter(c => /^[A-Z][^—]*[.!?]$/.test(c) && c.split(' ').length > 2)])], term = (this.M.alias[l.id] ?? []).filter(a => /^[a-z ]+$/.test(a) && p.includes(a)).sort((a, b) => b.length - a.length)[0]
    const hit = (s: string) => !!term && s.toLowerCase().includes(term)
    return [...new Set([...all.filter(hit), ...all.filter(s => !hit(s))])]
  }
  private topicAnswer(id: string, p: string, lang: Lang, history: Turn[], learner: Learner | undefined, now: number): Answer | null {
    const personal = this.personal(id, lang, learner, now, history)
    if (personal) return personal
    const l = this.byLesson.get(id)
    if (!l) {
      const i = id.startsWith('section:') ? bank.intents.find(x => (x as { section?: string }).section === id.slice(8)) : bank.intents.find(x => x.id === id), list = i && ((i.replies as Partial<Record<Lang, string[]>>)[lang] ?? i.replies.en)
      if (!list) return null
      const k = `${id}:${lang}`, n = this.turns[k] = (this.turns[k] ?? -1) + 1
      return { kind: 'suhbat', focus: id, sure: true, text: list[n % list.length] }
    }
    const [s] = this.sectionsFor(l, p), rows = s && s[2].length > 1 ? s[2].slice(1, 7).map(r => `• ${r.filter(Boolean).join(' — ')}`) : [], wrong = l.m[0]
    const text = lang === 'uz'
      ? [`**${l.title}**`, l.intro, s && `**${s[0]}**\n${s[1]}`, rows.join('\n'), s?.[3].slice(0, 2).map(e => `• *${e[0]}* — ${e[1]}`).join('\n'), wrong && `${'Ko\'p uchraydigan xato'}: ${wrong[0]} → **${wrong[1]}**`]
      : [`**${this.M.alias[id][0].replace(/^./, c => c.toUpperCase())}**`, lang === 'ru' ? l.ru : l.en, this.about(l, p).slice(0, 3).map(e => `• *${e}*`).join('\n'), wrong && `${say(lang, '', 'Частая ошибка', 'Common mistake')}: ${wrong[0]} → **${wrong[1]}**`]
    return { kind: 'qoida', topic: id, ask: p, sure: true, text: text.filter(Boolean).join('\n\n'), actions: this.topicActions(id, lang) }
  }

  // ── O'quvchining o'z holati va imtihonlar ──────────────────────────────────
  private personal(id: string, lang: Lang, L: Learner | undefined, now: number, history: Turn[]): Answer | null {
    const me = L ?? { weak: [], words: [], learned: 0, slips: 0 }, link = (label: string, to: string): Action => ({ label, to }), weak = me.weak.slice(0, 3)
    const day = (iso: string) => { const [, m, d] = iso.split('-').map(Number); return lang === 'uz' ? `${d}-${['yanvar', 'fevral', 'mart', 'aprel', 'may', 'iyun', 'iyul', 'avgust', 'sentabr', 'oktabr', 'noyabr', 'dekabr'][m - 1]}` : new Intl.DateTimeFormat(lang === 'ru' ? 'ru-RU' : 'en-GB', { day: 'numeric', month: 'long', timeZone: 'UTC' }).format(new Date(iso + 'T12:00:00Z')) }
    const cert = link(say(lang, 'Sertifikat rejam', 'Мой план к сертификату', 'My certificate plan'), '/milliy-sertifikat')
    switch (id) {
      case 'me_weak': return { kind: 'shaxsiy', topic: weak[0]?.lesson, sure: true, text: weak.length ? `${say(lang, 'Hozir eng zaif mavzularingiz', 'Сейчас ваши самые слабые темы', 'Your weakest topics right now')}:\n${weak.map(w => `• **${w.title}** (${Math.round(w.known * 100)}%)`).join('\n')}\n\n${say(lang, "Foiz — mavzuni bilish ehtimoli, javoblaringizdan hisoblanadi. Birinchisidan boshlang.", 'Процент — вероятность, что вы знаете тему, по вашим ответам. Начните с первой.', 'The percentage is how likely you are to know the topic, based on your answers. Start with the first one.')}` : say(lang, "Hozircha zaif mavzu ko'rinmayapti: xulosa uchun mashq yoki test ishlang.", 'Пока слабых тем не видно: пройдите упражнение или тест.', 'No weak topics yet: do an exercise or a test first.'), actions: [...(weak[0] ? [{ label: say(lang, 'Mashq', 'Упражнение', 'Practise'), send: say(lang, 'mashq ber', 'дай упражнение', 'give me an exercise') }] : []), link(say(lang, 'Aqlli mashq', 'Умная тренировка', 'Smart practice'), '/practice')] }
      case 'me_today': { const steps = [me.words.length ? say(lang, `${me.words.length} ta so'zni takrorlang (unutilish arafasida).`, `Повторите слова: ${me.words.length} (вот-вот забудутся).`, `Review ${me.words.length} words you are about to forget.`) : '', me.slips ? say(lang, `${me.slips} ta eski xatoni qayta ishlang.`, `Исправьте старые ошибки: ${me.slips}.`, `Redo ${me.slips} old mistakes.`) : '', weak[0] ? say(lang, `Mashq: ${weak[0].title}.`, `Упражнение: ${weak[0].title}.`, `Practise: ${weak[0].title}.`) : '', say(lang, 'Keyingi darsni davom ettiring.', 'Продолжите следующий урок.', 'Continue with your next lesson.')].filter(Boolean); return { kind: 'shaxsiy', topic: weak[0]?.lesson, sure: true, text: `${say(lang, 'Bugun shu tartibda ishlang', 'На сегодня такой порядок', "Here's a plan for today")}:\n${steps.map((s, i) => `${i + 1}. ${s}`).join('\n')}`, actions: [link(say(lang, 'Mashq', 'Тренировка', 'Practice'), '/practice'), link(say(lang, 'Darslar', 'Уроки', 'Lessons'), '/learn')] } }
      case 'me_band': { const b = me.band ?? {}, rows = [b.reading && `• Reading — **${b.reading}**`, b.listening && `• Listening — **${b.listening}**`].filter(Boolean); return { kind: 'shaxsiy', sure: true, text: rows.length ? `${say(lang, "Topshirgan testlaringizga ko'ra taxminiy band", 'Примерный band по вашим тестам', 'Your estimated band from the tests you took')}:\n${rows.join('\n')}\n\n${say(lang, "Writing va Speaking uchun shu bo'limlarda bittadan ish topshiring.", 'Для Writing и Speaking сдайте по одной работе в этих разделах.', 'For Writing and Speaking, submit one task in each section.')}` : say(lang, "Bashorat uchun ma'lumot yetarli emas: bitta to'liq Reading va bitta Listening testini topshiring, keyin shu savolni qayta bering.", 'Для прогноза мало данных: пройдите один полный тест Reading и один Listening и спросите снова.', "There isn't enough data yet: take one full Reading and one Listening test, then ask me again."), actions: [link('Reading', '/reading'), link('Listening', '/listening')] } }
      case 'me_plan': {
        const skill = ['Reading', 'Listening', 'Writing', 'Speaking', 'Reading', 'Listening'], topics = me.weak.length ? me.weak.map(w => w.title) : [], minutes = say(lang, 'daq', 'мин', 'min')
        const rows = Array.from({ length: 6 }, (_, i) => `${i + 1}. ${topics.length ? `${topics[i % Math.min(3, topics.length)]} (15 ${minutes})` : say(lang, `navbatdagi dars (15 ${minutes})`, `следующий урок (15 ${minutes})`, `next lesson (15 ${minutes})`)} + ${skill[i]} (25 ${minutes})`)
        return { kind: 'shaxsiy', topic: weak[0]?.lesson, sure: true, text: `${say(lang, "7 kunlik reja (kuniga taxminan 45 daqiqa)", 'План на 7 дней (около 45 минут в день)', '7-day plan (about 45 minutes a day)')}:\n${rows.join('\n')}\n7. ${say(lang, "Bitta to'liq test va xatolar tahlili", 'Один полный тест и разбор ошибок', 'One full test and a review of the mistakes')}\n\n${say(lang, `Har kuni boshida 5 daqiqa so'z takrorlang${me.words.length ? ` (hozir ${me.words.length} ta kutyapti)` : ''}.`, `Каждый день начинайте с 5 минут повторения слов${me.words.length ? ` (ждут: ${me.words.length})` : ''}.`, `Start each day with 5 minutes of word review${me.words.length ? ` (${me.words.length} are waiting)` : ''}.`)}${topics.length ? ` ${say(lang, 'Mavzular zaif joylaringizdan olindi.', 'Темы взяты из ваших слабых мест.', 'The topics come from your weak spots.')}` : ''}`, actions: [link(say(lang, 'Mashq', 'Тренировка', 'Practice'), '/practice'), link(say(lang, "So'zlarni takrorlash", 'Повторить слова', 'Review words'), '/vocabulary/review')] }
      }
      case 'me_review': return { kind: 'shaxsiy', topic: weak[0]?.lesson, sure: true, text: [me.words.length ? `${say(lang, "Takrorlash vaqti kelgan so'zlar", 'Пора повторить слова', 'Words due for review')} (${me.words.length}): ${me.words.slice(0, 8).map(w => `**${w}**`).join(', ')}` : say(lang, "Takrorlanadigan so'z yo'q.", 'Слов на повторение нет.', 'No words are due.'), weak[0] && `${say(lang, 'Mavzu', 'Тема', 'Topic')}: **${weak[0].title}**`].filter(Boolean).join('\n\n'), actions: [link(say(lang, "So'zlarni takrorlash", 'Повторить слова', 'Review words'), '/vocabulary/review'), link(say(lang, 'Mashq', 'Тренировка', 'Practice'), '/practice')] }
      case 'me_level': return { kind: 'shaxsiy', sure: true, text: me.level ? say(lang, `Hozirgi darajangiz: **${LEVEL_NAME[me.level]}**. Aniqroq bilish uchun daraja testini qayta topshiring.`, `Ваш текущий уровень: **${LEVEL_NAME[me.level]}**. Чтобы уточнить, пройдите тест ещё раз.`, `Your current level is **${LEVEL_NAME[me.level]}**. Take the level test again to check it.`) : say(lang, 'Darajangiz hali aniqlanmagan. Testga 5 daqiqa ketadi.', 'Уровень ещё не определён. Тест займёт 5 минут.', "Your level isn't set yet. The test takes 5 minutes."), actions: [link(say(lang, 'Daraja testi', 'Тест уровня', 'Level test'), '/placement')] }
      case 'me_words': return { kind: 'shaxsiy', sure: true, text: say(lang, `Xotirangizda **${me.learned}** ta so'z bor, shundan ${me.words.length} tasini hozir takrorlash kerak.`, `В вашей памяти слов: **${me.learned}**, из них пора повторить: ${me.words.length}.`, `You have **${me.learned}** words in memory; ${me.words.length} of them are due now.`), actions: [link(say(lang, "So'zlarni takrorlash", 'Повторить слова', 'Review words'), '/vocabulary/review')] }
      case 'quiz': return this.quizFor(weak.map(w => w.lesson).find(x => this.byLesson.get(x)?.q.length) ?? this.K.lessons.filter(l => l.q.length && l.level === (me.level ?? 'elementary'))[Math.floor(now / 6e5) % 10]?.id, history, lang)
      case 'cert_dates': { const next = SESSIONS.filter(s => Date.parse(s.exam[0]) > now); return { kind: 'imtihon', sure: true, text: next.length ? `${say(lang, 'Milliy sertifikat (ingliz tili) sanalari', 'Даты национального сертификата (английский)', 'National certificate dates (English)')}:\n${next.map(s => `• **${day(s.exam[0])} – ${day(s.exam[1])}** (${say(lang, `ro'yxat ${day(s.register[1])}gacha`, `регистрация до ${day(s.register[1])}`, `register by ${day(s.register[1])}`)})`).join('\n')}\n\n${say(lang, "Ro'yxatdan o'tish my.gov.uz orqali.", 'Регистрация через my.gov.uz.', 'Register at my.gov.uz.')}` : say(lang, 'Yangi sanalar hali e\'lon qilinmagan, uzbmb.uz saytini kuzating.', 'Новые даты ещё не объявлены, следите за uzbmb.uz.', 'New dates are not out yet; check uzbmb.uz.'), actions: [cert] } }
      case 'cert_score': return { kind: 'imtihon', sure: true, text: `${say(lang, "To'rt bo'lim (har biri 75 ball) o'rtachasi olinadi", 'Берут среднее четырёх разделов (каждый до 75)', 'The average of four sections (75 points each)')}:\n• **B1** — 38–50\n• **B2** — 51–64\n• **C1** — 65–75`, actions: [cert] }
      case 'cert_valid': return { kind: 'imtihon', sure: true, text: say(lang, 'Milliy sertifikat **2 yil** amal qiladi.', 'Национальный сертификат действует **2 года**.', 'The national certificate is valid for **2 years**.'), actions: [cert] }
      case 'cert_format': return { kind: 'imtihon', sure: true, text: `**Multilevel**\n• Listening — ${say(lang, "45 daqiqa, 6 qism, 35 savol", '45 минут, 6 частей, 35 вопросов', '45 minutes, 6 parts, 35 questions')}\n• Reading — ${say(lang, '60 daqiqa, 5 qism, 35 savol', '60 минут, 5 частей, 35 вопросов', '60 minutes, 5 parts, 35 questions')}\n• Writing — ${say(lang, '60 daqiqa, 3 topshiriq', '60 минут, 3 задания', '60 minutes, 3 tasks')}\n• Speaking — ${say(lang, '15 daqiqa, 8 savol', '15 минут, 8 вопросов', '15 minutes, 8 questions')}`, actions: [cert] }
      case 'cert_fee': return { kind: 'imtihon', sure: true, text: say(lang, `Imtihon narxi **${FEE} so'm**. To'lovdan oldin my.gov.uz da tekshiring.`, `Стоимость экзамена **${FEE} сумов**. Перед оплатой проверьте на my.gov.uz.`, `The exam costs **${FEE} soums**. Check my.gov.uz before you pay.`), actions: [cert] }
      case 'band_count': return { kind: 'imtihon', sure: true, text: `${say(lang, "40 tadan to'g'ri javoblar (Listening va Academic Reading)", 'Верных ответов из 40 (Listening и Academic Reading)', 'Correct answers out of 40 (Listening and Academic Reading)')}:\n• 6.0 — 23\n• 6.5 — 26–27\n• **7.0 — 30**\n• 7.5 — 32–33\n• 8.0 — 35\n• 9.0 — 39` }
      case 'check_help': return { kind: 'gap', sure: true, text: say(lang, 'Gapni yoki matnni shu yerga yozing, xatolarini topib, sababini aytaman. Masalan: *She don\'t like coffee.*', 'Напишите предложение или текст, я найду ошибки и объясню. Например: *She don\'t like coffee.*', "Type a sentence or a text here and I'll find the mistakes and explain them. For example: *She don't like coffee.*") }
    }
    return null
  }

  // ── Mashq ──────────────────────────────────────────────────────────────────
  private quizText(q: Quiz, lang: Lang, topic?: string, focus?: string): Answer {
    return { kind: 'mashq', topic, focus, quiz: q, sure: true, text: `${q.q}\n\n${q.options.map((o, i) => `${'ABCD'[i]}) ${o}`).join('\n')}\n\n${say(lang, 'Variantni bosing yoki harfini yozing.', 'Нажмите вариант или напишите букву.', 'Press an option or type its letter.')}`, actions: q.options.map((o, i) => ({ label: `${'ABCD'[i]}) ${o}`, send: 'ABCD'[i] })) }
  }
  private quizFor(id: string | undefined, history: Turn[], lang: Lang): Answer | null {
    const l = id ? this.byLesson.get(id) : undefined
    if (!l?.q.length) return null
    const asked = new Set(history.map(t => t.meta?.quiz?.q)), [q, options, answer, why] = l.q.find(x => !asked.has(x[0])) ?? l.q[history.length % l.q.length]
    return this.quizText({ q, options, answer: options[answer], explain: why, lesson: l.id }, lang, l.id)
  }
  private pairQuiz(focus: string, history: Turn[], lang: Lang): Answer | null {
    const pr = this.K.pairs.find(x => x.t.join('|') === focus), asked = new Set(history.map(t => t.meta?.quiz?.q))
    if (!pr) return null
    const make = (ex: string): Quiz | null => {
      for (const t of pr.t) {
        const v = this.W.verb(t), forms: ((b: string) => string)[] = v?.base === t ? [b => b, verbS, b => verbPast(b).split('/')[0], b => verbPp(b).split('/')[0], verbIng] : [b => b]
        for (const f of forms) {
          const w = f(t), re = new RegExp(`\\b${w.replace(/[/+]/g, '\\$&')}\\b`, 'i')
          if (!re.test(ex)) continue
          const options = [...new Set(pr.t.map(x => (this.W.verb(x)?.base === x ? f(x) : x)))]
          if (options.length < 2 || options.some(o => o !== w && re.test(o))) continue
          return { q: ex.replace(re, '___'), options, answer: w, explain: pr[lang].replace(/\*/g, '') }
        }
      }
      return null
    }
    const q = pr.ex.map(make).find(x => x && !asked.has(x.q)) ?? pr.ex.map(make).find(Boolean)
    return q ? this.quizText(q, lang, undefined, focus) : null
  }
  private wordQuiz(en: string, lang: Lang): Answer | null {
    const e = this.W.lookup(en)
    if (!e) return null
    const mean = (x: Entry) => (lang === 'ru' ? x.ru ?? this.ruFor(x.en) ?? x.uz : x.uz).split(/[;,]/)[0].trim(), seed = fnv(en), pool = this.W.list.filter(x => x.pos === e.pos && x.en !== e.en && Math.abs((x.rank ?? 0) - (e.rank ?? 0)) < 700 && mean(x) !== mean(e)), wrong = [0, 1, 2].map(i => pool[(seed + i * 97) % Math.max(1, pool.length)]).filter(Boolean).map(mean), options = [...new Set([mean(e), ...wrong])], k = seed % options.length
    if (options.length < 3) return null;[options[0], options[k]] = [options[k], options[0]]
    return this.quizText({ q: `**${e.en}** — ${say(lang, "qaysi ma'no to'g'ri?", 'какое значение верное?', 'which meaning is right?')}`, options, answer: mean(e), explain: e.exampleEn ?? '' }, lang, undefined, e.en)
  }
  private checkQuiz(text: string, last: Meta | undefined, lang: Lang): Answer | null {
    const q = last?.quiz
    if (!q) return null
    const s = plain(text).replace(/\.$/, ''), i = /^[abcd]\)?$/.test(s) ? 'abcd'.indexOf(s[0]) : /^(?:а|б|в|с)$/.test(s) ? { а: 0, б: 1, в: 1, с: 2 }[s]! : q.options.findIndex(o => plain(o) === s)
    if (i < 0 || i >= q.options.length) return null
    const ok = q.options[i] === q.answer, full = q.q.includes('___') ? q.q.replace('___', `**${q.answer}**`) : `**${q.answer}**`
    return { kind: 'natija', topic: last!.topic, focus: last!.focus, sure: true, ...(q.lesson ? { graded: { lesson: q.lesson, q: q.q, options: q.options.length, ok } } : {}), text: `${ok ? say(lang, "✅ To'g'ri!", '✅ Верно!', '✅ Correct!') : say(lang, '❌ Bu safar emas.', '❌ Не совсем.', '❌ Not this time.')} ${full}${q.explain ? `\n\n${q.explain}` : ''}`, actions: [{ label: say(lang, 'Yana savol', 'Ещё вопрос', 'Another one'), send: say(lang, 'mashq ber', 'дай упражнение', 'give me an exercise') }, ...(last!.topic ? this.topicActions(last!.topic, lang).filter(a => a.to) : [])] }
  }

  // ── "Misol ber", "tushunmadim", "mashq" ────────────────────────────────────
  private corpus(re: RegExp): string[][] {
    const out: string[][] = []
    for (const l of this.K.lessons) for (const s of l.s) for (const e of s[3]) if (re.test(e[0])) out.push(e)
    for (const e of this.W.list) if (e.exampleEn && re.test(e.exampleEn)) out.push([e.exampleEn, e.exampleUz ?? ''])
    return out
  }
  private followUp(p: string, last: Meta | undefined, history: Turn[], lang: Lang, learner?: Learner): Answer | null {
    if (!last || p.split(' ').length > 6 || (!last.topic && !last.focus)) return null
    const more = /^(?:yana|boshqa)?\s*(?:bitta |bir |ikkita )?(?:misol\w*|gapda\b.*|yana|example.*|another( example| one)?|more( examples?)?|give me an example|(?:еще |дай )?(?:один )?(?:пример\w*)|еще)(?: ber(?:ing)?| kerak| keltir\w*| ayt\w*)?$/.test(p) || /^gapda ishlat/.test(p), quiz = /^(?:mashq|yana (?:mashq|savol|test)|test|savol|shundan mashq|quiz|give me an exercise|exercise|practice|дай упражнение|упражнение|еще вопрос)\b/.test(p) && !/writing|reading|speaking|listening/.test(p), again = /tushunmadim|tushunarsiz|soddaroq|oddiyroq|batafsil|dont understand|dont get it|explain again|simpler|more detail|не понял|непонятно|проще|подробн/.test(p)
    if (!(more || quiz || again)) return null
    const n = history.filter(t => t.role === 'user').length, seen = history.map(t => t.content).join('\n')
    if (quiz) return (last.focus?.includes('|') ? this.pairQuiz(last.focus, history, lang) : last.topic ? this.quizFor(last.topic, history, lang) : last.focus ? this.wordQuiz(last.focus, lang) : null) ?? this.quizFor(learner?.weak[0]?.lesson ?? 'ele-02', history, lang)
    const said = (l: Lesson) => this.sectionsFor(l, last.ask ?? '').flatMap(x => [...x[3], ...x[2].slice(1).flat().filter(c => /^[A-Z][^—]*[a-z' ]+[.!?]$/.test(c) && c.split(' ').length > 2).map(c => [c, ''])])
    const fresh = (list: string[][]) => { const f = list.filter(e => !seen.includes(e[0])); return (f.length ? f : list).slice(0, 2) }, show = (list: string[][]) => list.map(e => `• *${e[0]}*${lang === 'uz' && e[1] ? ` — ${e[1]}` : ''}`).join('\n')
    const l = last.topic ? this.byLesson.get(last.topic) : undefined, keep = { topic: last.topic, focus: last.focus, ask: last.ask, sure: true }
    if (last.focus && !last.topic) {
      const terms = last.focus.split('|'), pr = this.K.pairs.find(x => x.t.join('|') === last.focus), forms = terms.flatMap(t => { const v = this.W.verb(t); return v?.base === t ? [t, verbS(t), verbIng(t), ...verbPast(t).split('/'), ...verbPp(t).split('/')] : this.K.phrases[t] ? [t, t.replace(/^[a-z]+/, w => verbPast(w).split('/')[0])] : [t, plural(t)] })
      const list = fresh([...(pr?.ex.map(e => [e, '']) ?? []), ...this.corpus(new RegExp(`\\b(?:${[...new Set(forms)].map(f => f.replace(/[^a-z' -]/gi, '')).filter(Boolean).join('|')})\\b`, 'i')).filter(e => e[0].length < 90)])
      if (again && pr) return { kind: 'farq', ...keep, text: `${pr[lang]}\n\n${show(fresh(pr.ex.map(e => [e, ''])))}`, actions: [{ label: say(lang, 'Mashq', 'Упражнение', 'Practise'), send: say(lang, 'mashq ber', 'дай упражнение', 'give me an exercise') }] }
      return list.length ? { kind: 'misol', ...keep, text: show(list), actions: terms.length > 1 ? [{ label: say(lang, 'Mashq', 'Упражнение', 'Practise'), send: say(lang, 'mashq ber', 'дай упражнение', 'give me an exercise') }] : this.wordActions(terms[0], lang).slice(1) } : null
    }
    if (!l) return null
    if (again) { const s = l.s[n % l.s.length]; return { kind: 'qoida', ...keep, text: [lang === 'uz' ? `Oddiyroq aytaman. ${l.intro}` : lang === 'ru' ? l.ru : l.en, lang === 'uz' ? s[2].slice(1, 4).map(r => `• ${r.filter(Boolean).join(' — ')}`).join('\n') : '', show((s[3].length ? s[3] : l.s.flatMap(x => x[3])).slice(0, 2)), say(lang, 'Bitta mashq bilan tekshirib ko\'ramizmi?', 'Проверим одним упражнением?', 'Shall we check it with one exercise?')].filter(Boolean).join('\n\n'), actions: this.topicActions(last.topic!, lang) } }
    // "third conditional" so'ralgan bo'lsa, aynan shu atamaning misoli birinchi.
    const term = this.K.pairs.flatMap(x => (x.t.length === x.ex.length ? x.t.map((k, i) => [k, x.ex[i]]) : [])).filter(([k]) => k.includes(' ') && has(last.ask ?? '', plain(k))).map(([, e]) => [e.replace(/ \(.*\)$/, ''), ''])
    const list = fresh([...term, ...said(l), ...l.m.map(m => [m[1], ''])])
    return { kind: 'misol', ...keep, text: show(list), actions: this.topicActions(last.topic!, lang) }
  }

  private unknown(p: string, lang: Lang): Answer {
    const near = this.topic(p).filter(t => t.p > 0.06 && this.byLesson.has(t.id)).slice(0, 3)
    return { kind: 'bilmayman', sure: false, text: `${say(lang, "Bunga javob bera olmayman: men faqat ingliz tili va imtihonlar bo'yicha yordam beraman.", 'На это я ответить не могу: я помогаю только с английским и экзаменами.', "I can't answer that: I only help with English and exams.")}\n\n${say(lang, 'Masalan, shunday so\'rang', 'Например, спросите так', 'For example, ask me')}:\n• *${say(lang, "reluctant so'zi nima degani?", 'что значит reluctant?', 'what does reluctant mean?')}*\n• *${say(lang, 'say va tell farqi nima?', 'в чём разница между say и tell?', "what's the difference between say and tell?")}*\n• *She don't like coffee ${say(lang, "to'g'rimi?", '— правильно?', '- is it correct?')}*`, actions: near.map(t => ({ label: lang === 'uz' ? this.byLesson.get(t.id)!.title : this.M.alias[t.id][0], send: `${this.M.alias[t.id][0]} ${say(lang, 'haqida', '', '')}`.trim() })) }
  }
}
