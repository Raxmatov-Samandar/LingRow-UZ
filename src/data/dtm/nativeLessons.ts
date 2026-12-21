// =============================================================================
// DTM Ona tili va adabiyot — 7 mavzu: qoida, yechilgan misollar, 15 ta savol
// (original matn). **...** — ajratib ko'rsatiladigan bo'lak.
// Savolda options[0] — to'g'ri javob; ekranda variantlar aralashtiriladi.
// =============================================================================
import { bank } from './english'
import type { LessonTopic } from './lesson'

export const NATIVE_TOPICS: LessonTopic[] = [
  // ───────────────────────── Fonetika ─────────────────────────
  {
    id: 'fonetika',
    theory: [
      { t: 'h', x: "1. Unli tovushlar" },
      { t: 'p', x: "O'zbek adabiy tilida 6 ta unli bor. Ular og'izning ochilishi va labning ishtirokiga ko'ra farqlanadi." },
      { t: 'tb', head: ["Og'iz ochilishi", 'Lablanmagan', 'Lablangan'], rows: [
        ['Tor', '**i**', '**u**'],
        ["O'rta keng", '**e**', "**o'**"],
        ['Keng', '**a**', '**o**'],
      ] },
      { t: 'h', x: '2. Undosh tovushlar' },
      { t: 'l', items: [
        "Jarangli va jarangsiz juftlar: **b–p, d–t, z–s, g–k, v–f, j–ch**.",
        "Sonorlar (ovoz shovqindan ustun): **m, n, ng, l, r**.",
        "Lab undoshlari: **b, p, m, v, f**.",
      ] },
      { t: 'w', x: "**sh, ch, ng** ikki harf bilan yoziladi, lekin bitta tovushni bildiradi: **tong** so'zida 4 ta harf, 3 ta tovush bor." },
      { t: 'h', x: "3. Bo'g'in" },
      { t: 'l', items: [
        "So'zda nechta unli bo'lsa, shuncha bo'g'in bor.",
        "Unli bilan tugagan bo'g'in — ochiq (**bo-la**), undosh bilan tugagani — yopiq (**daf-tar**).",
        "Satrdan satrga bo'g'inlab ko'chiriladi, lekin bitta harf qoldirilmaydi va ko'chirilmaydi: **aka** so'zi bo'linmaydi.",
        "**ng, sh, ch** bitta tovush bo'lsa, ajratilmaydi: **si-ngil**.",
      ] },
      { t: 'h', x: "4. Urg'u" },
      { t: 'p', x: "Urg'u odatda oxirgi bo'g'inga tushadi: **kitob, daftar**. Bo'lishsizlik qo'shimchasi **-ma** urg'uni o'zidan oldingi bo'g'inga suradi: **bórma**. Ba'zan urg'u ma'noni farqlaydi: **atlás** — mato, **átlas** — xaritalar to'plami." },
      { t: 'h', x: "5. Tovush o'zgarishlari" },
      { t: 'tb', head: ['Hodisa', 'Misol'], rows: [
        ['Tovush tushishi', "**o'rin + im → o'rnim**, **singil + im → singlim**"],
        ['Tovush orttirilishi', '**u + ga → unga**, **shu + da → shunda**'],
        ['Tovush almashishi', "**yurak + im → yuragim**, **so'roq + i → so'rog'i**, **sayla + v → saylov**"],
      ] },
    ],
    examples: [
      { q: "«Choshgoh» so'zida nechta tovush bor?", steps: [
        "Harf birikmalarini topamiz: **ch** va **sh** — bittadan tovush.",
        "Tovushlarni sanaymiz: **ch-o-sh-g-o-h**.",
      ], answer: '6 ta' },
      { q: "«Burnim» so'zida qanday tovush o'zgarishi bor?", steps: [
        "Asosni topamiz: **burun + im**.",
        "Qo'shimcha qo'shilganda ikkinchi **u** talaffuz qilinmaydi va yozilmaydi.",
      ], answer: 'tovush tushishi' },
      { q: "«Tuproq» so'ziga egalik qo'shimchasi -i ni qo'shing.", steps: [
        "Asos **q** bilan tugagan, undan keyin unli bilan boshlanadigan qo'shimcha kelyapti.",
        "Ko'p bo'g'inli so'zlarda bu holatda **q → g'** bo'ladi.",
      ], answer: "tuprog'i" },
    ],
    groups: [{ questions: bank('ona-fonetika', [
      ["Tor unlilar qaysi qatorda berilgan?", ['i, u', 'a, o', "e, o'", 'a, e'], "Tor unlilar — **i, u**; o'rta keng — **e, o'**; keng — **a, o**."],
      ["Qaysi qatorda faqat sonor undoshlar berilgan?", ['m, n, l, r', 'b, d, g, z', 'p, t, k, s', 'v, f, z, j'], "Sonorlar: **m, n, ng, l, r**."],
      ["Faqat ochiq bo'g'inlardan iborat so'zni toping.", ['bola', 'daftar', 'maktab', 'kitob'], "**bo-la**: ikkala bo'g'in ham unli bilan tugagan. **ki-tob** da ikkinchi bo'g'in yopiq."],
      ["«Singil» so'zi qaysi qatorda bo'g'inlarga to'g'ri ajratilgan?", ['si-ngil', 'sin-gil', 'sing-il', 's-in-gil'], "**ng** bu yerda bitta tovush, shuning uchun ajratilmaydi."],
      ["Qaysi so'zni satrdan satrga ko'chirib bo'lmaydi?", ['aka', 'daftar', 'maktab', 'kitob'], "**a-ka**: satr oxirida bitta harf qoldirilmaydi."],
      ["Urg'uning o'rni o'zgarsa, ma'nosi o'zgaradigan so'zni toping.", ['atlas', 'kitob', 'daryo', 'maktab'], "**atlás** — mato, **átlas** — xaritalar to'plami."],
      ["Qaysi so'zda urg'u oxirgi bo'g'inga tushmaydi?", ['borma', 'paxta', 'maktab', 'gulzor'], "Bo'lishsizlik qo'shimchasi **-ma** urg'u olmaydi: **bórma**."],
      ["Tovush tushishi qaysi so'zda kuzatiladi?", ['singlim', 'yuragim', 'unga', 'kitobim'], "**singil + im → singlim**: ikkinchi **i** tushgan."],
      ["Tovush almashishi qaysi so'zda kuzatiladi?", ['yuragim', "o'rnim", 'unda', 'uylar'], "**yurak + im → yuragim**: **k → g**."],
      ["Tovush orttirilishi qaysi so'zda kuzatiladi?", ['shunga', 'tilagi', 'burni', "bog'lar"], "**shu + ga → shunga**: **n** tovushi orttirilgan."],
      ["«So'roq» so'ziga -im qo'shimchasi qo'shilsa, qaysi shakl to'g'ri?", ["so'rog'im", "so'roqim", "so'rogim", "so'roxim"], "**q** unli bilan boshlangan qo'shimcha oldidan **g'** ga almashadi."],
      ["«Tong» so'zida nechta tovush bor?", ['3 ta', '4 ta', '2 ta', '5 ta'], "**t-o-ng**: **ng** — bitta tovush."],
      ["«Shovqin» so'zida nechta tovush bor?", ['6 ta', '7 ta', '5 ta', '8 ta'], "**sh-o-v-q-i-n**: 7 ta harf, 6 ta tovush."],
      ["Qaysi qatorda faqat lab undoshlari berilgan?", ['b, p, m, v', 't, d, n, s', 'k, g, q, x', 'sh, ch, j, y'], "Lab undoshlari: **b, p, m, v, f**."],
      ["«s» undoshining jarangli jufti qaysi?", ['z', 'd', 'v', 'j'], "Juftlar: **z–s, d–t, v–f, j–ch**."],
    ]) }],
  },

  // ───────────────────────── Leksikologiya ─────────────────────────
  {
    id: 'leksika',
    theory: [
      { t: 'h', x: "1. So'zning ma'nosi" },
      { t: 'l', items: [
        "O'z ma'no — so'zning nutq vaziyatiga bog'liq bo'lmagan asosiy ma'nosi: **oltin uzuk**.",
        "Ko'chma ma'no — boshqa narsaga ko'chirilgan ma'no: **oltin kuz**.",
        "Ko'p ma'noli so'zda ma'nolar o'zaro bog'langan bo'ladi: **odam tishi**, **arra tishi**.",
      ] },
      { t: 'h', x: "2. Ma'no ko'chish usullari" },
      { t: 'tb', head: ['Usul', 'Asosi', 'Misol'], rows: [
        ['Metafora', "O'xshashlik", "**stolning oyog'i**"],
        ['Metonimiya', "Aloqadorlik, yonma-yonlik", "**Navoiyni o'qidim** (asarini)"],
        ['Sinekdoxa', "Qism orqali butun yoki aksincha", "**o'n tuyoq qo'y**"],
      ] },
      { t: 'h', x: "3. Shakl va ma'no munosabati" },
      { t: 'tb', head: ['Tur', 'Shakli', "Ma'nosi"], rows: [
        ['Sinonim', 'har xil', "bir xil yoki yaqin: **katta, ulkan**"],
        ['Antonim', 'har xil', "zid: **oq, qora**"],
        ['Omonim', 'bir xil', "har xil, bog'lanmagan: **yoz** (fasl) — **yoz** (yozmoq)"],
        ['Paronim', "o'xshash", 'har xil: **abzal** — **afzal**'],
      ] },
      { t: 'p', x: "Sinonimlar qatorida ma'nosi eng betaraf va eng ko'p ishlatiladigan so'z **dominanta** (bosh so'z) deyiladi: **yuz**, chehra, bet, aft, bashara." },
      { t: 'w', x: "Omonim bilan ko'p ma'noli so'zni adashtirmang: ma'nolar orasida bog'lanish bo'lsa — ko'p ma'noli so'z, bo'lmasa — omonim." },
      { t: 'h', x: "4. Eskirgan va yangi so'zlar" },
      { t: 'l', items: [
        "Tarixiy so'z (istorizm) — narsaning o'zi yo'qolgan: **mingboshi**.",
        "Arxaizm — narsa bor, lekin endi boshqa so'z bilan ataladi: **ulus** — xalq.",
        "Neologizm — tilga yangi kirgan so'z.",
        "Atama (termin) — fan yoki sohaga oid tushuncha nomi: **undosh, kesim**.",
      ] },
      { t: 'h', x: '5. Iboralar' },
      { t: 'p', x: "Ibora — ikki va undan ortiq so'zdan tuzilgan, bitta ko'chma ma'no bildiradigan turg'un birikma: **ko'zini bo'yamoq** — aldamoq. Ibora gapda yaxlit holda bitta gap bo'lagi bo'ladi." },
    ],
    examples: [
      { q: "«Butun zal qarsak chaldi» gapida ma'no qaysi usulda ko'chgan?", steps: [
        "Zal qarsak chalmaydi — zaldagi odamlar chaladi.",
        "Zal va undagi odamlar orasida o'xshashlik emas, aloqadorlik bor.",
      ], answer: 'metonimiya' },
      { q: "«Ot» (hayvon) va «ot» (otmoq) so'zlari qanday munosabatda?", steps: [
        'Shakli bir xil.',
        "Ma'nolari orasida hech qanday bog'lanish yo'q.",
      ], answer: 'omonim' },
      { q: "«Yuz, chehra, bet, bashara» qatorida dominantani toping.", steps: [
        "**chehra** — ijobiy, **bashara** — salbiy bo'yoqqa ega; **bet** so'zlashuvga xos.",
        "Betaraf va eng ko'p ishlatiladigani qoladi.",
      ], answer: 'yuz' },
    ],
    groups: [{ questions: bank('ona-leksika', [
      ["Qaysi birikmada «oltin» so'zi ko'chma ma'noda qo'llangan?", ['oltin kuz', 'oltin uzuk', 'oltin tanga', 'oltin bilaguzuk'], "Kuz oltindan yasalmagan, rangi bilan oltinga o'xshatilgan."],
      ["«Stolning oyog'i» birikmasida ma'no qaysi usulda ko'chgan?", ['Metafora', 'Metonimiya', 'Sinekdoxa', 'Kinoya'], "Ma'no o'xshashlik asosida ko'chgan — metafora."],
      ["«Men Navoiyni sevib o'qiyman» gapida ma'no qaysi usulda ko'chgan?", ['Metonimiya', 'Metafora', 'Sinekdoxa', 'Kinoya'], "Muallif nomi bilan uning asari atalgan — aloqadorlik asosidagi ko'chish."],
      ["«Uning qo'rasida yigirma tuyoq qo'y bor» gapida ma'no qaysi usulda ko'chgan?", ['Sinekdoxa', 'Metafora', 'Metonimiya', 'Kinoya'], "Qism (tuyoq) orqali butun (qo'y) ifodalangan."],
      ["«Yuz, chehra, bet, aft, bashara» qatorida dominanta (bosh so'z) qaysi?", ['yuz', 'chehra', 'aft', 'bashara'], "Dominanta — eng betaraf va ko'p ishlatiladigan so'z."],
      ["Qaysi so'z salbiy bo'yoqqa ega?", ['bashara', 'yuz', 'chehra', 'jamol'], "**chehra** va **jamol** — ijobiy, **yuz** — betaraf."],
      ["Qaysi so'zning omonimi bor?", ['yoz', 'kitob', 'daraxt', 'maktab'], "**yoz** — fasl va **yoz** — yozmoq fe'lining buyruq shakli."],
      ["Paronimlar qaysi qatorda berilgan?", ['abzal — afzal', 'katta — ulkan', 'oq — qora', 'tez — sekin'], "**abzal** — ot anjomi, **afzal** — yaxshiroq, ustun: talaffuzi yaqin, ma'nosi boshqa."],
      ["«Yosh bola» va «ko'z yoshi» birikmalaridagi «yosh» so'zlari qanday munosabatda?", ['Omonim', "Ko'p ma'noli so'z", 'Sinonim', 'Paronim'], "Shakli bir xil, ma'nolari orasida bog'lanish yo'q."],
      ["«Odam tishi» va «arra tishi» birikmalaridagi «tish» — bu:", ["ko'p ma'noli so'z", 'omonim', 'paronim', 'antonim'], "Ikkinchi ma'no birinchisidan o'xshashlik asosida kelib chiqqan, demak ular bog'langan."],
      ["«Ko'ngli tog'dek ko'tarildi» iborasining ma'nosi qaysi?", ['xursand bo\'ldi', "xafa bo'ldi", 'charchadi', "qo'rqdi"], "Bu ibora ruhi ko'tarilib, quvongan kishi haqida aytiladi."],
      ["«Ko'zini bo'yamoq» iborasining ma'nosi qaysi?", ['aldamoq', 'bezanmoq', "yig'lamoq", 'charchamoq'], "Ibora butunicha bitta ko'chma ma'no bildiradi: aldamoq."],
      ["Hozir ham mavjud narsaning eskirgan nomi nima deyiladi?", ['Arxaizm', "Tarixiy so'z", 'Neologizm', 'Atama'], "Tarixiy so'zda narsaning o'zi yo'qolgan, arxaizmda esa faqat nomi almashgan."],
      ["Tilshunoslikka oid atama qaysi qatorda berilgan?", ['undosh', 'bulut', 'daryo', 'daraxt'], "**undosh** — tilshunoslik tushunchasining nomi."],
      ["«Saxiy» so'zining antonimini toping.", ['xasis', "qo'li ochiq", 'mehribon', 'boy'], "**saxiy** — qo'li ochiq, **xasis** — ziqna."],
    ]) }],
  },

  // ───────────────────────── Morfologiya ─────────────────────────
  {
    id: 'morfologiya',
    theory: [
      { t: 'h', x: "1. So'z turkumlari" },
      { t: 'tb', head: ['Guruh', 'Turkumlar'], rows: [
        ['Mustaqil', "fe'l, ot, sifat, son, olmosh, ravish"],
        ['Yordamchi', "ko'makchi, bog'lovchi, yuklama"],
        ['Alohida', "undov so'z, taqlid so'z, modal so'z"],
      ] },
      { t: 'p', x: "Mustaqil so'zlar so'roqqa javob bo'ladi va gap bo'lagi vazifasida keladi; yordamchi so'zlar so'roqqa javob bo'lmaydi." },
      { t: 'h', x: '2. Kelishiklar' },
      { t: 'tb', head: ['Kelishik', "Qo'shimcha", "So'roq"], rows: [
        ['Bosh', '—', 'kim? nima?'],
        ['Qaratqich', '**-ning**', 'kimning? nimaning?'],
        ['Tushum', '**-ni**', 'kimni? nimani?'],
        ["Jo'nalish", '**-ga, -ka, -qa**', 'kimga? qayerga?'],
        ["O'rin-payt", '**-da**', 'kimda? qayerda?'],
        ['Chiqish', '**-dan**', 'kimdan? qayerdan?'],
      ] },
      { t: 'h', x: '3. Sifat, son, olmosh' },
      { t: 'l', items: [
        "Asliy sifat belgini to'g'ridan to'g'ri bildiradi: **ko'k, katta**; nisbiy sifat joy, payt yoki narsaga nisbatan: **kuzgi, uydagi**.",
        "Son turlari: sanoq (**besh**), dona (**beshta**), jamlovchi (**beshov, beshala**), taqsim (**beshtadan**), chama (**beshtacha**), tartib (**beshinchi**).",
        "Olmosh turlari: kishilik (**men, sen, u**), ko'rsatish (**bu, shu**), so'roq (**kim, nima**), belgilash (**hamma, har kim**), bo'lishsizlik (**hech kim**), gumon (**kimdir, allakim**), o'zlik (**o'z**).",
      ] },
      { t: 'h', x: "4. Fe'l" },
      { t: 'l', items: [
        "O'timli fe'l tushum kelishigidagi so'zni talab qiladi: **(nimani?) yozmoq**; o'timsiz fe'l talab qilmaydi: **uxlamoq**.",
        "Vazifa shakllari: harakat nomi (**o'qish**), sifatdosh (**o'qigan**), ravishdosh (**o'qib**).",
        "Zamonlar: o'tgan (**o'qidi**), hozirgi (**o'qiyapti**), kelasi (**o'qimoqchi**).",
      ] },
      { t: 'w', x: "So'z turkumini shaklidan emas, gapdagi so'rog'idan biling: **Kecha keldi** — qachon? (ravish), **Tinch kecha edi** — nima? (ot)." },
    ],
    examples: [
      { q: "«Haqida» so'zi qaysi turkumga kiradi: «Kitob haqida gaplashdik»?", steps: [
        "So'zga alohida so'roq berib bo'lmaydi, u **kitob** so'zini fe'lga bog'layapti.",
        "Otdan keyin kelib, kelishikka yaqin ma'no bildirgan yordamchi so'z.",
      ], answer: "ko'makchi" },
      { q: "«Bugun o'nta kitob oldik» gapidagi sonning turini aniqlang.", steps: [
        "**-ta** qo'shimchasi narsalarni donalab sanashni bildiradi.",
      ], answer: 'dona son' },
      { q: "«Ko'rmoq» fe'li o'timlimi?", steps: [
        "**Nimani?** so'rog'ini berib ko'ramiz: **filmni ko'rmoq** — bog'lanadi.",
      ], answer: "o'timli" },
    ],
    groups: [{ questions: bank('ona-morfologiya', [
      ["Yordamchi so'z turkumlari qaysi qatorda berilgan?", ["ko'makchi, bog'lovchi, yuklama", 'ot, sifat, son', 'undov, taqlid, modal', 'olmosh, ravish, yuklama'], "Undov, taqlid va modal so'zlar alohida guruhni tashkil etadi."],
      ["Atoqli ot qaysi qatorda berilgan?", ['Buxoro', 'shahar', 'daryo', 'talaba'], "Atoqli ot bir turdagi narsalardan birining maxsus nomi, bosh harf bilan yoziladi."],
      ["«Do'stimning kitobi qiziqarli ekan» gapidagi «do'stimning» qaysi kelishikda?", ['Qaratqich kelishigi', 'Tushum kelishigi', 'Bosh kelishik', 'Chiqish kelishigi'], "**-ning** — qaratqich kelishigi (kimning?)."],
      ["«Kitobim» so'zidagi egalik qo'shimchasi qaysi shaxs va sonni bildiradi?", ['I shaxs birlik', 'II shaxs birlik', 'III shaxs birlik', "I shaxs ko'plik"], "**-im** — mening; II shaxs — **kitobing**, I shaxs ko'plik — **kitobimiz**."],
      ["Asliy sifatni toping.", ["ko'k", 'kuzgi', 'uydagi', 'ertalabki'], "**kuzgi, uydagi, ertalabki** belgini payt yoki joyga nisbatan bildiradi — nisbiy sifatlar."],
      ["Jamlovchi sonni toping.", ["to'rtov", "to'rtta", "to'rtinchi", "to'rttadan"], "**-ov, -ovlon, -ala** — jamlovchi son qo'shimchalari."],
      ["Kishilik olmoshini toping.", ['biz', 'bu', 'kim', 'barcha'], "**bu** — ko'rsatish, **kim** — so'roq, **barcha** — belgilash olmoshi."],
      ["O'zlik olmoshini toping.", ["o'z", 'men', 'shu', 'hamma'], "O'zlik olmoshi bitta: **o'z**."],
      ["«U asta gapirdi» gapidagi «asta» ravishning qaysi turi?", ['Holat ravishi', 'Payt ravishi', "O'rin ravishi", 'Miqdor-daraja ravishi'], "Qanday? so'rog'iga javob bo'lib, harakatning bajarilish holatini bildiradi."],
      ["O'tgan zamon fe'lini toping.", ["o'qidi", "o'qiyapti", "o'qiydi", "o'qimoqchi"], "**-di** — o'tgan zamon qo'shimchasi."],
      ["O'timli fe'lni toping.", ['yozmoq', 'uxlamoq', 'kelmoq', 'kulmoq'], "**(nimani?) xatni yozmoq** — tushum kelishigidagi so'zni talab qiladi."],
      ["«Biz sayohat haqida gaplashdik» gapidagi «haqida» qaysi turkumga kiradi?", ["Ko'makchi", "Bog'lovchi", 'Yuklama', 'Ravish'], "Otdan keyin kelib, uni fe'lga bog'layapti."],
      ["Taqlid so'zni toping.", ['taq-tuq', 'eh', 'balki', 'lekin'], "**taq-tuq** tovushga taqlid; **eh** — undov, **balki** — modal so'z, **lekin** — bog'lovchi."],
      ["«Voy, qanday chiroyli!» gapidagi «voy» qaysi turkumga kiradi?", ["Undov so'z", "Taqlid so'z", "Modal so'z", 'Yuklama'], "Undov so'z his-tuyg'uni bildiradi."],
      ["«Kitob o'qish foydali» gapidagi «o'qish» fe'lning qaysi shakli?", ['Harakat nomi', 'Sifatdosh', 'Ravishdosh', "Sof fe'l"], "**-(i)sh** qo'shimchasi harakat nomini hosil qiladi."],
    ]) }],
  },

  // ───────────────────────── Sintaksis ─────────────────────────
  {
    id: 'sintaksis',
    theory: [
      { t: 'h', x: "1. So'z birikmasi" },
      { t: 'p', x: "So'z birikmasida bir so'z hokim, ikkinchisi tobe bo'ladi. Tobe so'z hokim so'zga uch usulda bog'lanadi:" },
      { t: 'tb', head: ['Usul', 'Belgisi', 'Misol'], rows: [
        ['Moslashuv', "**-ning** + egalik qo'shimchasi", "**daftarning varag'i**"],
        ['Boshqaruv', "Boshqa kelishiklar yoki ko'makchi", "**kitobni o'qimoq**"],
        ['Bitishuv', "Qo'shimchasiz, ohang va tartib", '**yangi uy**'],
      ] },
      { t: 'h', x: "2. Gap bo'laklari" },
      { t: 'tb', head: ["Bo'lak", "So'rog'i", 'Misol'], rows: [
        ['Ega', 'kim? nima?', "**Bolalar** o'ynadi."],
        ['Kesim', "nima qildi? kim? nima?", 'Onam — **shifokor**.'],
        ["To'ldiruvchi", 'kimni? kimga? nimadan?', '**Xatni** yozdim.'],
        ['Aniqlovchi', 'qanday? kimning?', '**Qizil** gul uzdi.'],
        ['Hol', 'qachon? qayerda? nima uchun?', '**Kechqurun** keldi.'],
      ] },
      { t: 'p', x: "Tushum kelishigidagi to'ldiruvchi — vositasiz, boshqa kelishikdagi yoki ko'makchili to'ldiruvchi — vositali." },
      { t: 'h', x: '3. Gap turlari' },
      { t: 'l', items: [
        "Ifoda maqsadiga ko'ra: darak, so'roq, buyruq (istak) gap.",
        "Tuzilishiga ko'ra: sodda gap (bitta kesimlik markazi) va qo'shma gap (ikki va undan ortiq).",
      ] },
      { t: 'h', x: "4. Qo'shma gaplar" },
      { t: 'tb', head: ['Tur', "Bog'lovchi vosita", 'Misol'], rows: [
        ["Bog'langan", '**va, lekin, ammo, yo**', "**Qo'ng'iroq chalindi va dars boshlandi.**"],
        ['Ergash gapli', "**-sa, chunki, -ki, shuning uchun**", "**Yomg'ir yog'sa, uyda qolamiz.**"],
        ["Bog'lovchisiz", 'faqat ohang', "**Kun botdi, salqin tushdi.**"],
        ["Ko'chirma gapli", 'muallif gapi', "**«Keldim», — dedi Ali.**"],
      ] },
      { t: 'w', x: "Undalma, kirish so'z va kiritma gap boshqa bo'laklar bilan grammatik bog'lanmaydi va gap bo'lagi hisoblanmaydi." },
    ],
    examples: [
      { q: "«Men do'stimga xat yozdim» gapini bo'laklarga ajrating.", steps: [
        "Kesim — **yozdim** (nima qildim?), ega — **men** (kim?).",
        "**xat** — nimani? (belgisiz tushum kelishigi) — vositasiz to'ldiruvchi.",
        "**do'stimga** — kimga? — vositali to'ldiruvchi.",
      ], answer: "ega, vositali to'ldiruvchi, vositasiz to'ldiruvchi, kesim" },
      { q: "«Shaharga bormoq» birikmasida bog'lanish usulini toping.", steps: [
        "Hokim so'z — **bormoq**, tobe so'z — **shaharga**.",
        "Fe'l tobe so'zdan jo'nalish kelishigini talab qilyapti.",
      ], answer: 'boshqaruv' },
      { q: "«Kasal bo'lgani uchun kelmadi» — nima uchun kelmadi?", steps: [
        "**Kasal bo'lgani uchun** kesimga bog'lanib, sababni bildiradi.",
      ], answer: 'sabab holi' },
    ],
    groups: [{ questions: bank('ona-sintaksis', [
      ["«Bog'da bolalar o'ynadi» gapida ega qaysi so'z?", ['bolalar', "bog'da", "o'ynadi", 'ega yo\'q'], "Kim o'ynadi? — **bolalar**. Ega gap boshida kelishi shart emas."],
      ["«Onam — shifokor» gapida «shifokor» qaysi gap bo'lagi?", ['Kesim', 'Ega', 'Aniqlovchi', "To'ldiruvchi"], "Ega haqida hukm bildiradi, ot bilan ifodalangan kesim."],
      ["Ot-kesimli gapni toping.", ['Ukam — talaba.', "Ukam o'qiydi.", 'Ukam uxladi.', 'Ukam ketyapti.'], "Kesim **talaba** oti bilan ifodalangan."],
      ["«Men do'stimga sovg'a berdim» gapida «do'stimga» qaysi gap bo'lagi?", ["Vositali to'ldiruvchi", "Vositasiz to'ldiruvchi", 'Ega', "O'rin holi"], "Jo'nalish kelishigidagi (kimga?) to'ldiruvchi — vositali."],
      ["«U qizil gul uzdi» gapida «qizil» qaysi gap bo'lagi?", ['Sifatlovchi aniqlovchi', 'Qaratqich aniqlovchi', 'Hol', "To'ldiruvchi"], "Qanday? so'rog'iga javob bo'lib, **gul** otiga bog'langan."],
      ["«Talabalar kutubxonada tayyorlanishdi» gapida «kutubxonada» qaysi gap bo'lagi?", ["O'rin holi", 'Payt holi', "Vositali to'ldiruvchi", 'Aniqlovchi'], "Qayerda? so'rog'iga javob bo'ladi."],
      ["«U charchagani uchun erta yotdi» gapida «charchagani uchun» qaysi hol?", ['Sabab holi', 'Maqsad holi', 'Payt holi', 'Holat holi'], "Nima uchun, nima sababdan yotdi? — charchagani uchun."],
      ["«Kitobni o'qimoq» birikmasida so'zlar qaysi usulda bog'langan?", ['Boshqaruv', 'Moslashuv', 'Bitishuv', "Bog'lovchi yordamida"], "Fe'l tobe so'zning tushum kelishigida bo'lishini talab qilgan."],
      ["«Daftarning varag'i» birikmasida so'zlar qaysi usulda bog'langan?", ['Moslashuv', 'Boshqaruv', 'Bitishuv', "Bog'lovchi yordamida"], "Qaratqich kelishigi va egalik qo'shimchasi bir-biriga moslashgan."],
      ["«Yangi uy» birikmasida so'zlar qaysi usulda bog'langan?", ['Bitishuv', 'Moslashuv', 'Boshqaruv', "Bog'lovchi yordamida"], "Tobe so'z hech qanday qo'shimchasiz, tartib va ohang yordamida bog'langan."],
      ["«Eshikni yoping.» — ifoda maqsadiga ko'ra qanday gap?", ['Buyruq gap', 'Darak gap', "So'roq gap", "Qo'shma gap"], "Tinglovchini harakatga undaydi. Gap oxirida nuqta bo'lishi ham mumkin."],
      ["Qaysi gapda egani tiklab bo'lmaydi?", ["Bu suvda cho'milib bo'lmaydi.", 'Darsga keldim.', "Kitobni o'qiding.", 'Ertaga boramiz.'], "Qolganlarida shaxs-son qo'shimchasi egani ko'rsatadi: **men, sen, biz**."],
      ["«Yomg'ir yog'sa, uyda qolamiz» — bu qanday gap?", ["Ergash gapli qo'shma gap", "Bog'langan qo'shma gap", "Bog'lovchisiz qo'shma gap", 'Sodda gap'], "Birinchi gap **-sa** yordamida ikkinchisiga tobe bog'lanib, shartni bildiradi."],
      ["«Albatta, u keladi» gapidagi «albatta» nima?", ["Kirish so'z", 'Undalma', 'Ega', 'Hol'], "So'zlovchining ishonchini bildiradi, boshqa bo'laklar bilan grammatik bog'lanmaydi."],
      ["«\u201CDaftarlarni oching\u201D, — dedi ustoz» — bu qanday gap?", ["Ko'chirma gapli qo'shma gap", "Bog'langan qo'shma gap", "Bog'lovchisiz qo'shma gap", 'Sodda gap'], "Ustozning gapi o'zgartirilmasdan, muallif gapi bilan birga berilgan."],
    ]) }],
  },

  // ───────────────────────── Imlo va punktuatsiya ─────────────────────────
  {
    id: 'imlo',
    theory: [
      { t: 'h', x: "1. x va h" },
      { t: 'tb', head: ['Harf', "So'zlar"], rows: [
        ['**x**', '**xabar, xona, xursand, baxt, xalq, xizmat**'],
        ['**h**', '**hayot, havo, shahar, rahmat, bahor, hamma**'],
      ] },
      { t: 'h', x: '2. Tutuq belgisi' },
      { t: 'p', x: "Tutuq belgisi unlidan keyin shu unlining cho'ziqroq aytilishini, undoshdan keyin esa keyingi unlining ajratib aytilishini bildiradi: **va'da, ma'no, san'at, qal'a**." },
      { t: 'h', x: "3. Qo'shib, ajratib va chiziqcha bilan yozish" },
      { t: 'tb', head: ['Yozilishi', 'Nimalar', 'Misol'], rows: [
        ["Qo'shib", "**-mi, -gina, -oq** yuklamalari; **alla-** bilan olmoshlar", '**keldimi, allakim, bugun**'],
        ['Ajratib', "**hech, har** bilan olmosh va ravishlar", '**hech kim, har qachon**'],
        ['Chiziqcha bilan', "Juft va takroriy so'zlar; **-ku, -chi, -u, -yu, -da** yuklamalari; arab raqamli tartib son", "**ota-ona, keldi-ku, 5-sinf**"],
      ] },
      { t: 'w', x: "Rim raqamidan keyin chiziqcha qo'yilmaydi: **V sinf**, lekin **5-sinf**." },
      { t: 'h', x: '4. Bosh harf' },
      { t: 'p', x: "Atoqli otlar bosh harf bilan yoziladi. Joy nomi yonidagi tur otlari kichik harfda qoladi: **Toshkent shahri**, **Zarafshon daryosi**." },
      { t: 'h', x: '5. Tinish belgilari' },
      { t: 'l', items: [
        "Vergul: undalma, kirish so'z, uyushiq bo'laklar orasida; **lekin, ammo, biroq, chunki** dan oldin.",
        "Tire: ega va kesim ot bilan ifodalanib, orada to'xtam bo'lsa: **Kitob — bilim manbai.**",
        "Ikki nuqta: umumlashtiruvchi so'zdan keyin uyushiq bo'laklar sanalsa.",
        "Uyushiq bo'laklar bitta **va** bilan bog'lansa, undan oldin vergul qo'yilmaydi.",
      ] },
    ],
    examples: [
      { q: "«Keldi» so'ziga «-ku» yuklamasi qanday qo'shib yoziladi?", steps: [
        "**-ku** chiziqcha bilan yoziladigan yuklamalar qatorida.",
      ], answer: 'keldi-ku' },
      { q: "«Bozorda mevalar ko'p ( ) olma, uzum, anor» — qaysi belgi?", steps: [
        "**mevalar** — umumlashtiruvchi so'z, undan keyin uyushiq bo'laklar sanalgan.",
      ], answer: 'ikki nuqta' },
      { q: "«7 sinf» yozuvini tuzating.", steps: [
        "Arab raqami bilan yozilgan tartib sonda **-(i)nchi** o'rniga chiziqcha qo'yiladi.",
      ], answer: '7-sinf' },
    ],
    groups: [{ questions: bank('ona-imlo', [
      ["Qaysi so'z to'g'ri yozilgan?", ['xursand', 'hurmo', 'xavo', 'baxor'], "To'g'risi: **xurmo, havo, bahor**."],
      ["Qaysi so'z xato yozilgan?", ['raxmat', 'baxt', 'shahar', 'xona'], "To'g'risi: **rahmat**."],
      ["Qaysi so'z to'g'ri yozilgan?", ["va'da", "vad'a", 'vada', "v'ada"], "Tutuq belgisi birinchi unlidan keyin qo'yiladi: **va'da**."],
      ["Qaysi so'z to'g'ri yozilgan?", ['murojaat', 'murojat', "muroja'at", 'murajaat'], "**Murojaat** — ikki **a** yonma-yon, tutuq belgisisiz yoziladi."],
      ["Qaysi so'z to'g'ri yozilgan?", ['tashabbus', 'tashabus', 'tashshabus', 'tashabbuz'], "**Tashabbus** — ikkita **b** bilan yoziladi."],
      ["Chiziqcha bilan to'g'ri yozilgan so'zni toping.", ['yosh-qari', 'hech-kim', 'kitob-xon', 'bu-gun'], "Juft so'zlar chiziqcha bilan yoziladi; **hech kim** — ajratib, **kitobxon, bugun** — qo'shib."],
      ["Qaysi yozuv to'g'ri?", ['hech qachon', 'hechqachon', 'hech-qachon', 'hechqa chon'], "**hech** so'zi o'zidan keyingi so'zdan ajratib yoziladi."],
      ["Qaysi yozuv to'g'ri?", ['5-sinf', '5 sinf', '5sinf', 'V-sinf'], "Arab raqamidan keyin chiziqcha qo'yiladi, rim raqamidan keyin qo'yilmaydi."],
      ["Yuklama qaysi qatorda to'g'ri yozilgan?", ['keldi-ku', 'keldiku', 'keldi ku', 'kel-diku'], "**-ku** yuklamasi chiziqcha bilan yoziladi."],
      ["Yuklama qaysi qatorda to'g'ri yozilgan?", ['bordingmi', 'bording-mi', 'bording mi', 'bor-dingmi'], "**-mi** yuklamasi so'zga qo'shib yoziladi."],
      ["Qaysi yozuv to'g'ri?", ['Zarafshon daryosi', 'zarafshon daryosi', 'Zarafshon Daryosi', 'zarafshon Daryosi'], "Atoqli ot bosh harfda, tur oti (**daryosi**) kichik harfda yoziladi."],
      ["Tinish belgisi qaysi gapda to'g'ri qo'yilgan?", ['Salima, kitobni ber.', 'Salima kitobni, ber.', 'Salima: kitobni ber.', 'Salima — kitobni ber.'], "Undalma vergul bilan ajratiladi."],
      ["«Bog'imizda mevalar ko'p ( ) olma, nok, behi.» Qavs o'rniga qaysi belgi qo'yiladi?", ['ikki nuqta', 'vergul', 'nuqta', 'nuqtali vergul'], "Umumlashtiruvchi so'zdan keyin uyushiq bo'laklar sanalyapti."],
      ["«Vatan ( ) muqaddas maskan.» Qavs o'rniga qaysi belgi qo'yiladi?", ['tire', 'vergul', 'ikki nuqta', "belgi qo'yilmaydi"], "Ega va kesim ot bilan ifodalangan, ular orasiga tire qo'yiladi."],
      ["«Havo sovuq edi ( ) lekin hech kim ketmadi.» Qavs o'rniga qaysi belgi qo'yiladi?", ['vergul', 'tire', 'ikki nuqta', "belgi qo'yilmaydi"], "Zidlov bog'lovchisi **lekin** dan oldin vergul qo'yiladi."],
    ]) }],
  },

  // ───────────────────────── Uslubiyat ─────────────────────────
  {
    id: 'uslubiyat',
    theory: [
      { t: 'h', x: '1. Nutq uslublari' },
      { t: 'tb', head: ['Uslub', "Qayerda qo'llanadi", 'Belgisi'], rows: [
        ["So'zlashuv", 'Kundalik suhbat', "Erkinlik, yuklama va undovlar: **Kela qol!**"],
        ['Rasmiy-idoraviy', 'Ariza, qaror, shartnoma', "Qolip iboralar: **shuni ma'lum qilamanki**"],
        ['Ilmiy', 'Darslik, maqola', "Atamalar, aniq ta'rif, o'z ma'no"],
        ['Publitsistik', 'Gazeta, jurnal, chiqish', "Ta'sirchanlik, ijtimoiy mavzu"],
        ['Badiiy', "She'r, hikoya, roman", "Obrazlilik, ko'chma ma'no"],
      ] },
      { t: 'h', x: '2. Tasvir vositalari' },
      { t: 'tb', head: ['Vosita', 'Mohiyati', 'Misol'], rows: [
        ["O'xshatish (tashbeh)", '**-dek, -day, kabi, singari** yordamida qiyoslash', '**oydek yuz**'],
        ['Jonlantirish', "Narsaga insonga xos xususiyat berish", '**Shamol ertak aytdi.**'],
        ["Mubolag'a", "O'ta bo'rttirish", "**Ko'z yoshi daryo bo'ldi.**"],
        ['Sifatlash (epitet)', 'Obrazli aniqlovchi', '**kumush qish**'],
        ['Tazod', "Zid tushunchalarni yonma-yon qo'yish", '**Kattaga hurmat, kichikka izzat.**'],
        ['Kinoya', "Aksini nazarda tutib aytish", '**Xo\'p «chaqqon» ekansan!** (sekin odamga)'],
      ] },
      { t: 'h', x: '3. Uslubiy xatolar' },
      { t: 'l', items: [
        "Ortiqcha so'z: **o'zimning shaxsiy tarjimayi holim** — tarjimayi hol shundoq ham o'ziniki bo'ladi.",
        "Kelishikni adashtirish: **Kitobni varag'i** emas, **kitobning varag'i**; **maktabda ketdi** emas, **maktabga ketdi**.",
        "Uslubni aralashtirish: arizada **bervoring, xullas** kabi so'zlashuvga xos so'zlar o'rinsiz.",
      ] },
    ],
    examples: [
      { q: "«Arizamni ko'rib chiqishingizni so'rayman» — qaysi uslub?", steps: [
        "Matn turi — ariza, ya'ni hujjat.",
        "**ko'rib chiqishingizni so'rayman** — tayyor qolip ibora.",
      ], answer: 'rasmiy-idoraviy uslub' },
      { q: "«Daraxtlar bahorni qarsak chalib kutib oldi» — qaysi tasvir vositasi?", steps: [
        "Qarsak chalish — insonga xos harakat.",
        "Bu xususiyat daraxtlarga ko'chirilgan.",
      ], answer: 'jonlantirish' },
      { q: "«Ukam litseyda ketdi» gapidagi xatoni tuzating.", steps: [
        "**ketdi** fe'li **qayerga?** so'rog'ini talab qiladi.",
        "Demak, jo'nalish kelishigi kerak: **-ga**.",
      ], answer: 'Ukam litseyga ketdi.' },
    ],
    groups: [{ questions: bank('ona-uslubiyat', [
      ["Ariza, qaror va shartnomalar qaysi uslubda yoziladi?", ['Rasmiy-idoraviy uslub', 'Ilmiy uslub', 'Badiiy uslub', "So'zlashuv uslubi"], "Bu uslubga aniqlik va qolip iboralar xos."],
      ["«Uchburchak ichki burchaklarining yig'indisi 180 gradusga teng.» Bu gap qaysi uslubga xos?", ['Ilmiy uslub', 'Badiiy uslub', "So'zlashuv uslubi", 'Rasmiy-idoraviy uslub'], "Atamalar o'z ma'nosida qo'llangan, fikr isbotlangan haqiqat sifatida berilgan."],
      ["«Voy, kela qolsang-chi, choy sovib qoldi!» Bu gap qaysi uslubga xos?", ["So'zlashuv uslubi", 'Ilmiy uslub', 'Rasmiy-idoraviy uslub', 'Publitsistik uslub'], "Undov so'z, **-chi** yuklamasi va erkin ohang so'zlashuvga xos."],
      ["Gazeta va jurnallardagi ijtimoiy mavzuli maqolalar qaysi uslubda yoziladi?", ['Publitsistik uslub', 'Rasmiy-idoraviy uslub', "So'zlashuv uslubi", 'Ilmiy uslub'], "Publitsistik uslub — matbuot va ommaviy axborot uslubi."],
      ["Obrazlilik va ko'chma ma'noli so'zlar eng ko'p qaysi uslubga xos?", ['Badiiy uslub', 'Ilmiy uslub', 'Rasmiy-idoraviy uslub', 'Publitsistik uslub'], "Badiiy uslubda tasvir vositalari o'quvchi hissiyotiga ta'sir qiladi."],
      ["Rasmiy-idoraviy uslubga xos iborani toping.", ["shuni ma'lum qilamanki", 'voy, qoyil', 'bir bor ekan', 'isbot talab qilinsin'], "**bir bor ekan** — ertakka, **isbot talab qilinsin** — ilmiy matnga xos."],
      ["«Yuzi oydek to'lin edi» gapida qaysi tasvir vositasi qo'llangan?", ["O'xshatish", 'Jonlantirish', "Mubolag'a", 'Kinoya'], "**-dek** qo'shimchasi yordamida yuz oyga qiyoslangan."],
      ["«Shamol daraxtlarga ertak aytdi» gapida qaysi tasvir vositasi qo'llangan?", ['Jonlantirish', "O'xshatish", 'Tazod', 'Kinoya'], "Ertak aytish insonga xos, bu yerda shamolga ko'chirilgan."],
      ["«Ko'z yoshi daryo bo'lib oqdi» gapida qaysi tasvir vositasi qo'llangan?", ["Mubolag'a", 'Tazod', 'Jonlantirish', 'Kinoya'], "Ko'z yoshining ko'pligi o'ta bo'rttirib ko'rsatilgan."],
      ["«Kumush qish keldi» gapidagi «kumush» qanday tasvir vositasi?", ['Sifatlash (epitet)', "Mubolag'a", 'Tazod', 'Kinoya'], "Obrazli aniqlovchi — sifatlash."],
      ["Doim kechikadigan do'stiga «Barakalla, juda erta kelding!» deyish qaysi vositaga misol?", ['Kinoya', "O'xshatish", 'Sifatlash', 'Jonlantirish'], "So'zlar teskari ma'noda aytilgan."],
      ["«Yaxshi topib gapirar, yomon qopib» maqolida qaysi vosita qo'llangan?", ['Tazod', 'Jonlantirish', "Mubolag'a", "O'xshatish"], "**yaxshi** va **yomon** zid qo'yilgan."],
      ["Qaysi gapda ortiqcha so'z bor?", ["Men o'zimning shaxsiy tarjimayi holimni yozdim.", 'Men tarjimayi holimni yozdim.', 'Ukam maktubni pochtaga topshirdi.', 'Biz kecha teatrga bordik.'], "Tarjimayi hol yozuvchining o'zi haqida bo'ladi, **o'zimning shaxsiy** ortiqcha."],
      ["Rasmiy arizaga mos gapni toping.", ["Menga ta'til berishingizni so'rayman.", "Menga bir ta'til bervoring.", "Xullas, ta'til kerak bo'p qoldi.", "Ta'til bo'lsa zo'r bo'lardi-da!"], "Qolganlarida so'zlashuvga xos so'z va shakllar bor."],
      ["Adabiy til me'yoriga mos gapni toping.", ['Akam shahardan keldi.', 'Men bozorda bordim.', 'Ukam maktabda ketdi.', "Kitobni varag'i yirtildi."], "To'g'risi: **bozorga bordim, maktabga ketdi, kitobning varag'i**."],
    ]) }],
  },

  // ───────────────────────── Adabiyot ─────────────────────────
  {
    id: 'adabiyot',
    theory: [
      { t: 'h', x: '1. Adabiy turlar' },
      { t: 'tb', head: ['Tur', 'Mohiyati', 'Janrlari'], rows: [
        ['Epik', 'Voqeani hikoya qiladi', 'hikoya, qissa, roman, doston'],
        ['Lirik', "His-tuyg'uni ifodalaydi", "g'azal, ruboiy, tuyuq, she'r"],
        ['Dramatik', "Sahnada ijro etish uchun, dialog asosida", 'drama, komediya, tragediya'],
      ] },
      { t: 'h', x: "2. Mumtoz she'riyat" },
      { t: 'tb', head: ['Tushuncha', "Izoh"], rows: [
        ['Bayt', 'Ikki misra'],
        ["G'azal", "Qofiyalanishi: **a-a, b-a, v-a...**"],
        ['Ruboiy', "To'rt misrali falsafiy she'r"],
        ['Tuyuq', "To'rt misra, qofiyasi omonim (shakldosh) so'zlardan"],
        ["Matla'", "G'azalning birinchi bayti"],
        ["Maqta'", "G'azalning oxirgi bayti, ko'pincha taxallus shu yerda keladi"],
        ['Radif', "Qofiyadan keyin takrorlanadigan so'z"],
      ] },
      { t: 'h', x: '3. Adiblar va asarlar' },
      { t: 'tb', head: ['Adib', 'Asarlari'], rows: [
        ['Ahmad Yugnakiy', '**Hibat ul-haqoyiq**'],
        ['Alisher Navoiy', "**Xamsa, Lison ut-tayr, Mahbub ul-qulub, Muhokamat ul-lug'atayn**"],
        ['Zahiriddin Muhammad Bobur', "**Boburnoma**, g'azal va ruboiylar"],
        ['Hamza Hakimzoda Niyoziy', '**Boy ila xizmatchi**'],
        ['Abdulla Qodiriy', "**O'tkan kunlar, Mehrobdan chayon**"],
        ['Oybek', "**Qutlug' qon, Navoiy**"],
        ['Hamid Olimjon', '**Zaynab va Omon**'],
        ['Said Ahmad', "**Ufq, Kelinlar qo'zg'oloni**"],
        ["O'tkir Hoshimov", '**Dunyoning ishlari, Ikki eshik orasi**'],
        ['Erkin Vohidov', "**O'zbegim, Ruhlar isyoni**"],
      ] },
      { t: 'w', x: "**Alpomish** — muallifi noma'lum xalq dostoni. Yozma adabiyotda muallif ma'lum, xalq og'zaki ijodida — yo'q." },
    ],
    examples: [
      { q: "To'rt misrali she'rda qofiyalar «olma» (meva) va «olma» (olmaslik) so'zlaridan tuzilgan. Bu qaysi janr?", steps: [
        "Misralar soni ruboiyga ham, tuyuqqa ham mos.",
        "Qofiyalar shakldosh (omonim) so'zlardan — bu tuyuqning belgisi.",
      ], answer: 'tuyuq' },
      { q: "«Kelinlar qo'zg'oloni» qaysi adabiy turga kiradi?", steps: [
        'Asar sahna uchun yozilgan, qahramonlar dialogiga qurilgan.',
        'Janri — komediya.',
      ], answer: 'dramatik tur' },
      { q: "G'azalda shoir taxallusini odatda qaysi baytda keltiradi?", steps: [
        "Taxallus odatda she'r yakunida keladi.",
        "Oxirgi baytning nomi — **maqta'**.",
      ], answer: "maqta'" },
    ],
    groups: [{ questions: bank('ona-adabiyot', [
      ["«Mehrobdan chayon» romanining muallifi kim?", ['Abdulla Qodiriy', 'Oybek', "Cho'lpon", 'Said Ahmad'], "Romanning bosh qahramonlari — Anvar va Ra'no."],
      ["«Navoiy» romanini kim yozgan?", ['Oybek', 'Odil Yoqubov', 'Pirimqul Qodirov', 'Abdulla Qahhor'], "Oybekning tarixiy-biografik romani Alisher Navoiy hayotiga bag'ishlangan."],
      ["«Boburnoma» qanday asar?", ['Memuar asar', 'Doston', "G'azallar to'plami", 'Drama'], "Bobur unda o'z hayoti va ko'rgan-kechirganlarini nasrda bayon qilgan."],
      ["Ruboiy necha misradan iborat?", ['4', '2', '5', '8'], "Ruboiy — to'rt misrali she'r."],
      ["Tuyuqning asosiy belgisi nima?", ["qofiyasi omonim so'zlardan tuziladi", 'besh misradan iborat', 'qofiyasiz yoziladi', 'sahna uchun yoziladi'], "Tuyuqda shakldosh so'zlar qofiya bo'lib keladi."],
      ["G'azalning oxirgi bayti nima deyiladi?", ["Maqta'", "Matla'", 'Radif', 'Qofiya'], "**Maqta'** — oxirgi, **matla'** — birinchi bayt."],
      ["G'azalning birinchi bayti nima deyiladi?", ["Matla'", "Maqta'", 'Band', 'Radif'], "**Matla'** da ikkala misra o'zaro qofiyalanadi."],
      ["«Boy ila xizmatchi» dramasining muallifi kim?", ['Hamza Hakimzoda Niyoziy', "Mahmudxo'ja Behbudiy", 'Fitrat', 'Said Ahmad'], "Asar qahramonlari — G'ofir, Jamila, Solihboy."],
      ["«Ruhlar isyoni» dostonining muallifi kim?", ['Erkin Vohidov', 'Abdulla Oripov', 'Hamid Olimjon', "G'afur G'ulom"], "Doston bengal shoiri Nazrul Islom taqdiriga bag'ishlangan."],
      ["«Ikki eshik orasi» romanining muallifi kim?", ["O'tkir Hoshimov", 'Said Ahmad', 'Odil Yoqubov', "Tog'ay Murod"], "Roman urush davri va undan keyingi yillar odamlari haqida."],
      ["«Ufq» trilogiyasining muallifi kim?", ['Said Ahmad', 'Oybek', "O'tkir Hoshimov", 'Pirimqul Qodirov'], "Trilogiya xalqning urush va undan keyingi yillardagi hayotini tasvirlaydi."],
      ["«Zaynab va Omon» dostonini kim yozgan?", ['Hamid Olimjon', 'Erkin Vohidov', "Cho'lpon", 'Alisher Navoiy'], "Hamid Olimjon 1930-yillarda yaratgan doston."],
      ["«Alpomish» dostonida Alpomishning yori kim?", ['Barchin', 'Kumush', 'Zebi', 'Layli'], "**Kumush** — «O'tkan kunlar», **Zebi** — «Kecha va kunduz» qahramoni."],
      ["«O'tkan kunlar» romanining bosh qahramonlari kimlar?", ['Otabek va Kumush', "Anvar va Ra'no", "Yo'lchi va Gulnor", 'Farhod va Shirin'], "Anvar va Ra'no — «Mehrobdan chayon», Yo'lchi va Gulnor — «Qutlug' qon» qahramonlari."],
      ["Qaysi janr lirik turga kiradi?", ["g'azal", 'roman', 'qissa', 'komediya'], "Roman va qissa — epik, komediya — dramatik tur."],
    ]) }],
  },
]
