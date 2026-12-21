// =============================================================================
// DTM Ingliz tili — 6 mavzu: qoida, yechilgan misollar, 15 ta savol (original matn).
// Qoida va izohlar o'zbekcha; **...** ichidagi bo'lak — inglizcha (qalin, lang="en").
// Savolda options[0] — to'g'ri javob; ekranda variantlar aralashtiriladi.
// =============================================================================
import { bank, type BankQuestion } from './english'

export const ENGLISH_TOPIC_IDS = ['grammar', 'tenses', 'vocabulary', 'phrasal', 'reading', 'cloze'] as const
export type EnglishTopicId = (typeof ENGLISH_TOPIC_IDS)[number]

export type EnglishBlock =
  | { t: 'h' | 'p' | 'w'; x: string }
  | { t: 'l'; items: string[] }
  | { t: 'tb'; head: string[]; rows: string[][] }

export interface EnglishExample { q: string; steps: string[]; answer: string }
export interface EnglishPassage { title: string; text: string }
/** Matnli mavzularda har matnga o'z savollari; boshqalarida bitta guruh. */
export interface EnglishGroup { passage?: EnglishPassage; questions: BankQuestion[] }
export interface EnglishTopic {
  id: EnglishTopicId
  theory: EnglishBlock[]
  examples: EnglishExample[]
  groups: EnglishGroup[]
}

export const ENGLISH_TOPICS: EnglishTopic[] = [
  // ───────────────────────── Grammatika ─────────────────────────
  {
    id: 'grammar',
    theory: [
      { t: 'h', x: '1. Artikllar' },
      { t: 'tb', head: ['Artikl', 'Qachon', 'Misol'], rows: [
        ['**a / an**', 'Birinchi marta aytilayotgan yoki kasbni bildiruvchi birlikdagi ot', '**She is a nurse.**'],
        ['**the**', "Suhbatdoshga ma'lum yoki yagona narsa", '**The sun is hot.**'],
        ['—', 'Ovqatlanish vaqti, fanlar, umumiy ma\'nodagi otlar', '**I like music.**'],
      ] },
      { t: 'w', x: "**a** yoki **an** harfga emas, tovushga qarab tanlanadi: **an hour**, lekin **a university**." },
      { t: 'h', x: "2. Modal fe'llar" },
      { t: 'l', items: [
        "**can / could** — qila olish: **I could read at five.**",
        '**must** — majburiyat yoki ishonchli taxmin: **He must be tired.**',
        "**can't** — ishonchli inkor taxmin: **It can't be true.**",
        '**should** — maslahat: **You should rest.**',
        "**needn't / don't have to** — shart emas; **mustn't** — mumkin emas.",
      ] },
      { t: 'p', x: "Bu modal fe'llardan keyin fe'l **to** siz, asosiy shaklda keladi: **must go**, **should see**." },
      { t: 'h', x: '3. Shart gaplar (Conditionals)' },
      { t: 'tb', head: ['Tur', '**if** qismi', 'Asosiy gap', "Ma'nosi"], rows: [
        ['0', '**Present Simple**', '**Present Simple**', 'Doimiy haqiqat'],
        ['1', '**Present Simple**', '**will + V1**', 'Kelajakdagi real shart'],
        ['2', '**Past Simple**', '**would + V1**', 'Hozirgi xayoliy shart'],
        ['3', '**had + V3**', '**would have + V3**', "O'tmishda amalga oshmagan shart"],
      ] },
      { t: 'w', x: "**if** va **unless** dan keyin **will** qo'yilmaydi. **unless** = **if not**, shuning uchun undan keyin inkor kerak emas." },
      { t: 'h', x: '4. Majhul nisbat (Passive)' },
      { t: 'p', x: "Ishni kim bajargani emas, nima bo'lgani muhim bo'lsa: **be + V3**. Zamonni **be** ko'rsatadi: **is made**, **was made**, **will be made**, **has been made**." },
      { t: 'h', x: '5. Gerundiy va infinitiv' },
      { t: 'l', items: [
        '**-ing** talab qiladi: **enjoy, finish, mind, avoid, suggest**.',
        '**to + V1** talab qiladi: **want, decide, hope, promise, agree**.',
      ] },
    ],
    examples: [
      { q: 'If he ___ harder, he would get better marks.', steps: [
        "Asosiy gapda **would + V1** (**would get**) turibdi — bu ikkinchi tur.",
        'Ikkinchi turda **if** qismi **Past Simple** da: **work → worked**.',
      ], answer: 'worked' },
      { q: 'These cars ___ in Asaka.', steps: [
        "Mashinalar o'zi yasamaydi, yasaladi — majhul nisbat kerak.",
        "Ega ko'plikda, ish doimiy: **are + V3**.",
      ], answer: 'are made' },
      { q: 'He finished ___ the report at midnight.', steps: [
        "**finish** gerundiy talab qiladigan fe'llar ro'yxatida.",
        "Demak, fe'lga **-ing** qo'shamiz: **write → writing**.",
      ], answer: 'writing' },
    ],
    groups: [{ questions: bank('en-grammar', [
      ['She wants to be ___ engineer.', ['an', 'a', 'some', '—'], "Kasb nomi oldidan noaniq artikl kerak; **engineer** unli tovush bilan boshlanadi — **an**."],
      ['___ sun rises in the east.', ['The', 'A', 'An', 'Some'], 'Quyosh yagona, shuning uchun **the**.'],
      ['We usually have ___ breakfast at seven.', ['—', 'a', 'an', 'the'], 'Ovqatlanish vaqtlari (**breakfast, lunch, dinner**) odatda artiklsiz ishlatiladi.'],
      ['I saw a film yesterday. ___ film was about space.', ['The', 'A', 'An', 'Any'], "Film ikkinchi marta tilga olindi, endi u ma'lum — **the**."],
      ['You ___ see a doctor. You look very ill.', ['should', "needn't", "can't", "wouldn't"], 'Maslahat berilyapti — **should**.'],
      ['He ___ swim when he was only four.', ['could', 'can', 'must', 'may'], "O'tmishdagi qobiliyat — **could**."],
      ["This ___ be Ali's bag. His name is on it.", ['must', "can't", "shouldn't", "needn't"], "Dalil bor (ismi yozilgan), taxmin ishonchli — **must**."],
      ['If you heat ice, it ___.', ['melts', 'would melt', 'melted', 'had melted'], 'Doimiy haqiqat — 0-tur: ikkala qismda ham **Present Simple**.'],
      ['If I ___ you, I would accept the offer.', ['were', 'am', 'will be', 'have been'], "Ikkinchi tur: **If I were you** — «sening o'rningda bo'lsam»."],
      ['We would have caught the train if we ___ earlier.', ['had left', 'left', 'would leave', 'have left'], 'Uchinchi tur: **if** qismida **had + V3**.'],
      ['The letters ___ every morning by the secretary.', ['are sent', 'send', 'are sending', 'sent'], "Xatlar yuboriladi, ish har kuni takrorlanadi — **are + V3**."],
      ['The new hospital ___ next year.', ['will be opened', 'was opened', 'has been opened', 'had been opened'], '**next year** — kelasi zamon majhul nisbati: **will be + V3**.'],
      ['He enjoys ___ detective stories.', ['reading', 'to read', 'read', 'to reading'], '**enjoy** dan keyin gerundiy keladi.'],
      ['They promised ___ us on Sunday.', ['to visit', 'visiting', 'visit', 'visited'], '**promise** dan keyin **to + V1** keladi.'],
      ['Unless you ___ now, you will be late.', ['leave', "don't leave", 'will leave', 'left'], "**unless** ning o'zi inkor ma'nosini beradi, undan keyin **Present Simple** ning tasdiq shakli keladi."],
    ]) }],
  },

  // ───────────────────────── Zamonlar ─────────────────────────
  {
    id: 'tenses',
    theory: [
      { t: 'p', x: "Zamon savollarida avval gapdagi payt belgisini toping: ko'pincha javobni aynan u ko'rsatadi." },
      { t: 'h', x: '1. Hozirgi zamonlar' },
      { t: 'tb', head: ['Zamon', 'Yasalishi', 'Belgilari'], rows: [
        ['**Present Simple**', '**V1 / V1+s**', '**every day, usually, often**, ilmiy haqiqat, jadval'],
        ['**Present Continuous**', '**am/is/are + V-ing**', '**now, at the moment, Look!, Listen!**'],
        ['**Present Perfect**', '**have/has + V3**', '**already, yet, just, ever, never, since, for**'],
        ['**Present Perfect Continuous**', '**have/has been + V-ing**', 'Avval boshlanib, hozir ham davom etayotgan ish: **for five years**'],
      ] },
      { t: 'h', x: "2. O'tgan zamonlar" },
      { t: 'tb', head: ['Zamon', 'Yasalishi', 'Belgilari'], rows: [
        ['**Past Simple**', '**V2**', '**yesterday, ago, last week, in 2010**'],
        ['**Past Continuous**', '**was/were + V-ing**', "**at 8 o'clock last night, while, when**"],
        ['**Past Perfect**', '**had + V3**', "O'tmishdagi boshqa ishdan oldin tugagan: **after, before, by the time**"],
      ] },
      { t: 'h', x: '3. Kelasi zamonlar' },
      { t: 'tb', head: ['Shakl', 'Qachon', 'Misol'], rows: [
        ['**will + V1**', "Va'da, shu onda qilingan qaror", "**I'll help you.**"],
        ['**be going to**', "Reja yoki ko'rinib turgan dalil", "**It's going to rain.**"],
        ['**will be + V-ing**', 'Kelajakdagi aniq paytda davom etayotgan ish', '**this time tomorrow**'],
        ['**will have + V3**', 'Kelajakdagi muddatgacha tugagan ish', '**by Friday**'],
      ] },
      { t: 'w', x: "**when, as soon as, before, after, until** bilan boshlangan payt gapida kelasi zamon o'rniga **Present Simple** ishlatiladi: **when he comes** (**will come** emas)." },
      { t: 'w', x: "**have gone** — ketgan, hali qaytmagan; **have been** — borib kelgan." },
    ],
    examples: [
      { q: 'She ___ her keys, so she can\'t open the door.', steps: [
        "Yo'qotish o'tmishda bo'lgan, lekin natijasi hozir: eshikni ocha olmayapti.",
        "O'tmishning hozirgi natijasi — **Present Perfect: has + V3**.",
      ], answer: 'has lost' },
      { q: 'While I ___ home, I met an old friend.', steps: [
        '**While** — davom etayotgan ishning belgisi.',
        "Uning ustiga qisqa ish (**met**) sodir bo'lgan, demak **Past Continuous: was + V-ing**.",
      ], answer: 'was walking' },
      { q: 'We will start when the teacher ___.', steps: [
        "**when** bilan boshlangan qism kelajakni bildiradi, lekin unda **will** qo'yilmaydi.",
        'Ega III shaxs birlikda — **Present Simple** da **-s** olamiz.',
      ], answer: 'comes' },
    ],
    groups: [{ questions: bank('en-tenses', [
      ['Water ___ at 100 degrees Celsius.', ['boils', 'is boiling', 'has boiled', 'boil'], 'Ilmiy haqiqat — **Present Simple**; ega III shaxs birlikda.'],
      ['Look! It ___.', ['is snowing', 'snows', 'snowed', 'snow'], '**Look!** ish hozir ketayotganini bildiradi — **Present Continuous**.'],
      ['We ___ to Khiva two years ago.', ['went', 'have gone', 'go', 'had gone'], '**ago** — **Past Simple** belgisi.'],
      ['I ___ never ___ sushi in my life.', ['have / eaten', 'did / ate', 'was / eaten', 'am / eat'], 'Hayotiy tajriba (**never, in my life**) — **Present Perfect**.'],
      ["At 8 o'clock last night we ___ dinner.", ['were having', 'have', 'are having', 'have had'], "O'tmishdagi aniq paytda davom etayotgan ish — **Past Continuous**."],
      ['She ___ English for five years, and she still enjoys it.', ['has been learning', 'learns', 'was learning', 'had learned'], "Besh yil oldin boshlangan va hozir ham davom etyapti — **has been + V-ing**."],
      ['After he ___ his homework, he went out.', ['had finished', 'has finished', 'finishes', 'was finishing'], "O'tmishdagi ikki ishdan oldingisi — **Past Perfect**."],
      ["Don't worry. I promise I ___ you tomorrow.", ['will call', 'called', 'have called', 'was calling'], "Va'da — **will + V1**."],
      ['Look at those black clouds! It ___.', ['is going to rain', 'rains', 'rained', 'had rained'], "Ko'rinib turgan dalilga asoslangan bashorat — **be going to**."],
      ['This time next week we ___ on the beach.', ['will be lying', 'lie', 'have lain', 'lay'], '**This time next week** — kelajakda davom etayotgan ish: **will be + V-ing**.'],
      ['My parents ___ to Samarkand. They will be back on Friday.', ['have gone', 'have been', 'had gone', 'were going'], "Ular hali qaytmagan — **have gone**. **have been** borib kelganni bildiradi."],
      ['How long ___ you ___ your best friend?', ['have / known', 'do / know', 'are / knowing', 'did / knew'], "**How long** va hozirgacha davom etayotgan holat — **Present Perfect**; **know** odatda **-ing** olmaydi."],
      ['The film ___ already ___ when we entered the cinema.', ['had / started', 'has / started', 'is / starting', 'does / start'], 'Film biz kirishimizdan oldin boshlangan — **Past Perfect**.'],
      ['According to the timetable, the plane ___ at 6.40 tomorrow morning.', ['leaves', 'left', 'has left', 'was leaving'], "Jadval bo'yicha bo'ladigan ish kelajakka oid bo'lsa ham **Present Simple** da beriladi."],
      ['I will phone you as soon as I ___ home.', ['get', 'will get', 'got', 'would get'], "**as soon as** dan keyin **will** o'rniga **Present Simple** keladi."],
    ]) }],
  },

  // ───────────────────────── Lug'at ─────────────────────────
  {
    id: 'vocabulary',
    theory: [
      { t: 'p', x: "Lug'at savollari to'rt xil bo'ladi: sinonim, antonim, so'z yasalishi va turg'un birikma. Har biriga alohida yondashuv bor." },
      { t: 'h', x: '1. Sinonim va antonimlar' },
      { t: 'tb', head: ["So'z", "Ma'nosi", 'Sinonim', 'Antonim'], rows: [
        ['**big**', 'katta', '**large**', '**small**'],
        ['**difficult**', 'qiyin', '**hard**', '**easy**'],
        ['**rich**', 'boy', '**wealthy**', '**poor**'],
        ['**brave**', 'jasur', '**courageous**', '**cowardly**'],
        ['**noisy**', 'shovqinli', '**loud**', '**quiet**'],
      ] },
      { t: 'h', x: "2. So'z yasalishi" },
      { t: 'tb', head: ["So'z turkumi", "Qo'shimcha", 'Misol'], rows: [
        ['Ot', '**-tion, -ment, -ness, -er**', '**education, movement, kindness, teacher**'],
        ['Sifat', '**-ful, -less, -ous, -able**', '**useful, careless, famous, comfortable**'],
        ['Ravish', '**-ly**', '**slowly, easily**'],
        ["Inkor old qo'shimchasi", '**un-, im-, in-, dis-**', '**unhappy, impossible, incorrect, dislike**'],
      ] },
      { t: 'p', x: "Bo'sh joyda qaysi so'z turkumi kerakligini atrofidagi so'zlardan biling: artikl yoki sifatdan keyin ot, **be** dan keyin ko'pincha sifat, harakat fe'lidan keyin ravish keladi." },
      { t: 'h', x: "3. Turg'un birikmalar" },
      { t: 'l', items: [
        '**do**: **homework, housework, an exercise, your best**',
        '**make**: **a mistake, a decision, a noise, friends**',
        '**take**: **a photo, an exam, care of, part in**',
        '**have**: **breakfast, a rest, a good time**',
      ] },
      { t: 'h', x: "4. Adashtiriladigan so'zlar" },
      { t: 'l', items: [
        "**borrow** — qarzga olmoq; **lend** — qarzga bermoq.",
        "**say something** — nimadir demoq; **tell somebody** — kimgadir aytmoq.",
        "**job** — muayyan ish o'rni (sanaladi); **work** — ish, mehnat (sanalmaydi).",
      ] },
    ],
    examples: [
      { q: 'The room was very ___ after the children had played in it. (tidy)', steps: [
        "**was very** dan keyin sifat kerak; **tidy** — saranjom.",
        "Bolalar o'ynagan xona saranjom bo'lmaydi, demak inkor kerak: **un- + tidy**.",
      ], answer: 'untidy' },
      { q: 'Can I ___ your dictionary? I left mine at home.', steps: [
        "So'zlovchi lug'atni olmoqchi, bermoqchi emas.",
        "Vaqtincha olib turish — **borrow**; **lend** esa berib turish.",
      ], answer: 'borrow' },
      { q: 'We must ___ a decision today.', steps: [
        "**decision** otiga qaysi fe'l bog'lanishini eslaymiz.",
        "Turg'un birikma: **make a decision** — qaror qabul qilmoq.",
      ], answer: 'make' },
    ],
    groups: [{ questions: bank('en-vocabulary', [
      ['Which word is closest in meaning to "begin"?', ['start', 'finish', 'delay', 'repeat'], '**begin = start** — boshlamoq.'],
      ['The opposite of "ancient" is ___.', ['modern', 'old', 'famous', 'large'], '**ancient** — qadimgi; **modern** — zamonaviy.'],
      ['Which word is closest in meaning to "rapid"?', ['quick', 'quiet', 'weak', 'heavy'], '**rapid = quick** — tez. **quiet** (sokin) bilan adashtirmang.'],
      ['The opposite of "increase" is ___.', ['decrease', 'improve', 'collect', 'continue'], '**increase** — oshmoq; **decrease** — kamaymoq.'],
      ['Could you ___ me your pen for a minute?', ['lend', 'borrow', 'steal', 'owe'], "Suhbatdosh ruchkani berib turadi — **lend**."],
      ['Please ___ me the truth.', ['tell', 'say', 'speak', 'talk'], "**tell somebody the truth**; **say** dan keyin shaxs **to** bilan keladi."],
      ['I have to ___ my homework before dinner.', ['do', 'make', 'take', 'give'], "Turg'un birikma: **do homework**."],
      ['Everyone can ___ a mistake.', ['make', 'do', 'take', 'put'], "Turg'un birikma: **make a mistake** — xato qilmoq."],
      ['We should ___ care of old people.', ['take', 'make', 'do', 'put'], "**take care of** — g'amxo'rlik qilmoq."],
      ["The museum is ___ on Mondays, so you can't visit it.", ['closed', 'close', 'closely', 'closer'], "**is** dan keyin «yopiq» ma'nosidagi sifat kerak: **closed**."],
      ['The teacher gave a clear ___ of the rule.', ['explanation', 'explain', 'explained', 'explanatory'], '**a clear** dan keyin ot kerak: **explanation** — tushuntirish.'],
      ['He drives very ___, so he has never had an accident.', ['carefully', 'careful', 'careless', 'care'], "Harakat qanday bajarilishini ravish bildiradi: **careful + -ly**."],
      ['It is ___ to cross the road here. There is too much traffic.', ['dangerous', 'danger', 'dangerously', 'endanger'], '**It is** dan keyin sifat kerak: **dangerous** — xavfli.'],
      ['A person who designs buildings is called ___.', ['an architect', 'a librarian', 'a plumber', 'a lawyer'], "**architect** — me'mor; **librarian** — kutubxonachi, **plumber** — santexnik, **lawyer** — huquqshunos."],
      ['The weather was awful. "Awful" is closest in meaning to ___.', ['terrible', 'wonderful', 'warm', 'changeable'], '**awful = terrible** — juda yomon.'],
    ]) }],
  },

  // ───────────────────────── Phrasal verblar ─────────────────────────
  {
    id: 'phrasal',
    theory: [
      { t: 'p', x: "Phrasal verb — fe'l va yuklama (**up, off, on, out...**) birikmasi. Uning ma'nosi ko'pincha fe'lning o'z ma'nosidan boshqacha bo'ladi, shuning uchun butun holda yodlanadi." },
      { t: 'h', x: '1. Kundalik hayot' },
      { t: 'tb', head: ['Phrasal verb', "Ma'nosi", 'Misol'], rows: [
        ['**get up**', "o'rnidan turmoq", '**I get up at six.**'],
        ['**put on / take off**', 'kiymoq / yechmoq', '**Take off your hat.**'],
        ['**turn on / turn off**', "yoqmoq / o'chirmoq", '**Turn off the light.**'],
        ['**turn up / turn down**', 'ovozini oshirmoq / pasaytirmoq', '**Turn down the TV.**'],
        ['**run out of**', 'tugab qolmoq', '**We ran out of bread.**'],
      ] },
      { t: 'h', x: '2. **look** bilan' },
      { t: 'l', items: [
        '**look for** — qidirmoq',
        '**look after** — qarab turmoq',
        "**look up** — lug'atdan yoki ma'lumotnomadan qaramoq",
        '**look forward to + V-ing** — intiqlik bilan kutmoq',
      ] },
      { t: 'h', x: "3. Ko'p uchraydigan boshqalari" },
      { t: 'tb', head: ['Phrasal verb', "Ma'nosi", 'Misol'], rows: [
        ['**give up**', 'tashlamoq, voz kechmoq', "**Don't give up!**"],
        ['**put off**', 'kechiktirmoq', '**They put off the match.**'],
        ['**take off**', "havoga ko'tarilmoq (samolyot)", '**The plane took off.**'],
        ['**break down**', 'buzilib qolmoq', '**The bus broke down.**'],
        ['**grow up**', "ulg'aymoq", '**She grew up in Nukus.**'],
        ['**find out**', 'bilib olmoq, aniqlamoq', '**I found out his name.**'],
        ['**carry on**', 'davom ettirmoq', '**Carry on working.**'],
        ['**get on with**', 'chiqishmoq, inoq yashamoq', '**I get on with my sister.**'],
      ] },
      { t: 'w', x: "To'ldiruvchi olmosh bo'lsa, u ajraladigan phrasal verbning o'rtasiga qo'yiladi: **turn it off**, **look it up** (**turn off it** emas)." },
    ],
    examples: [
      { q: 'We ran ___ of petrol in the middle of the desert.', steps: [
        "Cho'l o'rtasida benzin tugab qolgan.",
        '«Tugab qolmoq» — **run out of**.',
      ], answer: 'out' },
      { q: 'The light is still on. Please turn ___.', steps: [
        "Chiroqni o'chirish kerak — **turn off**.",
        "To'ldiruvchi olmosh (**it**) o'rtaga qo'yiladi.",
      ], answer: 'it off' },
      { q: 'I look forward to ___ you.', steps: [
        "**look forward to** dagi **to** — predlog.",
        'Predlogdan keyin gerundiy keladi: **see → seeing**.',
      ], answer: 'seeing' },
    ],
    groups: [{ questions: bank('en-phrasal', [
      ['What time do you usually ___ up in the morning?', ['get', 'take', 'put', 'look'], "**get up** — o'rnidan turmoq."],
      ['It is cold outside. ___ on your coat.', ['Put', 'Take', 'Turn', 'Give'], '**put on** — kiymoq.'],
      ['Please ___ off your shoes before you enter.', ['take', 'put', 'turn', 'look'], '**take off** — yechmoq.'],
      ['I am ___ for my keys. Have you seen them?', ['looking', 'turning', 'putting', 'giving'], '**look for** — qidirmoq.'],
      ['The plane ___ off on time.', ['took', 'put', 'gave', 'looked'], "**take off** samolyotga nisbatan — havoga ko'tarilmoq."],
      ["If you don't know a word, look it ___ in a dictionary.", ['up', 'after', 'for', 'at'], "**look up** — lug'atdan qaramoq."],
      ['She ___ up smoking last year and feels much better now.', ['gave', 'took', 'put', 'got'], '**give up** — tashlamoq. **take up** esa, aksincha, biror mashg\'ulotni boshlamoq.'],
      ['Our car ___ down on the way to the airport.', ['broke', 'wrote', 'turned', 'sat'], '**break down** — buzilib qolmoq.'],
      ["I can't hear the radio. Please turn it ___.", ['up', 'down', 'off', 'out'], "Ovozini oshirish kerak — **turn up**."],
      ['The meeting was ___ off until Friday because the director was ill.', ['put', 'taken', 'got', 'given'], '**put off** — kechiktirmoq.'],
      ['He ___ up in a small village near Bukhara.', ['grew', 'looked', 'brought', 'stood'], "**grow up** — ulg'aymoq. **bring up** — tarbiyalamoq, u to'ldiruvchi talab qiladi."],
      ['Do you ___ on well with your neighbours?', ['get', 'take', 'put', 'look'], '**get on with** — chiqishmoq.'],
      ['We have ___ out of milk. Can you buy some?', ['run', 'put', 'given', 'looked'], '**run out of** — tugab qolmoq.'],
      ['"To carry on" means ___.', ['to continue', 'to stop', 'to begin', 'to forget'], '**carry on** — davom ettirmoq.'],
      ['"To find out" means ___.', ['to discover', 'to lose', 'to hide', 'to invent'], '**find out** — bilib olmoq, aniqlamoq.'],
    ]) }],
  },

  // ───────────────────────── O'qish ─────────────────────────
  {
    id: 'reading',
    theory: [
      { t: 'h', x: 'Matn bilan ishlash tartibi' },
      { t: 'l', items: [
        "Avval savollarni o'qing, variantlarni emas. Nimani izlashni bilib olasiz.",
        "Matnni bir marta to'xtamay o'qib chiqing: kim, qayerda, nima bo'lyapti?",
        "Har savolga javob bo'ladigan gapni matndan toping.",
        "Variantlarni o'sha gap bilan solishtiring va mos kelmaganlarini o'chiring.",
      ] },
      { t: 'h', x: 'Savol turlari' },
      { t: 'tb', head: ['Savol', 'Nima qilish kerak'], rows: [
        ['**What is the text about?**', "Butun matnni qamragan variantni tanlang; bitta gapga oid bo'lsa — xato."],
        ['**How many... / Who... / When...**', "Son, ism yoki sanani matndan toping."],
        ['**Why...**', "**because, so, to + V1** atrofini qidiring."],
        ['**The word "..." means**', "So'z turgan gapni o'qing va variantlarni uning o'rniga qo'yib ko'ring."],
        ['**Which is TRUE? / NOT mentioned?**', "To'rttala variantni ham matn bilan bittalab tekshiring."],
      ] },
      { t: 'w', x: "To'g'ri javob ko'pincha matndagi so'zlarni aynan takrorlamaydi, balki boshqacha aytadi. Matndagi so'z bor degani — javob to'g'ri degani emas." },
      { t: 'w', x: "Bilganingizga emas, matnga tayaning: javob matnda bo'lishi shart." },
    ],
    examples: [
      { q: '"Aziz missed the bus, so he walked to school." How did Aziz get to school?', steps: [
        "Kalit so'z — **so**: natija undan keyin keladi.",
        "**he walked** — piyoda borgan. Variantda bu **on foot** deb berilishi mumkin.",
        "**by bus** — tuzoq: avtobus matnda bor, lekin u avtobusga ulgurmagan.",
      ], answer: 'on foot' },
      { q: '"The soup was so hot that nobody could taste it." The word "taste" means ___.', steps: [
        "Sho'rva issiq bo'lgani uchun hech kim nima qila olmagan?",
        "Ovqat bilan bog'liq mos ma'no — tatib ko'rish.",
      ], answer: 'try the food' },
    ],
    groups: [
      { passage: { title: 'A Village Library', text: "Every Saturday morning, Dilnoza works as a volunteer in the library of her village. She arrives at nine o'clock and opens the windows. Then she puts the returned books back on the shelves. Most visitors are children, and at eleven she reads them a story.\n\nLast month the library had only four hundred books, and many of them were old. Dilnoza wrote a letter to a publisher in Tashkent and asked for help. Two weeks later, a van brought six boxes of new books. The library is still small, but now there is often a queue at the door." },
        questions: bank('en-reading-a', [
          ['What does Dilnoza do first when she arrives?', ['She opens the windows.', 'She reads a story.', 'She puts the books back.', 'She writes a letter.'], '**She arrives at nine o\'clock and opens the windows. Then...** — kitoblarni joylash undan keyin.'],
          ['Who are most of the visitors?', ['Children', 'Teachers', 'Old people', 'Writers'], '**Most visitors are children.**'],
          ['Why did Dilnoza write a letter?', ['To ask for new books', 'To find a job', 'To invite a writer', 'To thank the visitors'], "Kitoblar kam va eski edi, u nashriyotdan yordam so'ragan: **asked for help**."],
          ['The word "queue" in the text means ___.', ['a line of waiting people', 'a large box', 'a loud noise', 'a notice on a door'], "Yangi kitoblar kelgach, eshik oldida navbat paydo bo'lgan."],
          ['Which sentence is TRUE?', ['Dilnoza is not paid for her work.', 'Dilnoza works every day.', 'The library opens at eleven.', 'The new books came by train.'], "**volunteer** — ko'ngilli, haq olmay ishlaydigan odam."],
        ]) },
      { passage: { title: 'Cities on Two Wheels', text: 'Many cities are building special roads for bicycles. There are several reasons for this. First, bicycles do not pollute the air. Second, they need much less space than cars: ten bicycles can be parked in the place of one car. Cycling is also good for the heart.\n\nHowever, some people are afraid to cycle because the traffic is heavy. In cities where cyclists have their own safe lanes, the number of people who ride to work has grown quickly. Experts say that the safest cities are not those with the most rules, but those where the roads are well designed.' },
        questions: bank('en-reading-b', [
          ['What is the text mainly about?', ['Why cities make roads for bicycles', 'How to repair a bicycle', 'The history of the bicycle', 'Why cars are better than bicycles'], "Butun matn shu haqda: birinchi gap mavzuni, qolganlari sabablarini beradi."],
          ['How many bicycles can be parked in the place of one car?', ['Ten', 'Two', 'Five', 'Twenty'], '**ten bicycles can be parked in the place of one car**'],
          ['Why are some people afraid to cycle?', ['Because there is a lot of traffic', 'Because the air is dirty', 'Because bicycles are expensive', 'Because there is no place to park'], "**because the traffic is heavy** — variantda **a lot of traffic** deb boshqacha aytilgan."],
          ['The word "lanes" in the text means ___.', ['parts of a road', 'car parks', 'special clothes', 'traffic rules'], "Velosipedchilarning o'z xavfsiz yo'lagi — yo'lning bir qismi."],
          ['According to experts, what makes a city safe for cyclists?', ['Good road design', 'Strict rules', 'Fewer bicycles', 'Bigger cars'], '**not those with the most rules, but those where the roads are well designed**'],
        ]) },
      { passage: { title: 'Fifty Words a Day', text: "Ravshan wanted to learn fifty new English words a day. On the first day he copied them from a list and repeated them for two hours. A week later he remembered only a few of them. His teacher was not surprised. \"You are filling a bottle that has no bottom,\" she said.\n\nShe advised him to learn ten words a day, to use each one in a sentence and to look at them again the next day, three days later and a week later. Ravshan did not believe her at first, but he tried. After two months he knew about five hundred words, and he could use them when he spoke." },
        questions: bank('en-reading-c', [
          ['How many words a day did Ravshan want to learn at first?', ['Fifty', 'Ten', 'Five hundred', 'Two'], "Birinchi gapda: **fifty new English words a day**. **Ten** — o'qituvchining maslahati."],
          ['What was the problem with his first method?', ['He forgot most of the words.', 'The words were too easy.', 'He did not have a list.', 'He studied for only ten minutes.'], '**A week later he remembered only a few of them.**'],
          ['What did the teacher mean by "a bottle that has no bottom"?', ['He was learning words but losing them.', 'He had bought the wrong bottle.', 'He should drink more water.', 'He was working too slowly.'], "Tubi yo'q idish to'lmaydi: yodlangan so'zlar ham esdan chiqib ketavergan."],
          ['Which advice did the teacher NOT give?', ['To copy the words from a list', 'To use the words in sentences', 'To learn ten words a day', 'To repeat the words the next day'], "Ro'yxatdan ko'chirish — Ravshanning o'z usuli edi."],
          ['What was the result after two months?', ['He could use the new words when he spoke.', 'He stopped learning English.', 'He learned fifty words every day.', 'He became a teacher.'], '**he could use them when he spoke**'],
        ]) },
    ],
  },

  // ───────────────────────── Cloze ─────────────────────────
  {
    id: 'cloze',
    theory: [
      { t: 'p', x: "Cloze — bir nechta so'zi tushirib qoldirilgan matn. Har bo'sh joy grammatika yoki lug'atni tekshiradi, lekin javobni butun matn ma'nosi hal qiladi." },
      { t: 'h', x: 'Ishlash tartibi' },
      { t: 'l', items: [
        "Matnni bo'sh joylari bilan oxirigacha o'qib, mazmunini tushuning.",
        "Bo'sh joydan oldingi va keyingi so'zga qarab, qanday so'z kerakligini aniqlang.",
        "Zamonni qo'shni gaplardagi fe'llar va payt belgilaridan biling.",
        "Oxirida matnni to'ldirilgan holda yana bir o'qing.",
      ] },
      { t: 'h', x: "Bo'sh joy nimani so'rashi mumkin" },
      { t: 'tb', head: ['Tur', 'Belgi', 'Misol'], rows: [
        ["Bog'lovchi", 'Ikki gap orasidagi munosabat', "**but** — zidlik, **because** — sabab, **so** — natija"],
        ['Predlog', "Turg'un birikma yoki payt", '**famous for, at six, in spring**'],
        ['Nisbiy olmosh', 'Otdan keyin aniqlovchi gap', '**who** — odam, **which** — narsa, **where** — joy'],
        ['Miqdor', 'Ot sanaladimi?', '**many/few + books, much/little + time**'],
        ['Daraja', '**than** yoki **the**', '**better than, the best**'],
      ] },
      { t: 'w', x: "**which** dan keyin fe'l kelishi mumkin (**which is famous**), **where** dan keyin esa ega va kesim keladi (**where we live**)." },
      { t: 'w', x: "**few** va **little** — «juda kam, deyarli yo'q»; **a few** va **a little** — «ozgina bor»." },
    ],
    examples: [
      { q: 'It was very cold, ___ we stayed at home.', steps: [
        "Birinchi qism — sabab, ikkinchisi — natija.",
        "Natijani **so** bog'laydi. **because** sababdan oldin turadi: **We stayed at home because it was cold.**",
      ], answer: 'so' },
      { q: 'This is the school ___ my mother works.', steps: [
        "**school** — joy, undan keyin ega va kesim bor: **my mother works**.",
        "Joy va to'liq gap — **where**.",
      ], answer: 'where' },
      { q: 'There were very ___ people in the street at midnight.', steps: [
        "**people** sanaladi, demak **little** va **much** mos emas.",
        "Yarim tunda odam deyarli bo'lmaydi: **very few**.",
      ], answer: 'few' },
    ],
    groups: [
      { passage: { title: 'My Grandfather', text: 'My grandfather is 78 years old, (1) ___ he is still very active. He gets up (2) ___ six o\'clock every morning and works in the garden. He (3) ___ never smoked in his life. He says that fresh air is (4) ___ than any medicine. Last summer he (5) ___ me how to plant trees.' },
        questions: bank('en-cloze-a', [
          ['(1)', ['but', 'because', 'or', 'so'], "Yoshi katta, lekin faol — zidlik: **but**."],
          ['(2)', ['at', 'in', 'on', 'of'], "Soat oldidan **at**."],
          ['(3)', ['has', 'is', 'does', 'was'], '**never... in his life** va **smoked** (V3) — **Present Perfect: has smoked**.'],
          ['(4)', ['better', 'good', 'best', 'well'], '**than** qiyosiy darajani talab qiladi: **good → better**.'],
          ['(5)', ['taught', 'teaches', 'has taught', 'learned'], "**Last summer** — **Past Simple**. **teach** — o'rgatmoq, **learn** — o'rganmoq."],
        ]) },
      { passage: { title: 'Samarkand', text: 'Samarkand is one of (6) ___ cities in Central Asia. Thousands of tourists (7) ___ it every year. Most of them go to Registan Square, (8) ___ is famous for its three madrasahs. The city is also known (9) ___ its bread. If you go there in spring, you (10) ___ pleasant weather.' },
        questions: bank('en-cloze-b', [
          ['(6)', ['the oldest', 'older', 'the older', 'oldest'], "**one of** dan keyin **the** + orttirma daraja keladi."],
          ['(7)', ['visit', 'visits', 'visiting', 'is visited'], "Ega ko'plikda (**thousands of tourists**), ish har yili takrorlanadi — **visit**."],
          ['(8)', ['which', 'who', 'where', 'whose'], "Maydon — narsa va undan keyin darhol fe'l (**is**) kelyapti: **which**."],
          ['(9)', ['for', 'at', 'on', 'in'], '**known for** — biror narsasi bilan mashhur.'],
          ['(10)', ['will enjoy', 'enjoyed', 'would enjoy', 'had enjoyed'], '**If you go** — birinchi tur shart gap, asosiy qismda **will + V1**.'],
        ]) },
      { passage: { title: 'The Telephone', text: 'The telephone (11) ___ in the nineteenth century. At first, very (12) ___ people could afford it. Today almost everybody has a mobile phone, and we use it not only for talking (13) ___ also for paying, reading and studying. Some doctors are worried because teenagers spend too (14) ___ time looking at screens. They advise us (15) ___ our phones at least an hour before sleep.' },
        questions: bank('en-cloze-c', [
          ['(11)', ['was invented', 'invented', 'is invented', 'has invented'], "Telefon ixtiro qilingan — o'tgan zamon majhul nisbati: **was + V3**."],
          ['(12)', ['few', 'little', 'much', 'a little'], '**people** sanaladi: **very few people** — juda kam odam.'],
          ['(13)', ['but', 'and', 'or', 'so'], "Juft bog'lovchi: **not only... but also**."],
          ['(14)', ['much', 'many', 'few', 'lot'], '**time** bu yerda sanalmaydi: **too much time**.'],
          ['(15)', ['to put away', 'putting away', 'put away', 'puts away'], '**advise somebody to + V1**.'],
        ]) },
    ],
  },
]

export const englishTopic = (id: string | undefined) => ENGLISH_TOPICS.find(tp => tp.id === id)
export const topicQuestions = (tp: EnglishTopic) => tp.groups.flatMap(g => g.questions)
