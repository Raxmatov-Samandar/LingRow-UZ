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
const { parseCambridgeReading } = await import(pathToFileURL(out).href)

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
assert.equal(t.warnings.length, 0, 'no warnings on a clean sample')

// A missing question is reported instead of silently shrinking the count.
const broken = sample.replace('20 Paragraph statement number 20 about the text\n', '')
const tb = parseCambridgeReading({ fullText: broken }, 1)
assert.ok(tb.warnings.some(w => w.includes('missing 20')), 'missing question is reported')
assert.equal(t.parts[0].questions[8].kind, 'table_completion')
assert.equal(t.parts[0].questions.map(q => q.num).join(','), '1,2,3,4,5,6,7,8,9,10,11,12,13')

console.log('OK — all assertions passed')
