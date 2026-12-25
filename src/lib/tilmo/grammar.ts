// Tilmo: ingliz gapini tekshiradi. O'zbek o'quvchilari ko'p qiladigan xatolar qoidalar bilan topiladi va tuzatiladi.
// Ehtiyotkor: ishonch bo'lmasa, jim turadi (yaxshi gapni "xato" deyish — o'tkazib yuborishdan yomonroq).
import { article, compare, MISSPELT, plural, UNCOUNTABLE, verbIng, verbPast, verbPp, verbS, type Words } from './words'

interface Tok { w: string; l: string; glue?: boolean; end: string }
export type Rule =
  | 'agrS' | 'agrBase' | 'doesnt' | 'auxBase' | 'modalTo' | 'beBase' | 'beAgr' | 'haveAgr' | 'perfect' | 'perfectTime' | 'pastTime' | 'an' | 'uncount' | 'aPlural'
  | 'plural' | 'much' | 'compare' | 'than' | 'prep' | 'noPrep' | 'tell' | 'sinceFor' | 'perfectSince' | 'gerund' | 'infinitive' | 'ifWill' | 'adverb' | 'veryLike' | 'born'
  | 'order' | 'indirect' | 'tag' | 'unless' | 'ago' | 'during' | 'purpose' | 'wantTo' | 'lets' | 'imperative' | 'whoSubject' | 'these' | 'missingIt' | 'usedTo' | 'like' | 'asAs' | 'the' | 'noThe' | 'phrasal' | 'goIng' | 'suchSo' | 'pronoun' | 'state' | 'irregular' | 'some' | 'soDo' | 'by'
  | 'missingBe' | 'job' | 'thereAre' | 'question' | 'feeling' | 'timePrep' | 'everyone' | 'doubleNeg' | 'spelling' | 'doMake' | 'country' | 'age' | 'apostrophe' | 'too' | 'goHome' | 'its'
export interface Fix { from: string; to: string; rule: Rule }
export interface Checked { fixed: string; fixes: Fix[] }

const set = (s: string) => new Set(s.split(' '))
const S3 = set('he she it'), PL = set('i you we they'), MODAL = set("can could will would shall should may might must can't couldn't won't wouldn't shouldn't mustn't cannot"), DO = set("do does did don't doesn't didn't")
const BE = set("am is are was were isn't aren't wasn't weren't"), ADV = set('always never usually often sometimes rarely really also still just already only ever even probably definitely')
const DET = set('my your his her its our their the a an this that every each another no some any one'), WH = set('what where when why how who which whom whose')
const PREP = set('in on at to for with from of about by into over under after before between without near behind during through against')
const DAYS = 'monday tuesday wednesday thursday friday saturday sunday', MONTHS = 'january february march april may june july august september october november december'
const DAY = set(DAYS + ' mondays tuesdays wednesdays thursdays fridays saturdays sundays'), MONTH = set(MONTHS)
const CAPS: Record<string, string> = Object.fromEntries([...DAYS.split(' '), ...MONTHS.split(' ').filter(m => m !== 'may' && m !== 'march'), ...'english russian uzbek french german spanish turkish korean chinese japanese arabic american british uzbekistan tashkent samarkand bukhara london england america russia korea turkey germany france china japan ramadan'.split(' ')].map(w => [w, w[0].toUpperCase() + w.slice(1)]))
const COUNTRY = set('uzbekistan tashkent samarkand bukhara london england russia korea turkey germany france china japan kazakhstan')
const JOB = set('teacher student doctor engineer nurse driver lawyer manager farmer cook singer actor actress writer waiter waitress pilot policeman scientist programmer accountant dentist chef housewife businessman journalist secretary translator designer pupil lecturer musician artist architect builder shopkeeper footballer beginner')
const GER = set('enjoy finish avoid mind keep suggest practise practice miss imagine consider admit deny dislike'), INF = set('want decide hope plan need agree refuse promise offer learn expect manage afford wish')
const NOBE = set('agree disagree like want know need live work think believe understand love hate have go come study play speak depend belong remember forget hope wait listen feel'), STATE = set('know like want need love hate believe understand belong agree')
const NUM: Record<string, number> = { two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9, ten: 10, eleven: 11, twelve: 12, twenty: 20, thirty: 30, forty: 40, fifty: 50, hundred: 100, several: 5, many: 5, few: 5, these: 5, those: 5, both: 2 }
const UNITS = set('second minute hour day week month year decade century'), POINTS = set('yesterday morning monday tuesday wednesday thursday friday saturday sunday january february march april june july august september october november december childhood birth then')
const NEXTPREP: Record<string, [string, RegExp?]> = { // ikkinchisi — bu ham to'g'ri bo'ladigan predloglar
  interested: ['in'], married: ['to'], afraid: ['of', /to/], scared: ['of', /to/], proud: ['of'], fond: ['of'], capable: ['of'], aware: ['of'], full: ['of'], similar: ['to'], different: ['from', /than|to/], responsible: ['for'], famous: ['for', /as|in|among/], ready: ['for', /to|in|by|at|on/],
  depend: ['on', /upon/], depends: ['on', /upon/], depended: ['on', /upon/], consist: ['of', /in/], consists: ['of', /in/], belongs: ['to'], belong: ['to'], listen: ['to', /for|in|carefully/], listens: ['to', /for|in/], listened: ['to', /for|in/], listening: ['to', /for|in|and|is|skills?/], participate: ['in'], participated: ['in'], succeed: ['in', /as|at/], relies: ['on'], rely: ['on'],
}
const DIRECT: Record<string, RegExp> = { discuss: /about/, discusses: /about/, discussed: /about/, discussing: /about/, marry: /with|to/, marries: /with|to/, reach: /to/, reached: /to/, enter: /to|in/, entered: /to|in/, phone: /to/, phoned: /to/, visit: /to/, visited: /to/, answer: /to/, answered: /to/, attend: /to/, attended: /to/, lack: /of/ }
const FEEL: Record<string, string> = { boring: 'bored', interesting: 'interested', exciting: 'excited', tiring: 'tired', surprising: 'surprised', confusing: 'confused', disappointing: 'disappointed' }
const ADVERB: Record<string, string> = { good: 'well', fast: 'fast', hard: 'hard', late: 'late', early: 'early', easy: 'easily', happy: 'happily', angry: 'angrily', easily: 'easily' }
const toAdverb = (a: string) => ADVERB[a] ?? (/y$/.test(a) ? a.slice(0, -1) + 'ily' : /le$/.test(a) ? a.slice(0, -1) + 'y' : a + 'ly')
const MANNER = set('speak speaks spoke sing sings sang play plays played drive drives drove write writes wrote run runs ran swim swims swam dance dances danced work works worked learn learns learned study studies studied cook cooks cooked explain explains explained')
const NOAPOS: Record<string, string> = { dont: "don't", doesnt: "doesn't", didnt: "didn't", cant: "can't", isnt: "isn't", arent: "aren't", wasnt: "wasn't", werent: "weren't", couldnt: "couldn't", wouldnt: "wouldn't", shouldnt: "shouldn't", havent: "haven't", hasnt: "hasn't", im: "I'm", ive: "I've" }

function tokenize(s: string): Tok[] {
  const out: Tok[] = []
  for (const m of s.replace(/[‘’ʻʼ`´]/g, "'").matchAll(/([A-Za-z]+(?:'[A-Za-z]+)?(?:-[A-Za-z]+)*|\d+(?:[.:,]\d+)*(?:st|nd|rd|th)?|£|\$)([^A-Za-z0-9£$]*)/g)) {
    const w = m[1], end = m[2].replace(/\s+/g, ''), c = /^([a-z]+)'(m|re|s|ve|ll|d)$/i.exec(w)
    if (c && !/^let$/i.test(c[1]) && /^(?:i|you|he|she|it|we|they|there|that|what|who|where|how)$/i.test(c[1])) {
      const k = c[2].toLowerCase()
      out.push({ w: c[1], l: c[1].toLowerCase(), end: '' }, { w: "'" + c[2], l: { m: 'am', re: 'are', s: 'is', ve: 'have', ll: 'will', d: 'would' }[k]!, glue: true, end })
    } else out.push({ w, l: w.toLowerCase(), end })
  }
  return out
}
const join = (t: Tok[]) => t.map((x, i) => (i && !x.glue ? ' ' : '') + x.w + x.end).join('')

/** Bitta ibora darajasidagi xatolar: [xato, to'g'risi, qoida]. Tartib muhim. */
const P = "(I|you|he|she|it|we|they)", O = '(me|you|him|her|it|us|them)', NEG: Record<string, string> = { is: "isn't", are: "aren't", was: "wasn't", were: "weren't", do: "don't", does: "doesn't", did: "didn't", have: "haven't", has: "hasn't", can: "can't", will: "won't" }
const ING_BASE: Record<string, string> = { learning: 'learn', going: 'go', studying: 'study', speaking: 'speak', playing: 'play', working: 'work', buying: 'buy', visiting: 'visit', doing: 'do', seeing: 'see', being: 'be', making: 'make', helping: 'help', reading: 'read', writing: 'write', eating: 'eat', drinking: 'drink', watching: 'watch', living: 'live', becoming: 'become', getting: 'get', taking: 'take', knowing: 'know' }
const PATTERNS: [RegExp, string | ((...m: string[]) => string), Rule][] = [
  [/\b(like|love|enjoy|hate)s? very much (?!to\b)([a-z]+(?: [a-z]+)?)(?=[.!?]?$)/i, (m, _v, o) => `${m.split(' ')[0]} ${o} very much`, 'order'],
  [/\b(speaks?|spoke|plays?|played|knows?|knew|can) very well ([A-Za-z]+)(?=[.!?]?$)/, (_m, v, o) => (v === 'can' ? `can ${o} very well` : `${v} ${o} very well`), 'order'],
  [/^(I|you|we|they|he|she) (go|goes|get|gets|eat|eats|drink|drinks|play|plays|read|reads|watch|watches|do|does|come|comes) (always|usually|often|never|sometimes)\b/i, '$1 $3 $2', 'order'],
  [/^(I|you|we|they|he|she) (yesterday|today|tomorrow) (.+?)([.!?]?)$/i, '$1 $3 $2$4', 'order'],
  [/^(I|we|you|they|he|she) ([a-z]+) (likes?|loves?|wants?|haves?|has|hates?|drinks?|eats?)([.!?]?)$/i, (m, s, o, v, e) => (/^(?:really|always|never|also|usually|often|don't|doesn't|didn't|can|will|just|still|only|to|would|do|did|does|sometimes|must|should)$/i.test(o) ? m : `${s} ${v} ${o}${e}`), 'order'],
  [/\bgive to (me|him|her|us|them) (.+?)([.!?]?)$/i, 'give $1 $2$3', 'order'],
  [/\b(turn|switch) (on|off|up|down) it\b/i, '$1 it $2', 'order'], [/\b(pick|wake|call|let|bring|put|take|throw|try|give) (up|on|off|away|down|back|out) (it|me|him|them|us|her)\b/i, '$1 $3 $2', 'order'],
  [/\bmoney enough\b/i, 'enough money', 'order'], [/\btime enough\b/i, 'enough time', 'order'], [/\benough (old|big|good|tall|strong|rich|warm|fast|young|smart)\b/i, '$1 enough', 'order'],
  [new RegExp(`\\b(tell me|know|remember|wonder|understand|ask) (where|what time|what|when|why|how|who) (is|are|was|were) ${P}\\b`, 'i'), '$1 $2 $4 $3', 'indirect'],
  [/\b(tell me|know|remember|wonder) (where|when|why|how) (is|are|was) (the [a-z]+|my [a-z]+|your [a-z]+|his [a-z]+|her [a-z]+|[A-Z][a-z]+)\b/i, '$1 $2 $4 $3', 'indirect'],
  [new RegExp(`\\b(know|tell me|remember|wonder) (where|what time|what|when|why|how) (do|does|did) ${P} ([a-z]+)`, 'i'), (_m, k, w, d, s, v) => `${k} ${w} ${s} ${d.toLowerCase() === 'did' ? first(verbPast(v)) : /^(?:he|she|it)$/i.test(s) ? verbS(v) : v}`, 'indirect'],
  [new RegExp(`\\b(know|wonder|ask) (is|are) ${P}\\b`, 'i'), '$1 if $3 $2', 'indirect'],
  [/\bam not I\?/i, "aren't I?", 'tag'],
  [/^(You|They|We|I) (like|want|live|work|know|speak|play|have|need|go|eat|drink)([^,?]*), (?:isn't it|is it|no|yes)\?$/i, "$1 $2$3, don't $1?", 'tag'],
  [/^(He|She|It) ([a-z]+s)\b([^,?]*), (?:isn't it|is it|no|yes|don't (?:he|she))\?$/i, (m, s, v, r) => (/^(?:is|was|has)$/i.test(v) ? m : `${s} ${v}${r}, doesn't ${s.toLowerCase()}?`), 'tag'],
  [new RegExp(`\\b(isn't|can't|won't|don't|doesn't|didn't|haven't|hasn't|aren't|wasn't|weren't)( [^,?]*), \\1 ${P}\\?$`, 'i'), (_m, x, r, s) => `${x}${r}, ${x === "can't" ? 'can' : x === "won't" ? 'will' : x.replace("n't", '')} ${s}?`, 'tag'],
  [/\b(If|When|As soon as|Before|After|Until|Unless) (I|you|he|she|it|we|they) will (not )?([a-z]+)/i, (_m, c, s, no, v) => { const s3 = /^(?:he|she|it)$/i.test(s); return no ? `${c} ${s} ${s3 ? "doesn't" : "don't"} ${v}` : v === 'be' ? `${c} ${s} ${s3 ? 'is' : s === 'I' ? 'am' : 'are'}` : `${c} ${s} ${s3 ? verbS(v) : v}` }, 'ifWill'],
  [/\bunless (I|you|he|she|it|we|they) (?:don't|doesn't) ([a-z]+)/i, (_m, s, v) => `unless ${s} ${/^(?:he|she|it)$/i.test(s) ? verbS(v) : v}`, 'unless'],
  [/\bbefore (one|two|three|four|five|six|seven|ten|\d+|a) (minutes?|hours?|days?|weeks?|months?|years?)\b/i, '$1 $2 ago', 'ago'],
  [new RegExp(`\\bduring ${P} (was|were|is|are|am)\\b`, 'i'), 'while $1 $2', 'during'], [/\bwhile (the|my|our|this|his|her) (lesson|film|movie|meeting|night|holiday|trip|exam|class|summer|day|break|flight|war|game|match)\b/i, 'during $1 $2', 'during'],
  [/\b(after|before|without|by|instead of|about|interested in|good at|tired of|thank you for|think of|because of) (eat|go|come|do|leave|finish|say|read|write|learn|watch|speak|live|be|make|have|get|see)\b(?! (?:is|are|was|were|has)\b)/i, (_m, p, v) => `${p} ${verbIng(v.toLowerCase())}`, 'gerund'],
  [/\bfor (?:to )?(learn|study|buy|get|see|make|go|meet|improve|pass|do|speak|eat|watch|become|be)\b(?! (?:is|are|was|and)\b)/i, 'to $1', 'purpose'],
  [/\b(shop|market|store|there|here|bank|library) for (buying|getting|seeing|meeting|studying|learning|working|visiting)\b/i, (_m, p, v) => `${p} to ${({ buying: 'buy', getting: 'get', seeing: 'see', meeting: 'meet', studying: 'study', learning: 'learn', working: 'work', visiting: 'visit' } as Record<string, string>)[v.toLowerCase()]}`, 'purpose'],
  [new RegExp(`\\b(want|wants|wanted|need|needs) that ${P} (?:will |to )?([a-z]+)`, 'i'), (_m, w, s, v) => `${w} ${({ i: 'me', he: 'him', she: 'her', we: 'us', they: 'them', you: 'you', it: 'it' } as Record<string, string>)[s.toLowerCase()]} to ${v.replace(/s$/, '')}`, 'wantTo'],
  [new RegExp(`\\b(told|asked|tell|ask) ${O} (?:don't|to don't)\\b`, 'i'), '$1 $2 not to', 'wantTo'], [new RegExp(`\\b(asked|wanted|told|asks|wants) ${O} (help|wait|come|go|stay|leave|open|close|work|call|be|do|make)(?:ing)?\\b(?! to\\b)`, 'i'), '$1 $2 to $3', 'wantTo'],
  [/\b(had better|'d better|would rather|'d rather) to\b/i, '$1', 'modalTo'], [/\b(had better|'d better) (?:don't|not to)\b/i, '$1 not', 'modalTo'],
  [/\blet's (?:to|we) /i, "let's ", 'lets'], [/\b(don't|doesn't|didn't) to ([a-z]+)\b/i, '$1 $2', 'modalTo'], [/^not (go|do|open|touch|run|speak|talk|eat|smoke|worry|be|come)\b/i, "Don't $1", 'imperative'],
  [/^do you can\b/i, 'Can you', 'question'], [/^do (you|we|they|i) must\b/i, 'Do $1 have to', 'question'], [/^did (you|we|they|he|she|i) must\b/i, 'Did $1 have to', 'question'], [/^do (he|she) can\b/i, 'Can $1', 'question'],
  [/^are (you|they|we) (understand|agree|like|want|know|speak|live|work|have|need|love|think|play)\b/i, 'Do $1 $2', 'question'], [/^is (he|she|it) (understand|agree|like|want|know|speak|live|work|have|need|love|think|play)s?\b/i, 'Does $1 $2', 'question'],
  [/^(who|what) did (call|happen|come|say|tell|help|break|win|write|make|give|take)( (?:you|me|him|her|it|us|them|this|that|the .+))?\?$/i, (_m, w, v, o) => `${w} ${first(verbPast(v))}${o ?? ''}?`, 'whoSubject'],
  [/^how much (?:it|does it) costs?\b/i, 'How much does it cost', 'question'], [/^how much costs? (it|this|that)\?/i, 'How much does $1 cost?', 'question'], [/^how (is|are|was) (.+) like\?$/i, 'What $1 $2 like?', 'question'],
  [/^what do you do tomorrow\?/i, 'What are you doing tomorrow?', 'question'],
  [/\b(this|that) (shoes|jeans|trousers|books|people|children|glasses|clothes|words|flowers|apples|students|men|women|things|questions|cars|photos)\b/i, (_m, d, w) => `${/^this$/i.test(d) ? (d[0] === 'T' ? 'These' : 'these') : d[0] === 'T' ? 'Those' : 'those'} ${w}`, 'these'],
  [/\b(these|those) (is|was)\b/i, (_m, d, b) => `${d} ${b === 'is' ? 'are' : 'were'}`, 'these'], [/\b(is|was) (these|those)\b/i, (_m, b, d) => `${b === 'is' ? 'are' : 'were'} ${d}`, 'these'], [/^(is|was) there (any|many|some|two|three) (chairs|people|books|children|shops|parks|students|questions|eggs|apples|buses|hotels)\b/i, (_m, b, a, w) => `${/^is$/i.test(b) ? 'Are' : 'Were'} there ${a} ${w}`, 'thereAre'],
  [/^(?:it|here) (?:is|has) (a|an) (.+?) (near|in|on|next to|opposite|behind|at) /i, (m, a, w, p) => (/^it has/i.test(m) || /^(?:park|bank|shop|school|cafe|hospital|table|problem|hotel|market|cinema)$/i.test(w) ? `There is ${a} ${w} ${p} ` : m), 'thereAre'], [/^will be (a|an) /i, 'There will be $1 ', 'thereAre'],
  [/^is (very |so |too |really )?(hot|cold|warm|late|early|dark|rainy|windy|difficult|easy|important|raining|snowing|expensive|nice|sunny)\b/i, "It's $1$2", 'missingIt'], [/^takes (\d+|a|an|one|two|three|about)\b/i, 'It takes $1', 'missingIt'],
  [/\b(I|we|they|you) use to ([a-z]+)\b(?![^.]*\?)/i, '$1 used to $2', 'usedTo'], [/\b(am|is|are|'m|'s|'re|was|were|get|got|getting) used to (get|live|work|eat|drive|wake|speak|drink|sleep|do|be|go|study|have|see)\b/i, (_m, b, v) => `${b} used to ${verbIng(v)}`, 'usedTo'],
  [/\b(looks?|sounds?|smells?|tastes?) as (a|an|my|his|her|the|your|our)\b/i, '$1 like $2', 'like'], [/\bas ([a-z]+) (?:than|like)\b/i, 'as $1 as', 'asAs'], [/\bnot so ([a-z]+) like\b/i, 'not as $1 as', 'asAs'], [/\bprefer(s?) ([a-z]+) than\b/i, 'prefer$1 $2 to', 'prep'], [/\bis same as\b/i, 'is the same as', 'the'], [/\bvery (better|worse|bigger|taller|cheaper|faster|easier|older|smaller|more)\b/i, 'much $1', 'compare'],
  [/\b(bigger|better|taller|older|cheaper|faster|worse|more [a-z]+|younger|smaller|easier) (?:that|from|as) (me|you|him|her|us|them|mine|my|this|the|his|your|[A-Z][a-z]+)\b/i, '$1 than $2', 'than'],
  [/\b((?:he|she|it|this|that|they|these|[a-z]+) (?:is|are|was|were)|(?:he|she|it|that)'s|I'm) (tallest|biggest|oldest|youngest|cheapest|fastest|smallest|longest|cleverest|richest|best (?:student|friend|film|book|player|teacher|city|country)|most (?:beautiful|important|expensive|interesting|popular|famous|difficult|dangerous))\b/i, '$1 the $2', 'the'], [/\bthe (best|biggest|tallest|oldest|most [a-z]+|largest|richest) (\w+ )?of the (world|class|country|city)\b/i, 'the $1 $2in the $3', 'prep'], [/\bone of the ((?:best|most [a-z]+|biggest|oldest|largest|famous|richest)) (city|student|book|film|country|person|teacher|player|place|building|friend|thing|problem|way|day)\b/i, (_m, a, n2) => `one of the ${a} ${plural(n2)}`, 'plural'],
  [/\b(play|plays|played|playing) the (football|tennis|chess|basketball|volleyball|hockey|computer games|badminton)\b/i, '$1 $2', 'noThe'], [/\b(go|goes|went) to the (bed|school|work)\b(?= (?:early|late|at|every|by|on|in|yesterday)|[.!?]?$)/i, '$1 to $2', 'noThe'], [/^the (life|love|nature|money|happiness|health) (is|can|has) (?!on|in|at)/i, (_m, a, b) => `${a[0].toUpperCase()}${a.slice(1)} ${b} `, 'noThe'], [/\bin the (next|last) (week|month|year)\b/i, '$1 $2', 'noThe'], [/\b(in|on|at) (next|last) (week|month|year|monday|friday|sunday|summer|winter)\b/i, '$2 $3', 'timePrep'],
  [/^where is (station|bank|school|hospital|airport|hotel|library|toilet|bathroom|market|bus stop|supermarket)\?/i, 'Where is the $1?', 'the'],
  [/\b(am|is|are|'m|'s|'re|was|were) in (home|work|school)\b/i, '$1 at $2', 'prep'], [/\b(in|at) the left(?=[.!?]?$| of)/i, 'on the left', 'prep'], [/\b(in|at) the right(?=[.!?]?$)/i, 'on the right', 'prep'], [/\blisten(s|ing|ed)? (music|the music|the radio|the teacher|podcasts|songs|me|him|her|us|them|english)\b/i, (_m, e, w) => `listen${e ?? ''} to ${w}`, 'prep'],
  [new RegExp(`\\b(looking|look|looked|looks) (my|your|his|her|their|our|a) (keys?|phone|bag|book|job|glasses|passport|cat|dog|house|flat)\\b`, 'i'), '$1 for $2 $3', 'prep'], [/\b(looks?|looking|looked) after of\b/i, '$1 after', 'prep'], [/\bput off (your|my|his|her) (shoes|coat|jacket|hat|clothes)\b/i, 'take off $1 $2', 'phrasal'], [/\bg(ive|ave|iving) up to ([a-z]+)\b/i, (_m, g, v) => `g${g} up ${verbIng(v)}`, 'gerund'],
  [/\bgoing to (swimming|shopping|fishing|skiing|running|cycling|dancing|camping)\b/i, 'going $1', 'goIng'], [/\b(go|went|goes) to (swimming|shopping|fishing|skiing|running|cycling|camping)\b/i, '$1 $2', 'goIng'], [/\bgoing to (visit|play|watch|meet|buy|travel|work|study|see|go|do)(?:ing|s)\b/i, 'going to $1', 'auxBase'],
  [/\b(make|makes|made) (yoga|sport|homework|the homework|my homework|housework|exercise|the shopping|business)\b/i, (_m, v, w) => `${({ make: 'do', makes: 'does', made: 'did' } as Record<string, string>)[v.toLowerCase()]} ${w}`, 'doMake'], [/\bmade a (party|breakfast|shower|bath|rest)\b/i, 'had a $1', 'doMake'],
  [/\b(film|movie|book|lesson|exam|exercise|trip|game|match|story|job|work|news|day|party|holiday) (is|was) (very |so |really |too )?(interested|bored|excited|tired|confused|surprised|disappointed)\b/i, (_m, a, b, c, d) => `${a} ${b} ${c ?? ''}${({ interested: 'interesting', bored: 'boring', excited: 'exciting', tired: 'tiring', confused: 'confusing', surprised: 'surprising', disappointed: 'disappointing' } as Record<string, string>)[d.toLowerCase()]}`, 'feeling'],
  [/\b(I|we) ?(am|'m|was|are|were|'re) (very |so |really |too )?(interesting|boring|exciting|surprising|confusing|disappointing) (in|by|about|before|at|when|because|with|for|to)\b/i, (_m, a, b, c, d, e) => `${a}${b[0] === "'" ? '' : ' '}${b} ${c ?? ''}${FEEL[d.toLowerCase()]} ${e}`, 'feeling'],
  [/\b(he|she|they|you|[a-z]+) (is|are|was|were) (very |really |so |not )?interesting in\b/i, (_m, s, b, c) => `${s} ${b} ${c ?? ''}interested in`, 'feeling'], [/^(where|what|when|why|how) (are|is) (you|he|she|they|we) (go|do|come|make|read|cook|watch|eat|play|study|write|say|talk|leave|wait|look|cry|laugh|sit)\b/i, (_m, w, b, s, v) => `${w} ${b} ${s} ${verbIng(v)}`, 'beBase'],
  [/\b(works?|worked|studies|study|studied) hardly\b/i, '$1 hard', 'adverb'], [/\b(looks?|feels?|seems?|sounds?) (sad|happi|tired|bad|angri|beautiful|good|nice)ly\b/i, (_m, v, a) => `${v} ${a.replace(/i$/, 'y')}`, 'adverb'], [/\bso (a|an) (good|nice|big|beautiful|great|bad|interesting|long|difficult|boring)\b/i, 'such $1 $2', 'suchSo'], [/\bsuch (good|nice|big|beautiful|difficult|tired|happy|expensive)(?=[.!?]?$)/i, 'so $1', 'suchSo'],
  [/\bis my(?=[.!?]?$)/i, 'is mine', 'pronoun'], [/\bis your(?=[.!?]?$)/i, 'is yours', 'pronoun'], [/\b(your|her|our|their)'s\b/i, '$1s', 'pronoun'], [/\bfriend of (me|him|us|them|her|you)\b/i, (_m, o) => `friend of ${({ me: 'mine', him: 'his', us: 'ours', them: 'theirs', her: 'hers', you: 'yours' } as Record<string, string>)[o.toLowerCase()]}`, 'pronoun'], [/\b(help|tell|give|call|see|like|love|with|for|to|show) I\b(?! (?:am|was|have|will|can|do)\b)/, '$1 me', 'pronoun'], [/\bwho's (bag|book|phone|car|pen|coat|idea|house|turn)\b/i, 'whose $1', 'pronoun'], [/\b(eats?|wagged|lost|has|broke) it's\b/i, '$1 its', 'its'],
  [/\b(I|you|we|they) don't have (finished|seen|done|been|eaten|written|read|heard|visited|met|gone|lost|found|bought)\b/i, "$1 haven't $2", 'perfect'], [/\b(he|she|it) doesn't have (finished|seen|done|been|eaten|written|heard|visited|met|gone|lost|found|bought)\b/i, "$1 hasn't $2", 'perfect'], [/\b(have|has) ([a-z]+) just(?=[.!?]?$)/i, '$1 just $2', 'order'], [/\balready (have|has) ([a-z]+)/i, '$1 already $2', 'order'], [/\b(I|he|she|we|they|you) yet (haven't|hasn't) (.+?)([.!?]?)$/i, '$1 $2 $3 yet$4', 'order'], [/\bnever not ([a-z]+)/i, 'never $1', 'doubleNeg'],
  [/^have you ever went to\b/i, 'Have you ever been to', 'perfect'],
  [new RegExp(`\\b(I|he|she|it|you|we|they) (am|is|are|'m|'s|'re|was|were) (knowing|liking|wanting|needing|loving|hating|believing|understanding|belonging|agreeing)\\b`, 'i'), (_m, s, b, v) => { const w = ({ knowing: 'know', liking: 'like', wanting: 'want', needing: 'need', loving: 'love', hating: 'hate', believing: 'believe', understanding: 'understand', belonging: 'belong', agreeing: 'agree' } as Record<string, string>)[v.toLowerCase()]; return `${s} ${/^w/.test(b) ? first(verbPast(w)) : /^(?:he|she|it)$/i.test(s) ? verbS(w) : w}` }, 'state'],
  [/\b(I|he|she|we|they|you) (?:am|is|are|'m|'s|'re) having (a|an|two|many|no) (car|house|dog|cat|brother|sister|phone|idea|question|problem|job|flat|friends?|brothers|sisters|children)\b/i, (_m, s, a, w) => `${s} ${/^(?:he|she)$/i.test(s) ? 'has' : 'have'} ${a} ${w}`, 'state'], [/\bI'?m thinking (it's|it is|that|he|she|you|this)\b/i, 'I think $1', 'state'],
  [/\b(I|we|you|they|he|she) (goed|buyed|teached|thinked|costed|eated|drinked|writed|speaked|taked|maked|comed|seed|knowed|runned|swimmed|catched|bringed|leaved|losed|finded|getted|gived|haved|doed|sleeped|meeted|sitted|standed|telled|payed|breaked|choosed|drived|flied|forgetted|growed|readed|selled|sended|singed|spended|winned|weared|builded|falled|feeled|keeped|cutted|putted)\b/i, (_m, s, v) => { const b = v.slice(0, -2).toLowerCase(), x = ({ comed: 'come', taked: 'take', maked: 'make', writed: 'write', leaved: 'leave', losed: 'lose', gived: 'give', haved: 'have', runned: 'run', swimmed: 'swim', getted: 'get', sitted: 'sit', choosed: 'choose', drived: 'drive', flied: 'fly', forgetted: 'forget', winned: 'win', cutted: 'cut', putted: 'put', seed: 'see', standed: 'stand', selled: 'sell' } as Record<string, string>)[v.toLowerCase()] ?? b; return `${s} ${first(verbPast(x))}` }, 'irregular'],
  [/\b(it|this|teacher|he|she) (teached|costed|goed|thinked|buyed|maked|taked)\b/i, (_m, s, v) => `${s} ${({ teached: 'taught', costed: 'cost', goed: 'went', thinked: 'thought', buyed: 'bought', maked: 'made', taked: 'took' } as Record<string, string>)[v.toLowerCase()]}`, 'irregular'],
  [/\b(childs|childrens)\b/i, 'children', 'irregular'], [/\b(mans)\b/i, 'men', 'irregular'], [/\b(womans)\b/i, 'women', 'irregular'], [/\b(foots)\b/i, 'feet', 'irregular'], [/\b(tooths)\b/i, 'teeth', 'irregular'], [/\b(two|three|many|some|five|ten|a lot of|\d+) (persons|peoples)\b/i, '$1 people', 'irregular'], [/\b(gooder|more good)\b/i, 'better', 'compare'], [/\b(badder|more bad)\b/i, 'worse', 'compare'],
  [/\b(he|she|it) haves\b/i, '$1 has', 'haveAgr'], [/\b(he|she|it|I|we|they|you) (can|must|will|might|should|may)s\b/i, '$1 $2', 'modalTo'], [/\bI musted\b/i, 'I had to', 'modalTo'], [/\bI have (hungry|thirsty|tired|cold|hot|ill|sick|happy|sad|busy|late|afraid)(?=[.!?,]| (?:and|today|now|because|of)|$)/i, "I'm $1", 'missingBe'],
  [/\b(don't|doesn't|didn't|haven't|hasn't) (have|got|see|want|need|know|eat|buy) some (money|time|friends|milk|water|questions|idea|food|books|bread)\b/i, '$1 $2 any $3', 'some'], [/\b(don't|doesn't|didn't) (like|want|know|see) neither\b/i, "$1 $2 either", 'doubleNeg'], [/\ba few (water|milk|money|time|sugar|salt|bread|rice|coffee|tea|information|help)\b/i, 'a little $1', 'much'], [/\ba little (friends|books|people|apples|students|days|questions|cars|words|minutes|eggs)\b/i, 'a few $1', 'much'],
  [/\bby car my\b/i, 'by my car', 'order'], [/\bI enjoyed at\b/i, 'I enjoyed myself at', 'pronoun'], [/\bso I do(?=[.!?]?$)/i, 'So do I', 'soDo'], [/^neither I (can|do|am|have)\b/i, 'Neither $1 I', 'soDo'], [/\bthis is the first time I (?:am |was )?(see|eat|visit|come)(?:ing)?\b/i, (_m, v) => `this is the first time I've ${first(verbPp(v))}`, 'perfect'],
  [/\b(I|we|they|you) (really )?like (swim|read|cook|dance|play|travel|sing|run|watch|draw|write|paint|listen|walk)\b/i, (_m, s, a, v) => `${s} ${a ?? ''}like ${verbIng(v)}`, 'gerund'],
  [/\b(for|with|to|from|about|of|at|like) (she|he|they|we)(?=[.!?,]?$)/i, (_m, p, s) => `${p} ${({ she: 'her', he: 'him', they: 'them', we: 'us' } as Record<string, string>)[s.toLowerCase()]}`, 'pronoun'], [/\bboth of (them|us|you) (is|was)\b/i, (_m, a, b) => `both of ${a} ${b === 'is' ? 'are' : 'were'}`, 'beAgr'], [/\bthere is too many\b/i, 'there are too many', 'thereAre'], [/\bbigger that\b/i, 'bigger than', 'than'],
  [/\b(want|wants|wanted|need|needs|needed|hope|decided|like|likes|love|loves|have|has|had|try|tried) to (learning|going|studying|speaking|playing|working|buying|visiting|doing|seeing|being|making|helping|reading|writing|eating|drinking|watching|living|becoming|getting|taking|knowing)\b/i, (_m, a, v) => `${a} to ${ING_BASE[v.toLowerCase()]}`, 'infinitive'],
  [/(?<!\b(?:how|too|so|not) )\bmany (homeworks?|housework|informations?|advices?|furnitures?|money|knowledge|equipments?|luggages?|news|traffic)\b/i, (_m, a) => `a lot of ${a === 'news' ? a : a.replace(/s$/, '')}`, 'much'], [/\b(suggested|suggests|suggest) (me|him|her|us|them) to ([a-z]+)/i, (_m, a, _o, v) => `${a} ${verbIng(v)}`, 'gerund'],
  [/\b((?:I|he|she|we|they|you|brother|sister|son|daughter|father|mother|friend) ?(?:am|is|are|'m|'s|'re)) (\d{1,2}|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty) years?(?=[.!?,]?$|[.,] )/i, '$1 $2 years old', 'age'], [/\b(go|goes|went|going|come|came|get|got) to (?:the|my) home\b/i, '$1 home', 'goHome'], [/\b(wait|waits|waited|waiting) (the|my|a|your|our|his|her) (bus|train|taxi|friend|teacher|plane|doctor|results?|answer|brother|sister|mother|father|parents|turn|call|lesson|holidays?|weekend)\b/i, '$1 for $2 $3', 'prep'],
  [/(^|\b(?:because|but|and|so|think|that|when|if|many|some|most|young|old|other|local) )(people|children|men|women) (likes|wants|needs|thinks|lives|goes|knows|says|loves|uses|eats|makes|takes|comes|gets|feels|prefers|speaks|spends|buys|believes)\b/i, (_m, a, p, v) => `${a}${p} ${/(?:goes)$/.test(v) ? 'go' : v.slice(0, -1)}`, 'agrBase'],
  [/\b(my|his|her|our|your|their|the|these|those) (parents|friends|brothers|sisters|students|children|people|teachers|boys|girls|men|women|dogs|cats|classmates|neighbours|cars|books) (lives|works|likes|goes|wants|plays|knows|speaks|comes|needs|studies|loves|thinks|makes|does|eats|drinks|sleeps)\b/i, (_m, a, b, v) => `${a} ${b} ${({ lives: 'live', works: 'work', likes: 'like', goes: 'go', has: 'have', wants: 'want', plays: 'play', knows: 'know', speaks: 'speak', comes: 'come', needs: 'need', studies: 'study', loves: 'love', thinks: 'think', makes: 'make', does: 'do', eats: 'eat', drinks: 'drink', sleeps: 'sleep' } as Record<string, string>)[v.toLowerCase()]}`, 'agrBase'],
  [/\ba (two|three|four|five|six|seven|eight|nine|ten) (?!hundred|thousand|year|hour|day|week|month|star|bed|minute)([a-z]+s)\b/i, '$1 $2', 'aPlural'], [/\b(everybody|everyone|somebody|someone|nobody) (know|like|want|love|need|think|say|go|come|live|work|speak|hate|understand)\b/i, (_m, a, v) => `${a} ${verbS(v)}`, 'everyone'],
  [/\b(more [a-z]+) then\b/i, '$1 than', 'than'], [/\b(I|you|we|they|he|she|it) (?:am|is|are|'m|'s|'re) (here|there|in [A-Za-z]+|at [a-z]+|ill|sick|married|busy|a [a-z]+) (since|for (?:a|two|three|four|five|six|ten|\d+|many) [a-z]+)/i, (_m, s, w, x) => `${s} ${/^(?:he|she|it)$/i.test(s) ? 'has' : 'have'} been ${w} ${x}`, 'perfectSince'],
  [/\bwould like that (you|he|she|they|we) ([a-z]+)/i, (_m, s, v) => `would like ${({ he: 'him', she: 'her', they: 'them', we: 'us', you: 'you' } as Record<string, string>)[s.toLowerCase()]} to ${v}`, 'wantTo'], [/\bwould you like (coming|going|drinking|eating|playing|having)\b/i, (_m, v) => `would you like to ${({ coming: 'come', going: 'go', drinking: 'drink', eating: 'eat', playing: 'play', having: 'have' } as Record<string, string>)[v.toLowerCase()]}`, 'infinitive'], [/^me and (\w+)\b/i, '$1 and I', 'pronoun'],
  [/\bi am agree\b/i, 'I agree', 'beBase'], [/\bhe is agree\b/i, 'he agrees', 'beBase'], [/\b(please send it|finish it|send it|do it|come back) until (monday|tuesday|wednesday|thursday|friday|saturday|sunday|tomorrow|\d)/i, '$1 by $2', 'by'],
]

export function checkSentence(source: string, W: Words): Checked {
  const fixes: Fix[] = []
  let clean = source.replace(/[‘’ʻʼ`´]/g, "'").trim()
  for (const [re, to, rule] of PATTERNS) {
    const m = re.exec(clean)
    if (!m) continue
    const right = typeof to === 'string' ? m[0].replace(re.source.startsWith('^') || /\$$/.test(re.source) ? new RegExp(re.source, re.flags) : re, to) : to(...(m as unknown as string[]))
    // Oxiri yoki boshiga bog'langan qoidalar butun gapda almashtiriladi.
    const next = typeof to === 'string' ? clean.replace(re, to) : clean.slice(0, m.index) + right + clean.slice(m.index + m[0].length)
    if (next === clean) continue
    fixes.push({ from: m[0].trim(), to: (typeof to === 'string' ? next.slice(m.index, m.index + m[0].length + next.length - clean.length) : right).trim().replace(/^./, c => (m.index ? c : c.toUpperCase())), rule })
    clean = m.index === 0 ? next[0].toUpperCase() + next.slice(1) : next
  }
  source = clean
  let t = tokenize(source)
  const n = () => t.length, at = (i: number) => t[i]?.l ?? ''
  const base = (w: string) => W.verb(w)?.base
  /** t[i..i+len) o'rniga yangi so'zlar. */
  const put = (i: number, len: number, to: string, rule: Rule | null) => {
    const old = t.slice(i, i + len), from = join(old).replace(/[.,!?;:]+$/, ''), end = old.at(-1)?.end ?? '', words = to ? to.split(' ') : []
    const cap = old[0] && /^[A-Z]/.test(old[0].w) && old[0].l !== 'i' && i === 0
    const next: Tok[] = words.map((w, k) => ({ w: cap && k === 0 ? w[0].toUpperCase() + w.slice(1) : w, l: w.toLowerCase(), end: k === words.length - 1 ? end : '' }))
    if (!words.length && end && t[i - 1]) t[i - 1].end += end
    t.splice(i, len, ...next)
    if (rule) fixes.push({ from, to: to || '—', rule })
  }
  const clauseEnd = (i: number) => { let j = i; while (j < n() && !/[.!?;,]/.test(t[j].end)) j++; return j }
  const skipAdv = (i: number) => { while (ADV.has(at(i))) i++; return i }
  const startsClause = (i: number) => i === 0 || /[.!?,;:"]/.test(t[i - 1].end) || /^(?:and|but|because|so|if|when|that|or|while|although|as|than|think|know|hope|say|said)$/.test(at(i - 1))
  const question = /\?\s*$/.test(source) || (WH.has(at(0)) || DO.has(at(0)) || MODAL.has(at(0)) || BE.has(at(0)))
  const isNoun = (w: string) => W.nouns.has(w), isPlural = (w: string) => !!W.singular(w) && !UNCOUNTABLE.has(w)
  const year = (w: string) => /^(?:1[89]|20)\d\d$/.test(w)

  // 0) Tushib qolgan apostrof va imlo
  for (let i = 0; i < n(); i++) {
    const w = at(i)
    if (NOAPOS[w] && !(w === 'im' && t[i].w === 'IM')) { const to = NOAPOS[w], from = t[i].w; const e = t[i].end; t.splice(i, 1, ...tokenize(to)); t[i + tokenize(to).length - 1].end = e; fixes.push({ from, to, rule: 'apostrophe' }); continue }
    if (MISSPELT[w] && w !== MISSPELT[w] && !W.byEn.has(w)) {
      const right = MISSPELT[w]
      put(i, 1, w === 'studing' ? 'studying' : w === 'comming' ? 'coming' : w === 'occured' ? 'occurred' : right, 'spelling')
    } else if (/^[a-z]{4,}$/.test(w) && !W.known(w) && !(i > 0 && /^[A-Z]/.test(t[i].w)) && !(i === 0 && /^[A-Z]/.test(t[i].w))) {
      const near = W.nearest(w, 1), inflected = near && [near.en, plural(near.en), verbS(near.en), verbPast(near.en), verbIng(near.en)].find(f => f === w)
      if (near && !inflected && (near.rank ?? 9999) < 3500) put(i, 1, near.en, 'spelling')
    }
  }
  if (fixes.length > Math.max(3, n() / 2)) return { fixed: source, fixes: [] }

  for (let i = 0; i < n(); i++) {
    const w = at(i), next = at(i + 1)
    // ── to be ──
    if (S3.has(w) || PL.has(w)) {
      const j = skipAdv(i + 1), v = at(j), subjStart = startsClause(i)
      if (BE.has(v) && !question) {
        const past = /^w/.test(v), not = /n't$/.test(v), right = w === 'i' && at(i - 1) !== 'and' ? (past ? 'was' : 'am') : S3.has(w) ? (past ? 'was' : 'is') : past ? 'were' : 'are'
        const stem = v.replace("n't", '')
        if (stem !== right && !(w === 'i' && stem === 'were' && t.slice(0, i).some(x => x.l === 'if' || x.l === 'wish')) && !(S3.has(w) && stem === 'were' && t.slice(0, i).some(x => /^(?:if|wish|though)$/.test(x.l))) && subjStart) put(j, 1, not && right !== 'am' ? right + "n't" : not ? 'am not' : right, 'beAgr')
      }
      // I am agree, I'm live in → be ortiqcha; hozir bo'layotgan bo'lsa -ing
      if (BE.has(v) && !/n't/.test(v)) {
        const neg = at(j + 1) === 'not', k = skipAdv(neg ? j + 2 : j + 1), x = at(k)
        if (W.isVerb(x, 'base') && !W.isVerb(x, 'pp') && !(x === 'like' && (w === 'it' || w === 'he' || w === 'she')) && (NOBE.has(x) || (!isNoun(x) && !W.adjs.has(x))) && x !== 'be' && !W.adjs.has(x)) {
          const now = (/^w/.test(v) && !NOBE.has(x)) || t.some(y => y.l === 'now' || y.l === 'moment' || y.l === 'currently'), pastBe = /^w/.test(v)
          if (now && !STATE.has(x)) put(k, 1, verbIng(x), 'beBase')
          else {
            const s3 = S3.has(w), verb = pastBe ? verbPast(x) : s3 ? verbS(x) : x
            const adverbs = t.slice(neg ? j + 2 : j + 1, k).map(y => y.w).join(' ')
            put(j, k - j + 1, neg ? `${pastBe ? "didn't" : s3 ? "doesn't" : "don't"} ${x}` : (adverbs ? adverbs + ' ' : '') + verb, 'beBase')
          }
        }
        // I'm boring → bored
        if (FEEL[at(k)] && (w === 'i' || w === 'we') && (k + 1 >= n() || t[k].end || PREP.has(at(k + 1)) || at(k + 1) === 'because' || at(k + 1) === 'when')) put(k, 1, FEEL[at(k)], 'feeling')
      }
    }
    if ((w === 'every' || w === 'each') && isPlural(next) && !t[i].end) { put(i + 1, 1, W.singular(next)!, 'everyone') }
    if (/^(?:everyone|everybody|someone|somebody|nobody|anybody|anyone|everything|news)$/.test(w) && /^(?:are|were|have|don't)$/.test(next) && !question) put(i + 1, 1, { are: 'is', were: 'was', have: 'has', "don't": "doesn't" }[next]!, 'everyone')
    if (/^(?:people|children|men|women|police)$/.test(w) && !t.slice(0, i).some(y => y.l === 'number' || y.l === 'of') && /^(?:is|was|has|doesn't)$/.test(next) && at(i - 1) !== 'of') put(i + 1, 1, { is: 'are', was: 'were', has: 'have', "doesn't": "don't" }[next]!, 'everyone')

    // ── there is / are ──
    if (w === 'there' && /^(?:is|are|was|were|isn't|aren't)$/.test(next)) {
      const k = i + 2, q = at(k), noun = [at(k), at(k + 1), at(k + 2)].find((x, d) => (d === 0 ? true : !t[k + d - 1]?.end) && (isPlural(x) || isNoun(x)))
      const many = (/^(?:many|several|two|three|four|five|six|seven|eight|nine|ten|some|a|lots)$/.test(q) || /^\d+$/.test(q) || isPlural(q)) && !!noun && isPlural(noun)
      const lot = q === 'a' && at(k + 1) === 'lot' && at(k + 2) === 'of' && (isPlural(at(k + 3)) || isPlural(at(k + 4)) || at(k + 3) === 'people')
      const manyWord = q === 'many' || (q === 'a' && at(k + 1) === 'lot' ? lot : q !== 'a' && many) || (/^(?:many|several|some|\d+|two|three)$/.test(q) && at(k + 1) === 'people')
      if (/^(?:is|was|isn't)$/.test(next) && manyWord) put(i + 1, 1, { is: 'are', was: 'were', "isn't": "aren't" }[next]!, 'thereAre')
      else if (/^(?:are|were)$/.test(next) && /^(?:a|an|one)$/.test(q) && at(k + 1) !== 'lot' && at(k + 1) !== 'few' && at(k + 1) !== 'number' && at(k + 1) !== 'couple' && at(k + 1) !== 'hundred') put(i + 1, 1, next === 'are' ? 'is' : 'was', 'thereAre')
    }

    // ── yordamchi fe'llardan keyin asosiy shakl ──
    if (DO.has(w) || MODAL.has(w)) {
      let k = i + 1
      if (at(k) === 'not') k++
      if (question && (S3.has(at(k)) || PL.has(at(k)))) {
        const s3 = S3.has(at(k))
        if (startsClause(i) || WH.has(at(i - 1))) { if (w === 'do' && s3) { if (/\?/.test(source) || i > 0) put(i, 1, 'does', 'doesnt') } else if (w === 'does' && !s3) put(i, 1, 'do', 'doesnt') }
        k++
      } else if (question && DET.has(at(k)) && (isNoun(at(k + 1)))) k += 2
      k = skipAdv(k)
      if (MODAL.has(w) && at(k) === 'to' && W.isVerb(at(k + 1), 'base')) put(k, 1, '', 'modalTo')
      const x = at(k), v = W.verb(x)
      if (w === 'did' && !question && /^(?:was|is|were)$/.test(x)) continue
      if (MODAL.has(w) && x === 'can' || (w === 'will' && x === 'can')) put(k, 1, 'be able to', 'auxBase')
      else if (v && !v.forms.has('base') && x !== 'left' && x !== 'better' && !(DO.has(w) && !/n't$/.test(w) && at(i + 1) !== 'not' && !question) && (v.forms.has('s') || v.forms.has('past') || (v.forms.has('pp') && !BE.has(x))) && !(isPlural(x) && !v.forms.has('past') && k > i + 1 && !S3.has(at(k - 1)) && !PL.has(at(k - 1)) && !/n't$/.test(w) && !MODAL.has(w))) put(k, 1, v.base, 'auxBase')
      else if (MODAL.has(w) && /^(?:is|are|am|was|were)$/.test(x)) put(k, 1, 'be', 'auxBase')
    }
    if ((S3.has(w) || PL.has(w) || (isNoun(w) && DET.has(at(i - 1)))) && !question) {
      const s3 = S3.has(w) || (isNoun(w) && !isPlural(w) && w !== 'people'), j = skipAdv(i + 1), v = at(j)
      if (v === "don't" && s3 && !PL.has(w) && w !== 'police' && !t[i].end) put(j, 1, "doesn't", 'doesnt')
      else if (v === "doesn't" && PL.has(w)) put(j, 1, "don't", 'doesnt')
      if (v === 'do' && at(j + 1) === 'not' && S3.has(w)) put(j, 1, 'does', 'doesnt')
    }

    // ── have + V3 ──
    if (w === 'is' && t[i].glue && ADV.has(next) && W.isVerb(at(i + 2), 'past') && !W.isVerb(at(i + 2), 'pp')) { put(i + 2, 1, first(verbPp(base(at(i + 2))!)), 'perfect') }
    if (/^(?:have|has|had|haven't|hasn't|hadn't)$/.test(w)) {
      const k = skipAdv(at(i + 1) === 'not' ? i + 2 : question && (S3.has(at(i + 1)) || PL.has(at(i + 1))) ? i + 2 : i + 1), x = at(k), v = W.verb(x)
      if (v && !v.forms.has('pp') && x !== 'to' && x !== 'travel' && !isNoun(x) && !W.adjs.has(x) && (v.forms.has('past') || (v.forms.has('base') && /n't$|^have$|^has$/.test(w) && (PL.has(at(i - 1)) || S3.has(at(i - 1)) || k > i + 1))) && !BE.has(x)) put(k, 1, first(verbPp(v.base)), 'perfect')
      if (/^(?:be|was|were)$/.test(x) && /^(?:have|has|had)$/.test(w)) put(k, 1, 'been', 'perfect')
    }
  }

  // ── ega va kesim moslashuvi ──
  for (let i = 0; i < n(); i++) {
    const w = at(i)
    if (!(S3.has(w) || PL.has(w)) || question || !startsClause(i)) continue
    if (/^(?:make|makes|made|let|lets|help|helps|helped|see|saw|watch|watched|hear|heard|suggest|suggested|insist|recommend|recommended|vital|essential|important)$/.test(at(i - 1)) || t.slice(0, i).some(x => /^(?:suggest|suggested|insist|insisted|recommend|recommended|vital|essential|wish|demand|demanded|imperative)$/.test(x.l))) continue
    const j = skipAdv(i + 1), x = at(j), v = W.verb(x)
    if (S3.has(w)) {
      if (x === 'have' && !(at(i - 1) === 'and')) { put(j, 1, 'has', 'haveAgr'); continue }
      if (v?.forms.has('base') && !v.forms.has('past') && !BE.has(x) && !MODAL.has(x) && !DO.has(x) && !PREP.has(x) && x !== 'to' && !(w === 'her')&& !(at(j) === 'like' && BE.has(at(j - 1)))) {
        // her work: "her" emas, faqat ega olmoshi; "it" + ot ehtimoli yo'q
        const past = t.some(y => y.l === 'yesterday' || y.l === 'ago')
        if (!past) put(j, 1, verbS(x), 'agrS')
      }
      if (x === 'do' && at(j + 1) !== 'not' && at(j + 1) !== 'n') put(j, 1, 'does', 'agrS')
    } else if (x === 'has') put(j, 1, 'have', 'haveAgr')
    else if (v?.forms.has('s') && !v.forms.has('base') && !BE.has(x) && !isPlural(x)) put(j, 1, v.base, 'agrBase')
    else if (v?.forms.has('s') && !v.forms.has('base') && !BE.has(x) && isPlural(x) && w === 'i') put(j, 1, v.base, 'agrBase')
  }
  // My brother work in a bank. / Ali work …
  if (!question && n() > 3) {
    let i = -1
    if (/^(?:my|his|her|our|your|their|the|this|that|every|each)$/.test(at(0))) { i = 1; if (W.adjs.has(at(1)) && !isNoun(at(1))) i = 2 } else if (/^[A-Z][a-z]*[^s]$/.test(t[0].w) && !W.known(at(0))) i = 0
    const subj = at(i), j = skipAdv(i + 1), x = at(j), v = W.verb(x)
    if (i >= 0 && (i === 0 || (isNoun(subj) && !isPlural(subj) && !/^(?:data|police|people|media|staff)$/.test(subj))) && !t[i].end && v?.forms.has('base') && !v.forms.has('past') && !BE.has(x) && !MODAL.has(x) && !DO.has(x) && !PREP.has(x) && !W.adjs.has(x)) {
      const after = at(j + 1), rest = t.slice(j + 1), other = rest.some((y, k) => BE.has(y.l) || MODAL.has(y.l) || DO.has(y.l) || (/^(?:has|had|have)$/.test(y.l)) || (W.isVerb(y.l, 's') && !isPlural(y.l) && k < 4) || (W.isVerb(y.l, 'past') && !W.isVerb(y.l, 'base') && k < 4))
      if (!other && (PREP.has(after) || DET.has(after) || after === 'me' || after === 'him' || after === 'us' || after === 'them' || W.advs.has(after) || CAPS[after] || (!isNoun(x) && x !== 'like') || x === 'like') && x !== 'have') put(j, 1, verbS(x), 'agrS')
    }
    if (i > 0 && isNoun(subj) && !isPlural(subj) && subj !== 'people' && x === 'have' && !t[i].end) put(j, 1, 'has', 'haveAgr')
    if (i > 0 && isPlural(subj) && /^(?:is|was|has)$/.test(x) && !t[i].end && at(i - 1) !== 'each' && !UNCOUNTABLE.has(subj)) put(j, 1, { is: 'are', was: 'were', has: 'have' }[x]!, 'beAgr')
  }

  // ── vaqt bilan bog'liq ──
  const ago = t.some(x => /^(?:said|believed|thought|if|than|as|would|could|should|might|must)$/.test(x.l)) ? -1 : t.findIndex((x, i) => x.l === 'yesterday' || x.l === 'ago' || (x.l === 'last' && /^(?:week|month|year|night|summer|winter|monday|sunday|friday|saturday|tuesday|wednesday|thursday|weekend)$/.test(at(i + 1)) && at(i - 1) !== 'the') || (x.l === 'in' && year(at(i + 1)) && Number(at(i + 1)) < 2026))
  if (ago >= 0) {
    for (let i = 0; i < n(); i++) {
      const have = at(i)
      if (/^(?:have|has|haven't|hasn't)$/.test(have) && !t.some(x => x.l === 'since')) {
        const k = skipAdv(at(i + 1) === 'not' ? i + 2 : i + 1), v = W.verb(at(k))
        if (v?.forms.has('pp') && !t.slice(i, ago).some(x => /[.;]/.test(x.end)) && !/^(?:in)$/.test(at(ago))) { put(i, k - i + 1, /n't/.test(have) || at(i + 1) === 'not' ? "didn't " + v.base : v.base === 'be' ? (have === 'has' || at(i - 1) === 'i' ? 'was' : 'were') : first(verbPast(v.base)), 'perfectTime'); break }
      }
    }
    if (at(ago) !== 'in' && !question) for (let i = 0; i < n(); i++) {
      if (!(S3.has(at(i)) || PL.has(at(i)))) { if (!(at(i) === 'and' && i > 0)) continue }
      const j = skipAdv(i + 1), x = at(j), v = W.verb(x)
      if (at(i) === 'and' && !(v && v.forms.has('base') && !v.forms.has('past') && !isNoun(x) || (v && /^(?:buy|go|eat|play|cook|drink|watch|visit|read)$/.test(v.base) && v.forms.has('base') && !v.forms.has('past')))) continue
      if (v && (v.forms.has('base') || v.forms.has('s')) && !v.forms.has('past') && !MODAL.has(x) && !DO.has(x) && !t.slice(Math.min(i, ago), Math.max(i, ago)).some(y => /[.;]/.test(y.end))) put(j, 1, v.base === 'be' ? (S3.has(at(i)) || at(i) === 'i' ? 'was' : 'were') : first(verbPast(v.base)), 'pastTime')
    }
  }
  for (let i = 0; i < n(); i++) {
    if (at(i) !== 'since' && at(i) !== 'for') continue
    const a = at(i + 1), b = at(i + 2), dur = UNITS.has(W.singular(b) ?? b) && (NUM[a] !== undefined || /^\d+$/.test(a) || a === 'a' || a === 'one' || a === 'an'), many = /^(?:many|several|few)$/.test(a) && UNITS.has(W.singular(b) ?? b)
    if (at(i) === 'since' && (dur || many) && at(i + 3) !== 'ago') put(i, 1, 'for', 'sinceFor')
    else if (at(i) === 'for' && (year(a) || (POINTS.has(a) && a !== 'then' && a !== 'morning' && !DAY.has(a) && !MONTH.has(a) && a !== 'childhood')) && t.some(x => /^(?:have|has|been)$/.test(x.l))) put(i, 1, 'since', 'sinceFor')
    if (at(i) === 'since' || ((dur || many) && at(i) === 'for')) for (let k = 0; k < i; k++) {
      if (!(S3.has(at(k)) || PL.has(at(k))) || !startsClause(k)) continue
      const j = skipAdv(k + 1), x = at(j), v = W.verb(x), have = S3.has(at(k)) ? 'has' : 'have'
      if (/^(?:live|lives|know|knows|work|works|study|studies|learn|learns)$/.test(x) && v) put(j, 1, `${have} ${first(verbPp(v.base))}`, 'perfectSince')
      else if (/^(?:am|is|are)$/.test(x) && at(i) === 'since') { const ing = at(j + 1); if (W.isVerb(ing, 'ing')) put(j, 1, have + ' been', 'perfectSince') }
      break
    }
  }
  // If it will rain → If it rains
  for (let i = 0; i < n(); i++) if (/^(?:if|when|unless|until)$/.test(at(i)) && !question) {
    const e = clauseEnd(i), k = t.findIndex((x, j) => j > i && j <= Math.min(e, i + 5) && x.l === 'will'), later = t.slice(e + 1).some(x => x.l === 'will' || x.l === "won't") || t.slice(0, i).some(x => x.l === 'will' || x.l === "won't")
    if (k > 0 && later && (S3.has(at(k - 1)) || PL.has(at(k - 1)) || isNoun(at(k - 1)))) { const v = at(k + 1), s3 = S3.has(at(k - 1)) || (isNoun(at(k - 1)) && !isPlural(at(k - 1))); put(k, 2, v === 'be' ? (s3 ? 'is' : at(k - 1) === 'i' ? 'am' : 'are') : s3 ? verbS(v) : v, 'ifWill') }
  }

  // ── fe'ldan keyingi shakl ──
  for (let i = 0; i < n(); i++) {
    const b = base(at(i)), x = at(i + 1)
    if (!b || t[i].end || (isNoun(at(i)) && (DET.has(at(i - 1)) || W.adjs.has(at(i - 1))))) continue
    if (GER.has(b) && x === 'to' && W.isVerb(at(i + 2), 'base') && !(b === 'keep' || b === 'mind' || b === 'miss' || b === 'practice')) put(i + 1, 2, verbIng(at(i + 2)), 'gerund')
    else if (GER.has(b) && W.isVerb(x, 'base') && !isNoun(x) && b !== 'keep' && b !== 'suggest' && b !== 'mind') put(i + 1, 1, verbIng(x), 'gerund')
    if (INF.has(b) && W.isVerb(x, 'ing') && !isNoun(x) && b !== 'need' && b !== 'plan' && b !== 'learn') put(i + 1, 1, 'to ' + base(x), 'infinitive')
    if (/^(?:want|decide|hope|plan|need|agree|refuse|promise)$/.test(b) && W.isVerb(at(i), at(i) === b ? 'base' : 's') && W.isVerb(x, 'base') && x !== 'to' && !isNoun(x) && !W.adjs.has(x) && !PREP.has(x) && !MODAL.has(x) && x !== b && b !== 'need' && t[i + 1]?.l !== 'to' && !fixes.some(f => f.rule === 'infinitive' && f.to === 'to ' + x)) put(i + 1, 1, 'to ' + x, 'infinitive')
    else if (/^(?:want|wants|need|needs)$/.test(at(i)) && /^(?:go|play|visit|buy|eat|read|be|become|see|learn|know|speak)$/.test(x)) put(i + 1, 1, 'to ' + x, 'infinitive')
    if (b === 'look' && x === 'forward' && at(i + 2) === 'to' && W.isVerb(at(i + 3), 'base') && !isNoun(at(i + 3)) || (b === 'look' && x === 'forward' && at(i + 2) === 'to' && /^(?:see|meet|hear|visit|work|travel)$/.test(at(i + 3)))) put(i + 3, 1, verbIng(at(i + 3)), 'gerund')
    if (b === 'look' && x === 'forward' && at(i + 2) !== 'to' && W.isVerb(at(i + 2), 'ing')) put(i + 2, 1, 'to ' + at(i + 2), 'prep')
    if (/^(?:tell|told)$/.test(at(i)) && x === 'to' && /^(?:me|him|her|us|them|you)$/.test(at(i + 2))) put(i + 1, 1, '', 'tell')
    if (/^(?:say|says|said)$/.test(at(i)) && /^(?:me|him|us|them)$/.test(x)) put(i, 1, { say: 'tell', says: 'tells', said: 'told' }[at(i)]!, 'tell')
    if (/^(?:explain|explained|explains|describe|described)$/.test(at(i)) && /^(?:me|him|us|them)$/.test(x)) { const who = at(i + 1), e = Math.min(clauseEnd(i), n() - 1); if (e > i + 1) { const tail = t[e].end; t[e].end = ''; put(i + 1, 1, '', null); t.splice(e, 0, { w: 'to', l: 'to', end: '' }, { w: who, l: who, end: tail }); fixes.push({ from: `${at(i)} ${who} …`, to: `${at(i)} … to ${who}`, rule: 'prep' }) } }
    if (/^(?:make|makes|made)$/.test(at(i)) && /^(?:homework|housework|sport|exercises?)$/.test(at(i + 1) === 'my' || at(i + 1) === 'the' || at(i + 1) === 'his' || at(i + 1) === 'her' ? at(i + 2) : x)) put(i, 1, { make: 'do', makes: 'does', made: 'did' }[at(i)]!, 'doMake')
    if (/^(?:do|does|did)$/.test(at(i)) && /^(?:mistakes?|decisions?|noise|friends|money)$/.test(/^(?:a|many|some|the|my|two)$/.test(x) ? at(i + 2) : x)) put(i, 1, { do: 'make', does: 'makes', did: 'made' }[at(i)]!, 'doMake')
    if (/^(?:go|goes|went|going)$/.test(at(i)) && x === 'to' && at(i + 2) === 'home') put(i + 1, 1, '', 'goHome')
    if (/^(?:come|comes|came|get|gets|got)$/.test(at(i)) && x === 'to' && at(i + 2) === 'home') put(i + 1, 1, '', 'goHome')
  }

  for (let i = 0; i < n(); i++) {
    const w = at(i), next = at(i + 1)
    // ── predloglar ──
    const np = NEXTPREP[w]
    if (np && !t[i].end && next) {
      if (PREP.has(next) && next !== np[0] && !np[1]?.test(next) && !(w === 'married' && /^(?:in|for|at|on|by|before|after)$/.test(next)) && !(w === 'interested' && /^(?:by|to)$/.test(next)) && !(w === 'full' && next !== 'with') && !(w === 'listening' && next !== 'at')) put(i + 1, 1, np[0], 'prep')
      else if (/^listen/.test(w) && !PREP.has(next) && !np[1]?.test(next) && (DET.has(next) || isNoun(next) || /^(?:me|him|us|them|it)$/.test(next)) && w !== 'listening') put(i + 1, 1, 'to ' + t[i + 1].w, 'prep')
    }
    if (/^(?:good|bad)$/.test(w) && next === 'in' && (W.isVerb(at(i + 2), 'ing') || /^(?:english|maths?|mathematics|football|sport|tennis|chess|cooking|languages|history|physics|chemistry|biology)$/.test(at(i + 2)))) put(i + 1, 1, 'at', 'prep')
    if (/^(?:arrive|arrives|arrived)$/.test(w) && next === 'to') { const p = at(i + 2), place = p === 'the' || p === 'my' || p === 'a' ? at(i + 3) : p; put(i + 1, 1, COUNTRY.has(place) || /^(?:city|country|town|village)$/.test(place) || /^[A-Z]/.test(t[i + 2]?.w ?? '') ? 'in' : 'at', 'prep') }
    if (DIRECT[w] && DIRECT[w].test(next) && !(/^(?:phone|answer|visit|reach|lack)$/.test(w) && !PL.has(at(i - 1)) && !MODAL.has(at(i - 1)) && !DO.has(at(i - 1)) && at(i - 1) !== 'to') && !(w === 'answer' && (DET.has(at(i - 1)) || at(i - 1) === 'right')) && !(w === 'visit' && (DET.has(at(i - 1)) || W.adjs.has(at(i - 1)))) && !(w === 'enter' && next === 'in' && at(i + 2) !== 'the') && !(w === 'lack' && (DET.has(at(i - 1)) || isNoun(at(i - 1)) || !PL.has(at(i - 1)))) && !(w === 'reach' && /^(?:to)$/.test(next) && at(i - 1) === 'the') && at(i - 1) !== 'married') put(i + 1, 1, '', 'noPrep')
    if (/^(?:wait|waits|waited|waiting)$/.test(w) && /^(?:me|him|us|them|you)$/.test(next)) put(i + 1, 1, 'for ' + t[i + 1].w, 'prep')
    // ── vaqt predloglari ──
    if (/^(?:in|at)$/.test(w) && DAY.has(next) && !t[i].end) put(i, 1, 'on', 'timePrep')
    if (/^(?:on|at)$/.test(w) && (MONTH.has(next) && !/^\d/.test(at(i + 2)) || (year(next) && w === 'on') || (w === 'at' && year(next)))) put(i, 1, 'in', 'timePrep')
    if (/^(?:in|on)$/.test(w) && /^\d{1,2}(?::\d\d)?$/.test(next) && /^(?:o'clock|am|pm|a|p)$/.test(at(i + 2))) put(i, 1, 'at', 'timePrep')
    if (/^(?:at|on)$/.test(w) && next === 'the' && /^(?:morning|afternoon|evening)$/.test(at(i + 2)) && at(i + 3) !== 'of') put(i, 1, 'in', 'timePrep')
    if (/^(?:at|in)$/.test(w) && /^(?:morning|evening|afternoon)$/.test(next) && !t[i].end) put(i, 1, 'in the', 'timePrep')
    if (w === 'in' && next === 'night') put(i, 1, 'at', 'timePrep')
    if (w === 'the' && COUNTRY.has(next) && !isNoun(at(i + 2)) && !W.adjs.has(at(i + 2))) put(i, 1, '', 'country')
    // ── a / an, sanaladigan va sanalmaydigan ──
    if (/^[a-z]+s$/.test(w) && UNCOUNTABLE.has(w.slice(0, -1)) && !/^(?:waters|times|works|hairs|experiences|foods|fruits|travels|papers|helps|loves|coffees|teas|cheeses|snows|rains|news)$/.test(w) && !W.isVerb(w, 's')) {
      const one = w.slice(0, -1), be = at(i + 1); put(i, 1, one, 'uncount')
      if (/^(?:are|were|have)$/.test(be)) put(i + 1, 1, { are: 'is', were: 'was', have: 'has' }[be]!, null)
    } else if (w === 'homeworks' || w === 'houseworks' || w === 'informations' || w === 'advices' || w === 'furnitures' || w === 'knowledges') put(i, 1, w.slice(0, -1), 'uncount')
    if ((w === 'a' || w === 'an') && !t[i].end && next) {
      const k = W.adjs.has(next) && !isNoun(next) ? i + 2 : i + 1, noun = at(k)
      if (/^(?:advice|information|furniture|homework|housework|luggage|baggage|equipment|news|progress|weather|bread|money|traffic|knowledge|research)$/.test(noun) && !isNoun(at(k + 1))) { put(i, 1, k > i + 1 || /^(?:advice|information|news|furniture|luggage|bread)$/.test(noun) ? (noun === 'weather' || noun === 'progress' ? '' : 'some') : '', 'uncount') }
      else if (isPlural(noun) && !W.isVerb(noun, 's') && noun !== 'few' && !isNoun(at(k + 1)) && !isNoun(noun)) put(i, 1, '', 'aPlural')
      else if (/^[a-z]/.test(next) && !/^[A-Z]{2,}$/.test(t[i + 1].w) && !/-/.test(next) && article(next) !== w && !(w === 'a' && t[i].w === 'A' && i > 0) && next.length > 1) put(i, 1, article(next), 'an')
    }
    const many = NUM[w] ?? (/^\d+$/.test(w) && Number(w) > 1 && !year(w) ? Number(w) : 0)
    if (many > 1 && !t[i].end && next) {
      const k = W.adjs.has(next) && !isNoun(next) ? i + 2 : i + 1, noun = at(k)
      if (UNCOUNTABLE.has(noun) && !(noun === 'english' && isPlural(at(k + 1))) && w === 'many' && !isPlural(noun) && !/^(?:time|work|fruit|experience|travel|hair|help|love|paper)$/.test(noun)) put(i, 1, at(i - 1) === 'how' || at(i - 1) === 'too' || at(i - 1) === 'so' || t.some(x => /n't$|^not$/.test(x.l)) ? 'much' : 'a lot of', 'much')
      else if (isNoun(noun) && !isPlural(noun) && !UNCOUNTABLE.has(noun) && plural(noun) !== noun && !/s$/.test(noun) && !/^(?:ice|guitar|music|computer|football)$/.test(noun) && !/^(?:clothes|past|tourist|half|safety|cattle|staff|sports|student|summer|winter|city|family|school|college|university|health|music|business)$/.test(noun + (isNoun(at(k + 1)) || isPlural(at(k + 1)) ? '' : '_')) && !/^(?:cattle|clothes|past|safety)$/.test(noun) && !isNoun(at(k + 1)) && at(k + 1) !== 'of' && !/^(?:people|hundred|thousand|million|percent|euro|pm|am|o'clock|dozen|pair|both|all|us|them|half)$/.test(noun) && !(/^(?:both|few|those|these)$/.test(w) && W.isVerb(noun, 'base')) && !(/^\d/.test(w) && (t[i].w.includes(':') || /^(?:at|january|february|march|april|may|june|july|august|september|october|november|december|chapter|room|page|number|unit|bus|task|part)$/.test(at(i - 1)))) && !/-/.test(t[i + 1]?.w ?? '')) {
        if (!(w !== 'many' && UNITS.has(noun) && W.adjs.has(at(k + 1)) && at(k + 1) !== 'old')) put(k, 1, plural(noun), 'plural')
      }
    }
    if (w === 'much' && isPlural(next) && !UNCOUNTABLE.has(next)) put(i, 1, 'many', 'much')
    else if (w === 'much' && next === 'people') put(i, 1, 'many', 'much')
    // ── qiyosiy daraja ──
    if (w === 'more' && /^(?:better|worse|bigger|smaller|taller|older|younger|easier|faster|cheaper|longer|shorter|higher|happier|colder|hotter|stronger|richer|cleaner|nicer|safer|warmer|slower|later|earlier|larger|harder|wider|prettier|funnier|busier|heavier)$/.test(next)) put(i, 1, '', 'compare')
    if (w === 'most' && (W.adjs.has(next.replace(/i?est$/, m => (m[0] === 'i' ? 'y' : ''))) && /est$/.test(next) && next !== 'honest' || W.adjs.has(next.replace(/st$/, '')) && /est$/.test(next) && next !== 'honest' || /^(?:best|worst|biggest|smallest|tallest|oldest|youngest|easiest|fastest|cheapest|longest|shortest|highest|happiest|coldest|hottest|strongest|richest|nicest|largest|hardest)$/.test(next))) put(i, 1, '', 'compare')
    if ((w === 'more' || w === 'most') && /^(?:good|bad|big|small|tall|old|young|easy|fast|cheap|long|short|high|happy|cold|hot|strong|rich|clean|nice|large)$/.test(next) && !isNoun(at(i + 2)) && at(i + 2) !== 'and') put(i, 2, w === 'more' ? compare(next)[0] : compare(next)[1].replace('the ', ''), 'compare')
    if (next === 'then' && /(?:er|worse|more \w+|less)$/.test(w) && w !== 'after' && w !== 'other' && w !== 'never' && w !== 'over' && w !== 'dinner' && (W.adjs.has(w.replace(/er$/, '')) || /^(?:better|worse|bigger|easier|happier|older|taller|faster|less|cheaper)$/.test(w))) put(i + 1, 1, 'than', 'than')
    // ── boshqa ──
    if (w === 'very' && /^(?:like|likes|love|loves|enjoy|want|wants|hate)$/.test(next)) put(i, 1, 'really', 'veryLike')
    if (/^(?:i|he|she|we|they|you)$/.test(w) && next === 'born' && !BE.has(at(i - 1))) put(i + 1, 1, (w === 'i' || S3.has(w) ? 'was' : 'were') + ' born', 'born')
    if (/^(?:am|is|are)$/.test(w) && next === 'born' && (at(i + 2) === 'in' || at(i + 2) === 'on')) put(i, 1, w === 'are' ? 'were' : 'was', 'born')
    if (MANNER.has(w)) { const k = at(i + 1) === 'very' || at(i + 1) === 'so' || at(i + 1) === 'really' ? i + 2 : CAPS[at(i + 1)] || isNoun(at(i + 1)) ? (at(i + 2) === 'very' || at(i + 2) === 'so' ? i + 3 : i + 2) : i + 1, a = at(k); if (W.adjs.has(a) && toAdverb(a) !== a && !W.advs.has(a) && !/-|^(?:underground|upstairs|abroad|online|alone|together|daily|outside|inside|part-time|full-time|friendly|lonely|loud|left|right|free|deep|high|low|clean|straight)$/.test(a) && (k === n() - 1 || t[k].end) && !isNoun(a)) put(k, 1, toAdverb(a), 'adverb'); else if (a === 'good' && (k === n() - 1 || t[k].end)) put(k, 1, 'well', 'adverb') }
    if (/^(?:don't|doesn't|didn't|can't|won't|haven't|never)$/.test(w)) { const k = t.findIndex((x, j) => j > i && j <= clauseEnd(i) && /^(?:nothing|nobody|nowhere|no-one)$/.test(x.l)); if (k > 0) put(k, 1, { nothing: 'anything', nobody: 'anybody', nowhere: 'anywhere', 'no-one': 'anyone' }[at(k)]!, 'doubleNeg') }
    if (/^(?:have|has)$/.test(w) && /^\d+$|^(?:ten|eleven|twelve|fifteen|sixteen|eighteen|twenty|thirty)$/.test(next) && at(i + 2) === 'years' && (i + 2 === n() - 1 || at(i + 3) === 'old') && /^(?:i|he|she|we|they)$/.test(at(i - 1))) { const be = at(i - 1) === 'i' ? 'am' : S3.has(at(i - 1)) ? 'is' : 'are'; put(i, at(i + 3) === 'old' ? 4 : 3, `${be} ${t[i + 1].w} years old`, 'age') }
    if (w === 'its' && (W.adjs.has(next) || /^(?:a|an|the|not|very|raining|snowing|time|my)$/.test(next)) && startsClause(i) && !isNoun(at(i + 2))) put(i, 1, "it's", 'its')
    if (w === 'your' && /^(?:welcome|right|wrong|late)$/.test(next) && (i + 1 === n() - 1 || t[i + 1].end)) put(i, 1, "you're", 'its')
  }

  // ── tushib qolgan to be / artikl ──
  for (let i = 0; i < n(); i++) {
    const w = at(i), next = at(i + 1)
    if ((S3.has(w) || PL.has(w)) && startsClause(i) && !t[i].end && next && !question) {
      const be = w === 'i' ? 'am' : S3.has(w) ? 'is' : 'are', very = next === 'very' || next === 'so' || next === 'not' || next === 'too', k = very ? i + 2 : i + 1, x = at(k)
      if ((W.adjs.has(x) && !W.verb(x) && !W.advs.has(x) && (k === n() - 1 || t[k].end || PREP.has(at(k + 1)) || /^(?:and|because|but|to)$/.test(at(k + 1)))) || (W.isVerb(next, 'ing') && !very) || (/^(?:a|an)$/.test(next) && isNoun(at(i + 2)) && i === 0) || (next === 'from' && /^[A-Z]/.test(t[i + 2]?.w ?? '')) || (JOB.has(next) && i + 1 >= n() - 1)) { if (JOB.has(next) && W.isVerb(next, 'base')) continue; t.splice(i + 1, 0, { w: be, l: be, end: '' }); fixes.push({ from: w === 'i' ? 'I ' + next : `${w} ${next}`, to: `${w === 'i' ? 'I' : w} ${be} ${next}`, rule: 'missingBe' }) }
    }
  }
  for (let i = 0; i < n(); i++) {
    const w = at(i), k = i + 1 + (at(i + 1) === 'not' ? 1 : 0), noun = W.adjs.has(at(k)) && !JOB.has(at(k)) && !isNoun(at(k)) && JOB.has(at(k + 1)) ? at(k + 1) : at(k)
    if (/^(?:am|is|was|be|become|became)$/.test(w) && JOB.has(noun) && (S3.has(at(i - 1)) || at(i - 1) === 'i' || isNoun(at(i - 1)) || at(i - 1) === 'to' || at(i - 1) === 'will') && at(k) !== 'a' && !t[i].end && !isNoun(at(k + (noun === at(k) ? 1 : 2)))) {
      const a = article(at(k)); t.splice(k, 0, { w: a, l: a, end: '' }); fixes.push({ from: noun, to: `${a} ${at(k + 1) === noun ? noun : at(k + 1) + ' ' + noun}`, rule: 'job' })
    }
  }

  // ── so'roq tartibi: Where you live? ──
  if (/\?\s*$/.test(source) || WH.has(at(0))) {
    const i = WH.has(at(0)) ? (at(0) === 'how' && /^(?:much|many|long|often|old|far|well)$/.test(at(1)) ? (/^(?:much|many)$/.test(at(1)) && (isNoun(at(2)) || isPlural(at(2)) || at(2) === 'people') ? 3 : 2) : at(0) === 'what' && isNoun(at(1)) && !S3.has(at(1)) && !PL.has(at(1)) ? 2 : 1) : -1, s = at(i), asked = /\?\s*$/.test(source)
    if (i > 0 && (S3.has(s) || PL.has(s)) && asked && !/^(?:who|whose)$/.test(at(0))) {
      const x = at(i + 1), v = W.verb(x)
      if (/^(?:am|is|are|was|were)$/.test(x) && !t[i + 1].glue) put(i, 2, `${x} ${s === 'i' ? 'I' : s}`, 'question')
      else if (MODAL.has(x)) put(i, 2, `${x} ${s === 'i' ? 'I' : s}`, 'question')
      else if (v && !DO.has(x)) put(i, 2, `${v.forms.has('past') && !v.forms.has('base') ? 'did' : S3.has(s) ? 'does' : 'do'} ${s === 'i' ? 'I' : s} ${v.base}`, 'question')
    }
  }

  // Bosh harflar jim tuzatiladi.
  t.forEach((x, i) => { if (x.l === 'i') x.w = 'I'; else if (CAPS[x.l]) x.w = CAPS[x.l]; else if (i === 0 || /[.!?]/.test(t[i - 1].end)) x.w = x.w[0].toUpperCase() + x.w.slice(1) })
  return { fixed: join(t), fixes }
}
const first = (s: string) => s.split('/')[0]
