// =============================================================================
// DTM Ingliz tili — grammatika va lug'at savollari (original, LingRow uchun yozilgan).
// Birinchi variant — to'g'ri javob; ekranda variantlar aralashtiriladi. Izohlar o'zbekcha.
// =============================================================================
export interface BankQuestion {
  id: string
  q: string
  /** options[0] — to'g'ri javob. */
  options: [string, string, string, string]
  note: string
}

type Row = [q: string, options: BankQuestion['options'], note: string]
export const bank = (prefix: string, rows: Row[]): BankQuestion[] =>
  rows.map(([q, options, note], i) => ({ id: `${prefix}-${i + 1}`, q, options, note }))

export const ENGLISH_QUESTIONS = bank('en', [
  ['My father ___ to work by bus every day.', ['goes', 'go', 'is going', 'going'], "Har kuni takrorlanadigan ish — Present Simple; III shaxs birlikda fe'lga -(e)s qo'shiladi."],
  ['Be quiet! The baby ___.', ['is sleeping', 'sleeps', 'slept', 'has slept'], "\"Be quiet!\" ish-harakat aynan hozir bo'layotganini bildiradi — Present Continuous."],
  ['We ___ in this house since 2015.', ['have lived', 'live', 'are living', 'lived'], "since + boshlanish vaqti — ish hozirgacha davom etgan, Present Perfect kerak."],
  ['When I got to the station, the train ___ already ___.', ['had / left', 'has / left', 'was / leaving', 'did / leave'], "O'tgan zamondagi ikki ishdan oldingisi — Past Perfect (had + V3)."],
  ['I ___ TV when the lights went out.', ['was watching', 'were watching', 'am watching', 'have watched'], "O'tmishda davom etayotgan ish ustiga boshqa ish sodir bo'lgan — Past Continuous."],
  ['If it ___ tomorrow, we will stay at home.', ['rains', 'will rain', 'rained', 'would rain'], "First Conditional: if qismida Present Simple, asosiy gapda will."],
  ['If I ___ more money, I would travel around the world.', ['had', 'have', 'will have', 'would have'], "Second Conditional: hozirgi xayoliy shart — if + Past Simple, would + V1."],
  ['If she had studied harder, she ___ the exam.', ['would have passed', 'would pass', 'will pass', 'had passed'], "Third Conditional: o'tmishdagi amalga oshmagan shart — would have + V3."],
  ['This bridge ___ in 1998.', ['was built', 'built', 'is built', 'has built'], "Ko'prik o'zi qurmaydi, quriladi: o'tgan zamon majhul nisbat — was + V3."],
  ['English ___ in many countries of the world.', ['is spoken', 'speaks', 'is speaking', 'spoke'], "Hozirgi zamon majhul nisbat: is + V3."],
  ['She asked me where I ___.', ['lived', 'do live', 'did live', 'do I live'], "O'zlashtirma so'roqda darak gap tartibi saqlanadi va zamon bir pog'ona orqaga suriladi."],
  ['He said that he ___ the film the day before.', ['had seen', 'has seen', 'sees', 'will see'], "O'zlashtirma gapda Past Simple → Past Perfect; \"yesterday\" → \"the day before\"."],
  ['You ___ wear a uniform at this school. It is a rule.', ['must', 'may', 'might', 'could'], 'Qoida va majburiyat — must.'],
  ["You ___ bring food. There will be plenty there.", ["don't have to", "mustn't", "can't", 'must'], "don't have to — shart emas; mustn't esa taqiqni bildiradi."],
  ['The lights are off. They ___ be at home.', ["can't", 'must', 'should', 'need'], "Dalilga tayangan inkor taxmin — can't be."],
  ['There is ___ university in our city.', ['a', 'an', 'these', '—'], "\"university\" /j/ undosh tovushi bilan boshlanadi, shuning uchun a."],
  ['He waited for me for ___ hour.', ['an', 'a', 'these', '—'], "\"hour\" so'zida h o'qilmaydi, so'z unli tovush bilan boshlanadi — an."],
  ['___ Amazon is one of the longest rivers in the world.', ['The', 'A', 'An', '—'], "Daryo nomlari oldidan the qo'yiladi."],
  ['There is not ___ milk in the fridge.', ['much', 'many', 'a few', 'few'], 'milk — sanalmaydigan ot, u bilan much ishlatiladi.'],
  ['I have ___ friends in Tashkent, so I am never bored there.', ['a few', 'few', 'little', 'much'], "a few — bir nechta (yetarli); few — deyarli yo'q; little va much sanalmaydigan otlar bilan keladi."],
  ['This exercise is ___ than the last one.', ['easier', 'more easy', 'easiest', 'the easiest'], 'than — qiyosiy daraja; easy → easier.'],
  ['It was ___ film I have ever seen.', ['the worst', 'the baddest', 'worse', 'the worse'], 'bad — worse — the worst; "I have ever seen" orttirma darajani talab qiladi.'],
  ['Tom is as ___ as his brother.', ['tall', 'taller', 'tallest', 'more tall'], 'as ... as orasida sifatning oddiy darajasi turadi.'],
  ['She is very good ___ mathematics.', ['at', 'in', 'on', 'to'], "good at — biror narsaga usta bo'lmoq."],
  ["The meeting is ___ Monday ___ 9 o'clock.", ['on / at', 'in / at', 'at / on', 'on / in'], 'Hafta kunlari bilan on, soat bilan at.'],
  ['My birthday is ___ March.', ['in', 'on', 'at', 'to'], 'Oy nomlari bilan in.'],
  ['I am interested ___ learning Chinese.', ['in', 'on', 'at', 'about'], "interested in — turg'un birikma."],
  ['Do not forget ___ the door when you leave.', ['to lock', 'locking', 'lock', 'locked'], "forget to do — bajarilishi kerak bo'lgan ishni unutmoq."],
  ['Would you mind ___ the window?', ['opening', 'to open', 'open', 'opened'], 'mind dan keyin gerundiy (-ing) keladi.'],
  ['She decided ___ a new job.', ['to find', 'finding', 'find', 'found'], 'decide dan keyin to + infinitiv keladi.'],
  ['My mother made me ___ my room.', ['clean', 'to clean', 'cleaning', 'cleaned'], 'make + kimni + V1 (to siz).'],
  ['The boy ___ won the race is my cousin.', ['who', 'which', 'whose', 'whom'], 'Shaxsga tegishli va gapda ega vazifasida — who.'],
  ['This is the girl ___ brother studies in London.', ['whose', 'who', 'which', 'that'], "Egalik ma'nosi (uning akasi) — whose."],
  ['You are from Samarkand, ___?', ["aren't you", "don't you", "weren't you", "isn't it"], "Darak gap tasdiq bo'lsa, savol qismi inkor va shu yordamchi fe'l bilan tuziladi."],
  ["She doesn't like coffee, ___?", ['does she', "doesn't she", 'is she', 'did she'], "Gap inkor bo'lgani uchun savol qismi tasdiq: does she."],
  ['I used to ___ football when I was a child.', ['play', 'playing', 'played', 'plays'], "used to + V1 — o'tmishdagi odat."],
  ['By the time you arrive, I ___ dinner.', ['will have cooked', 'cooked', 'have cooked', 'am cooking'], 'Kelajakdagi muayyan vaqtgacha tugaydigan ish — Future Perfect.'],
  ['Please turn ___ the music. It is too loud.', ['down', 'up', 'on', 'over'], 'turn down — ovozini pasaytirmoq.'],
  ['He wants to be healthy, so he is trying to give ___ smoking.', ['up', 'in', 'away', 'back'], 'give up — tashlamoq, voz kechmoq.'],
  ['Who looks ___ your children when you are at work?', ['after', 'for', 'into', 'up'], "look after — qarab turmoq, g'amxo'rlik qilmoq."],
  ['The opposite of "generous" is ___.', ['mean', 'kind', 'brave', 'polite'], 'generous — saxiy; mean — xasis.'],
  ['Which word is closest in meaning to "huge"?', ['enormous', 'tiny', 'narrow', 'empty'], 'huge va enormous — ulkan, juda katta.'],
  ['The scientist made an important ___ about the planet.', ['discovery', 'discover', 'discovered', 'discoverer'], 'an important dan keyin ot kerak: discovery — kashfiyot.'],
  ['Everybody ___ ready to start the test now.', ['is', 'are', 'were', 'be'], "everybody birlikdagi fe'l bilan keladi."],
  ['___ it was raining, they went for a walk.', ['Although', 'Because', 'Despite', 'So'], "Zidlik ma'nosi va to'liq gap — although; despite dan keyin ot yoki -ing keladi."],
])
