// Cambridge parser regression test on an OCR-like sample (own text, same layout as
// a Cambridge Reading test: heading-list task before passage 2, page numbers,
// "Reading Passage 1 below" inside sentences, OCR noise).
// Run: node scripts/test-cambridge-parser.mjs
import { build } from 'esbuild'
import { pathToFileURL } from 'node:url'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import assert from 'node:assert/strict'

const out = join(tmpdir(), `cambridge-parser-${Date.now()}.mjs`)
await build({ entryPoints: ['src/lib/cambridgeParser.ts'], bundle: true, format: 'esm', platform: 'node', outfile: out, logLevel: 'error' })
const { parseCambridgeReading, parseCambridgeListening, parseAnswerKeys, expandAlternatives } = await import(pathToFileURL(out).href)

const q = (from, to, prefix = '') => Array.from({ length: to - from + 1 }, (_, i) => `${from + i} ${prefix}statement number ${from + i} about the text`).join('\n')

const sample = `Cambridge IELTS 99 Academic
Test 1
LISTENING
SECTION 1 Questions 1-10
1 name of the hotel
READING
READING PASSAGE 1
You should spend about 20 minutes on Questions 1-13, which are based on
Reading Passage 1 below.
| River Wells
¢ A long time ago, wells were the centre of life in dry villages.
i People walked for hours to reach them, and the water shaped every
festival, market and family story in the region for many centuries.
Today engineers study the old wells to learn how to save water in cities.
14
Questions 1-5
Do the following statements agree with the information given in Reading Passage 1?
TRUE if the statement agrees with the information
FALSE if the statement contradicts the information
NOT GIVEN if there is no information on this
${q(1, 5)}
Questions 6-8
Complete the notes below.
Choose ONE WORD ONLY from the passage for each answer.
6
the wells were built near ............
${q(7, 8)}
Questions 9-13
Complete the table below.
Well | Location | Feature
Old well | near the 9 ........... | deep steps used in 1995
New well | 10 ........ | 11 ........... water
Town well | 12 | carvings of 13 ……

15
READING PASSAGE 2
You should spend about 20 minutes on Questions 14-26, which are based on Reading
Passage 2 below.
Questions 14-21
Reading Passage 2 has nine paragraphs, A-I.
Choose the correct heading for paragraphs A-E and G-I from the list of headings below.
List of Headings
i Early problems
ii A new method
iii The rising cost of travelling by air for families with small children
iv Results of a trial that compared day trains with night trains in winter
${q(14, 18, 'Paragraph ')}
Example Answer
Paragraph F vi
vii How passengers felt about sleeping on a moving train during long trips
viii Why governments stopped paying for night trains in the last century
${q(19, 21, 'Paragraph ')}
Night Trains
A Night trains were once the fastest way to cross the country and many people
remember the long journeys, the small beds and the tea served at dawn by the staff.
B Later, cheap flights replaced them, but rising prices brought travellers back again.
Questions 22-26
Choose the correct letter, A, B, C or D.
${q(22, 26)}
READING PASSAGE 3
You should spend about 20 minutes on Questions 27-40, which are based on Reading
Passage 3 below.
Sleep and Memory
Researchers have long argued that sleep helps memory, and new studies show how the brain
replays the day's events at night. Volunteers who slept after learning remembered more.
Questions 27-40
Complete the summary below.
${q(27, 40)}
41
WRITING
WRITING TASK 1
`

const t = parseCambridgeReading({ fullText: sample }, 1)
for (const p of t.parts) console.log(`Part ${p.partNum} · ${p.title} · ${p.questions.length} questions · range ${p.questionRange}`)
console.log('warnings:', t.warnings)

assert.equal(t.module, 'AC')
assert.deepEqual(t.parts.map(p => p.partNum), [1, 2, 3], 'each passage is one part')
assert.deepEqual(t.parts.map(p => p.questions.length), [13, 13, 14], 'question counts')
assert.deepEqual(t.parts.map(p => p.questionRange), [[1, 13], [14, 26], [27, 40]])
assert.equal(t.parts[0].title, 'River Wells')
assert.equal(t.parts[1].title, 'Night Trains')
assert.equal(t.parts[2].title, 'Sleep and Memory')
assert.ok(t.parts[1].passage.includes('cheap flights'), 'passage 2 found after the heading list')
assert.ok(!t.parts[1].passage.includes('The cost of change'), 'heading list is not passage text')
assert.equal(t.parts[0].questions[5].num, 6)
assert.ok(t.parts[0].questions[5].prompt.includes('built near'), 'bare number line takes the next line as prompt')
assert.equal(t.parts[0].questions[0].kind, 'tfng')
assert.equal(t.parts[1].questions[0].kind, 'heading_match')
assert.equal(t.parts[1].questions[8].kind, 'mcq')
assert.equal(t.warnings.filter(w => !w.startsWith('Answer key')).length, 0, 'no warnings on a clean sample')

// A missing question is reported instead of silently shrinking the count.
const broken = sample.replace('20 Paragraph statement number 20 about the text\n', '')
const tb = parseCambridgeReading({ fullText: broken }, 1)
assert.ok(tb.warnings.some(w => w.includes('missing 20')), 'missing question is reported')
assert.equal(t.parts[0].questions[8].kind, 'table_completion')
assert.equal(t.parts[0].questions.map(q => q.num).join(','), '1,2,3,4,5,6,7,8,9,10,11,12,13')

// Real scanned-book layout (own text): a contents page that says "Reading",
// running headers, page numbers and a watermark on every page, a stamp next
// to the passage 3 heading, a page number inside the question range right
// before questions 19-21, a summary task written as prose, "Questions 10 and
// 11" (choose TWO), and a table whose cell numbers OCR lost.
const P = '\n\f\n'
const prose = (s) => `${s} is described in this long paragraph so the parser can tell it apart from tasks,\nand it keeps going with more words about the topic for several lines of the page.\nResearchers wrote more about it in later years and many readers found it useful.`
const book = [
  'Contents\nIntroduction 4\nTest 1 9\nListening\nReading\nWriting\nSpeaking',
  'Test 1\nLISTENING\nPART 1 Questions 1-10\n1 the name of the street',
  'Test 1\nREADING\nREADING PASSAGE 1\nYou should spend about 20 minutes on Questions 1-13, which are based on Reading\nPassage 1 below.\nCity Bees\n' + prose('Keeping bees on roofs') + '\n15',
  'Reading\nQuestions 1-9\nComplete the table below.\nChoose ONE WORD ONLY from the passage for each answer.\nHive | Place | Note\nRoof | 1 .......... | old\nPark | e 3...... | big\nquiet bees | 4 ........ | 5 ........\n6 ........ near the 7 ......\n8 ........ | 9 ........\n16',
  'Test 1\nQuestions 10 and 11\nChoose TWO letters, A-E.\nWhich TWO reasons for keeping bees are mentioned in\nthe first paragraph of the passage?\nA honey\nB money\nC flowers\nQuestions 12 and 13\nChoose TWO letters, A-E.\nWhich TWO problems does the writer mention?\nA rain\nB wind\n->Qp. 120] 17\n@some_library',
  'Reading\nREADING PASSAGE 2\nYou should spend about 20 minutes on Questions 14-26, which are based on Reading\nPassage 2 below.\nOld Maps\n' + prose('Drawing maps by hand'),
  'Test 1\nQuestions 14-18\nWhich paragraph contains the following information?\n14 a first item\n15 a second item\n16 a third item\n17 a fourth item\n18 a fifth item\n22',
  'Reading\nQuestions 19-21\nMatch each map with the correct maker, A, B or C.\n19 a map of the coast\n20 a map of the hills\n21 a map of the town\n23',
  'Test 1\nQuestions 22-26\nComplete the summary below.\nChoose ONE WORD ONLY from the passage for each answer.\nMaking maps\nEarly makers used 22 ........ and walked across the land for many days to measure\neach road and river. Later they relied on 23 ...... from ships, which was faster, and\nthe 24 ...... of the coast became clear. 25 ...... were still drawn by hand, until 26 ......\nmachines arrived in the last century and changed the work.',
  'Reading\nREADING PASSAGE 3 Oa 8 - ry\nYou should spend about 20 minutes on Questions 27-40, which are based on Reading\nPassage 3 below.\nDeep Sea Light\n' + prose('Animals that glow') + '\nQuestions 27-40\nDo the following statements agree with the information given in Reading Passage 3?\n' + q(27, 40),
  'Test 1\nWRITING\nWRITING TASK 1',
].join(P)
const tr = parseCambridgeReading({ fullText: book }, 1)
for (const p of tr.parts) console.log(`  real-layout Part ${p.partNum} · ${p.title} · ${p.questions.length}`)
console.log('  warnings:', tr.warnings)
assert.deepEqual(tr.parts.map(p => p.title), ['City Bees', 'Old Maps', 'Deep Sea Light'], 'contents page and stamps do not break the parts')
assert.deepEqual(tr.parts.map(p => p.questions.length), [13, 13, 14], 'every question found')
assert.deepEqual(tr.parts[1].questions.slice(5, 8).map(x => x.prompt), ['a map of the coast', 'a map of the hills', 'a map of the town'], 'page numbers are not questions')
assert.ok(/^Which TWO reasons.* passage\? A honey B money C flowers$/.test(tr.parts[0].questions[9].prompt), 'choose-two prompt, wrapped, with its options')
assert.equal(tr.parts[0].questions[10].prompt, tr.parts[0].questions[9].prompt)
assert.ok(tr.parts[1].questions.slice(8).every(x => x.kind === 'summary_completion'), 'summary kind kept after "ONE WORD ONLY"')
assert.ok(tr.parts[1].questions[11].prompt.includes('25'), 'two gaps on one line')
assert.ok(tr.warnings.some(w => /question 2 in a table/.test(w)), 'only the lost table number is flagged')
assert.ok(!tr.parts[0].questions.some(x => /some_library|Qp\. 120/.test(x.prompt)), 'watermark and page marks stripped')

// Two-column item list read across, a gap number glued to a word, a single
// "Question 26" and a distributor footer with a web address (own text).
const book2 = [
  'Reading\nREADING PASSAGE 1\nYou should spend about 20 minutes on Questions 1-3, which are based on\nReading Passage 1 below.\ni . . . i\n: Glass Towns :\n' + prose('Glass making towns'),
  'Test 1\nQuestions 1-3\nComplete the table below.\nTown | Has1............ which | old\nPort | 2 ........ | Has3........\nSOME SHOP | www.example-shop.com 20',
  'Reading\nREADING PASSAGE 2\nYou should spend about 20 minutes on Questions 14-26, which are based on Reading\nPassage 2 below.\nRivers\n' + prose('Rivers in winter'),
  'Questions 14-21\nChoose the correct heading for paragraphs A-E and G-I from the list of headings below.\nList of Headings\ni One\nii Two\n14 Paragraph A 19 Paragraph G\n15 Paragraph B 20 Paragraph H\n16 Paragraph C 21 Paragraph |\n17 Paragraph D\n18 Paragraph E\nExample Answer\nParagraph F vii\nQuestions 22-25\nWhich paragraph contains the following information?\n' + q(22, 25) + '\nQuestion 26\nChoose the correct letter, A, B, C or D.\nWhat is the writer\'s main aim?\nA to warn\nB to praise\nC to compare\nD to explain',
  'WRITING',
].join(P)
const t2 = parseCambridgeReading({ fullText: book2 }, 1)
assert.deepEqual(t2.parts.map(p => p.title), ['Glass Towns', 'Rivers'], 'stamp dots and colons removed from titles')
assert.deepEqual(t2.parts[0].questions.map(x => x.num), [1, 2, 3], 'glued gap numbers found')
assert.equal(t2.parts[1].questions.length, 13, 'two-column items and single question found')
assert.deepEqual(t2.parts[1].questions.slice(0, 8).map(x => x.prompt), ['Paragraph A', 'Paragraph B', 'Paragraph C', 'Paragraph D', 'Paragraph E', 'Paragraph G', 'Paragraph H', 'Paragraph I'])
assert.equal(t2.parts[1].questions[12].prompt, "What is the writer's main aim? A to warn B to praise C to compare D to explain")
assert.equal(t2.warnings.filter(w => !w.startsWith('Answer key')).length, 0)

// Listening (own text): "PART 1 Questions 1-10" on one line, Speaking "PART 1"
// headings later in the book, lost first gaps, "Questions 11-12" choose TWO
// with OCR noise, "Questions 13 and 14", a map with "Label the map", a box
// task after a choose-two block, and a word ending in "on" before "Questions".
const lbook = [
  'Contents\nListening\nReading',
  'Test 1\nLISTENING\nPART 1 Questions 1-10 : («] @some_library\nComplete the form below.\nWrite ONE WORD AND/OR A NUMBER for each answer.\nGarden Club\nName: Ann Lee\nPostcode: i [PT———\nDay: 3 —\nReason: to see the 3...\nCost of 4... per year\nBring 5 ........\nDislikes 6 ......\nWants 7 ......\nAsk about 8 ......\nNeeds 9 ......\nLack of 10 ......\n10 =>|@p.119',
  'Test 1\nPART 2 Questions 11-20\nQuestions 11-12\nChoose TWO letters, A-E.\nWhich TWO things does the guide say about the\ngarden?\nA It is old.\nB It is big.\nC It is free.\n12 i\nQuestions 13 and 14\nChoose TWO letters, A-E.\nWhich TWO plants are rare?\nA rose\nB lily\nC fern\nE the main location',
  'Listening\nQuestions 15-20\nLabel the map below.\nWrite the correct letter, A-I, next to Questions 15-20.\n15 Pond ——\n16 Shop [E—\n17 Cafe S—\n18 Gate JE—\n19 Bench J—\n20 Toilets J—\n>[@ p. 121] [@ p. 105] 35',
  'Test 1\nPART 3 Questions 21-30\nQuestions 21-24\nChoose the correct letter, A, B or C.\n' + [21, 22, 23, 24].map(n => `${n} What does the student say about point ${n}?\nA one\nB two\nC three`).join('\n') + '\nQuestions 25 and 26\nChoose TWO letters, A-E.\nWhich TWO topics did they enjoy?\nA art\nB music',
  'Listening\nQuestions 27-30\nChoose FOUR answers from the box and write the correct letter, A-F, next to\nQuestions 27-30.\nA This place had the most visitors in the whole year.\nB The weather here was the worst.\n27 Paris NT\n28 Rome P——\n29 Oslo JS\n30 Cairo JES',
  'Test 1\nPART 4 Questions 31-40\nComplete the notes below.\nWrite ONE WORD ONLY for each answer.\nCity Birds\n' + Array.from({ length: 10 }, (_, k) => `o birds need ${31 + k} ........ to live`).join('\n'),
  'Reading\nREADING PASSAGE 1\nYou should spend about 20 minutes on Questions 1-13.',
  'Test 1\nSPEAKING\nPART 1\nThe examiner asks you about yourself.\nPART 2\nDescribe a garden.',
].join(P)
const tl = parseCambridgeListening({ fullText: lbook }, 1)
console.log('  listening:', tl.parts.map(p => `${p.partNum} ${p.title} ${p.questions.length}`).join(' | '), tl.warnings)
assert.deepEqual(tl.parts.map(p => p.partNum), [1, 2, 3, 4], 'four listening parts, speaking not included')
assert.deepEqual(tl.parts.map(p => p.questions.length), [10, 10, 10, 10], 'every listening question numbered')
assert.deepEqual(tl.parts.map(p => p.title), ['Garden Club', 'Part 2', 'Part 3', 'City Birds'])
assert.ok(tl.warnings.some(w => /question 1, 2 in a table/.test(w)), 'lost first gaps are flagged, the rest are found')
assert.ok(tl.parts[1].questions[0].prompt.startsWith('Which TWO things') && tl.parts[1].questions[1].prompt === tl.parts[1].questions[0].prompt, 'choose-TWO noise "12 i" replaced')
assert.equal(tl.parts[1].questions[4].kind, 'paragraph_match', 'map labelling')
assert.equal(tl.parts[1].questions[9].prompt, 'Toilets J—', 'page marks stripped')
assert.equal(tl.parts[2].questions[6].prompt, 'Paris NT', 'box task after a choose-TWO block')

// Answer keys (own text, same layout as the book's appendix). Column-by-column
// OCR (the normal case): Listening page, then Reading page with "TEST 1" in
// the other column; boxed letters OCR'd as "[of"; "Cc", "¢C", lost tens digit.
const keyCols = [
  'Listening and Reading answer keys\nLISTENING\nAnswer key with extra explanations\nPart 1, Questions 1-10\n1 Lee\n2. 24(th) May\n3 (garden) club\n4 roses / rose\n5 1,000 kg\n6 pond\n7 seeds\n8 2020\n9 water\n10 storage\nPart 2, Questions 11-20\n1 C\n12 A\n13&14 IN EITHER ORDER\nB\nE\n15 G6\n16 B\n17 ¢C\n18 D\n19 A\n20 F\nIf you score ...\nyou are unlikely to get an',
  'TEST 1\nPart 3, Questions 21-30\n21 A\n22 B\n23 Cc\n24 C\n25&26 IN EITHER ORDER\nA\n[of\n27 D\n28 A\n29 C\n30 F\nPart 4, Questions 31-40\n' + Array.from({ length: 10 }, (_, k) => `${31 + k} word${31 + k}`).join('\n'),
].join('\n')
const keyRead = 'Listening and Reading answer keys\nREADING\nReading Passage 1,\nQuestions 1-13\n1 FALSE\n2 TRUE\n3 NOTGIVEN\n4 wells\nTEST 1\n'
// Whole-page OCR of an older upload: both columns merged on each line.
const keyMerged = 'Listening and Reading Answer Keys\nTEST 2\nLISTENING\nSection 1, Questions 1-10 Section 3, Questions 21-30\n1 Ardleigh 21 C\n7 2020 27 model\n9 429 29 grant\n2 1,000 kg 22 A'
const keys = parseAnswerKeys(['Contents\nListening and Reading answer keys 118', keyCols, keyRead, keyMerged].join(P))
const k1 = keys.get(1)
assert.deepEqual(k1.listening[2], ['24th May', '24 May'], 'optional (th)')
assert.deepEqual(k1.listening[3], ['garden club', 'club'], 'optional word')
assert.deepEqual(k1.listening[4], ['roses', 'rose'], 'alternatives')
assert.deepEqual(k1.listening[5], ['1,000 kg'], 'numeric answer kept whole')
assert.deepEqual(k1.listening[11], ['C'], 'lost tens digit')
assert.deepEqual([k1.listening[13], k1.listening[14]], [['B', 'E'], ['B', 'E']], 'either order')
assert.equal(k1.listening[23][0], 'C', '"Cc" is C')
assert.ok(!k1.listening[25] && !k1.listening[26], 'unreadable boxed letter leaves the pair ungraded')
assert.equal(Object.keys(k1.listening).length, 38)
assert.deepEqual([k1.reading[1], k1.reading[3], k1.reading[4]], [['FALSE'], ['NOT GIVEN'], ['wells']])
assert.deepEqual([keys.get(2).listening[1], keys.get(2).listening[21], keys.get(2).listening[7], keys.get(2).listening[27], keys.get(2).listening[9], keys.get(2).listening[2]],
  [['Ardleigh'], ['C'], ['2020'], ['model'], ['429'], ['1,000 kg']], 'merged columns')
assert.deepEqual(expandAlternatives('flavour / flavor'), ['flavour', 'flavor'])

// The Listening parse picks the key up and fits answers to question types.
const tk = parseCambridgeListening({ fullText: lbook + P + keyCols }, 1)
const lq = Object.fromEntries(tk.parts.flatMap(p => p.questions).map(q => [q.num, q.answers]))
assert.deepEqual(lq[1], ['Lee'])
assert.deepEqual(lq[15], ['G'], '"G6" on a map question is G')
assert.deepEqual(lq[17], ['C'], '"¢C" is C')
assert.ok(tk.warnings.some(w => /no answer for question 25, 26/.test(w)), 'missing answers are listed')
assert.ok(tl.warnings.some(w => /Answer key not found/.test(w)), 'no key pages -> warning')

console.log('OK — all assertions passed')
