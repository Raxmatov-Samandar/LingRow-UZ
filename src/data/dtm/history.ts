// =============================================================================
// DTM Tarix — mavzular bo'yicha test savollari (original, LingRow uchun yozilgan).
// To'g'ri javob har doim options[answer]; ekranda variantlar aralashtiriladi.
// Mavzu kalitlari DtmHistory sahifasidagi `dtm.history.t.<key>` bilan bir xil.
// =============================================================================

export const HISTORY_TOPICS = [
  'ancientUz', 'medievalUz', 'khanates', 'colonial', 'soviet', 'independence',
  'ancientWorld', 'medievalWorld', 'modernWorld',
] as const
export type HistoryTopic = (typeof HISTORY_TOPICS)[number]

export interface DtmQuestion {
  id: string
  topic: HistoryTopic
  q: string
  options: [string, string, string, string]
  answer: 0 | 1 | 2 | 3
  /** Qisqa izoh — javobdan keyin ko'rsatiladi. */
  note?: string
}

const Q = (topic: HistoryTopic, n: number, q: string, options: DtmQuestion['options'], note?: string): DtmQuestion =>
  ({ id: `${topic}-${n}`, topic, q, options, answer: 0, note })

export const HISTORY_QUESTIONS: DtmQuestion[] = [
  // ─── O'zbekiston: qadimgi davr ───
  Q('ancientUz', 1, "\"Avesto\" qaysi dinning muqaddas kitobi?", ['Zardushtiylik', 'Buddizm', 'Moniylik', 'Nasroniylik'], "Avesto — zardushtiylikning muqaddas kitobi; uning ayrim qismlari O'rta Osiyo bilan bog'liq."),
  Q('ancientUz', 2, "Qadimgi So'g'diyonaning markaziy shahri qaysi?", ['Marokanda', 'Baqtra', 'Kat', 'Termiz'], "Marokanda — hozirgi Samarqand (Afrosiyob xarobalari)."),
  Q('ancientUz', 3, "Qadimgi Baqtriyaning poytaxti qaysi shahar edi?", ['Baqtra (Balx)', 'Marokanda', 'Kat', 'Ershi'], undefined),
  Q('ancientUz', 4, "Makedoniyalik Iskandarga qarshi So'g'diyonadagi qo'zg'olonga kim boshchilik qilgan?", ['Spitamen', "To'maris", 'Shiroq', 'Kanishka'], "Spitamen mil. av. 329–328-yillarda bosqinchilarga qarshi kurashgan."),
  Q('ancientUz', 5, "Ahamoniy podshosi Kir II ga qarshi kurashgan massaget malikasi kim?", ["To'maris", 'Spitamen', 'Shiroq', 'Nodira'], "Mil. av. 530-yilda Kir II massagetlar bilan jangda halok bo'lgan."),
  Q('ancientUz', 6, "Doro I qo'shinini cho'lga boshlab borib halok qilgan cho'pon kim?", ['Shiroq', 'Spitamen', "To'maris", 'Muqanna'], undefined),
  Q('ancientUz', 7, "Kushon podsholigining eng qudratli hukmdori kim hisoblanadi?", ['Kanishka', 'Kir II', 'Doro I', 'Antiox I'], "Kanishka davrida buddizm keng tarqalgan."),
  Q('ancientUz', 8, "Yunon-Baqtriya davlati qaysi davlatdan ajralib chiqqan?", ['Salavkiylar davlati', 'Ahamoniylar davlati', 'Kushon podsholigi', 'Eftaliylar davlati'], "Mil. av. III asr o'rtalarida Salavkiylardan ajralib chiqqan."),
  Q('ancientUz', 9, "Turk xoqonligi qaysi yilda tashkil topgan?", ['552-yil', '622-yil', '751-yil', '480-yil'], undefined),
  Q('ancientUz', 10, "Qadimgi Samarqand shahrining xarobalari qanday ataladi?", ['Afrosiyob', "Tuproqqal'a", "Ayritom", 'Varaxsha'], undefined),

  // ─── O'zbekiston: o'rta asrlar ───
  Q('medievalUz', 1, "VIII asr boshida Movarounnahrni bosib olishga rahbarlik qilgan arab noibi kim?", ['Qutayba ibn Muslim', 'Abu Muslim', 'Muqanna', 'Nasr ibn Sayyor'], undefined),
  Q('medievalUz', 2, "Somoniylar davlatining poytaxti qaysi shahar edi?", ['Buxoro', 'Samarqand', 'Urganch', 'Marv'], undefined),
  Q('medievalUz', 3, "Somoniylar davlatini kuchli markazlashgan davlatga aylantirgan hukmdor kim?", ['Ismoil Somoniy', 'Nasr II', "Mahmud G'aznaviy", 'Alptegin'], undefined),
  Q('medievalUz', 4, "Qoraxoniylar Buxoroni qaysi yilda egallagan?", ['999-yil', '1220-yil', '874-yil', '1370-yil'], "999-yilda Somoniylar davlati barham topdi."),
  Q('medievalUz', 5, "Xorazmda \"Ma'mun akademiyasi\"da faoliyat ko'rsatgan olimni ko'rsating.", ['Abu Rayhon Beruniy', 'Mirzo Ulug\'bek', 'Alisher Navoiy', 'Zahiriddin Bobur'], undefined),
  Q('medievalUz', 6, "Mo'g'ul bosqiniga qarshi qahramonona kurashgan Xorazmshoh kim?", ['Jaloliddin Manguberdi', 'Alouddin Muhammad', 'Otsiz', 'Takash'], undefined),
  Q('medievalUz', 7, "Amir Temur qaysi yilda tug'ilgan?", ['1336-yil', '1370-yil', '1405-yil', '1220-yil'], "Kesh (Shahrisabz) yaqinidagi Xo'ja Ilg'or qishlog'ida tug'ilgan."),
  Q('medievalUz', 8, "Amir Temur davlatining poytaxti qaysi shahar edi?", ['Samarqand', 'Buxoro', 'Hirot', 'Shahrisabz'], undefined),
  Q('medievalUz', 9, "\"Ziji jadidi Ko'ragoniy\" astronomik asarining muallifi kim?", ["Mirzo Ulug'bek", 'Abu Rayhon Beruniy', "Al-Farg'oniy", 'Ibn Sino'], undefined),
  Q('medievalUz', 10, "\"Boburnoma\" muallifi Hindistonda yangi sulolaga qaysi yilda asos solgan?", ['1526-yil', '1501-yil', '1405-yil', '1556-yil'], "1526-yilgi Panipat jangidan keyin Boburiylar davlati tashkil topgan."),

  // ─── Xonliklar davri ───
  Q('khanates', 1, "Shayboniylar davlatiga kim asos solgan?", ['Muhammad Shayboniyxon', 'Abdullaxon II', 'Ubaydullaxon', 'Abulxayrxon'], "1500-yilda Samarqandni egallagan."),
  Q('khanates', 2, "XVI asr oxirida Shayboniylar davlatini eng yuksak cho'qqiga olib chiqqan hukmdor kim?", ['Abdullaxon II', 'Muhammad Shayboniyxon', 'Imomqulixon', 'Shohmurod'], undefined),
  Q('khanates', 3, "Buxoroda 1601–1756-yillarda hukmronlik qilgan sulola qaysi?", ["Ashtarxoniylar (Joniylar)", "Mang'itlar", 'Shayboniylar', "Qo'ng'irotlar"], undefined),
  Q('khanates', 4, "Buxoro amirligida 1756-yildan hukmronlik qilgan sulola qaysi?", ["Mang'itlar", 'Ashtarxoniylar', "Qo'ng'irotlar", 'Minglar'], undefined),
  Q('khanates', 5, "Xiva xonligida XIX asr boshidan hukmronlik qilgan sulola qaysi?", ["Qo'ng'irotlar", "Mang'itlar", 'Minglar', 'Ashtarxoniylar'], undefined),
  Q('khanates', 6, "Qo'qon xonligiga kim asos solgan?", ['Shohruhbiy', 'Umarxon', 'Xudoyorxon', 'Olimxon'], "Xonlik XVIII asr boshida (1709-yil) tashkil topgan."),
  Q('khanates', 7, "Qo'qon xonligi Rossiya imperiyasi tomonidan qaysi yilda tugatilgan?", ['1876-yil', '1868-yil', '1873-yil', '1920-yil'], undefined),
  Q('khanates', 8, "Qo'qon xoni Umarxonning shoira rafiqasi kim?", ['Nodira', 'Uvaysiy', 'Zulfiya', 'Mahzuna'], undefined),
  Q('khanates', 9, "\"Feruz\" taxallusi bilan ijod qilgan Xiva xoni kim?", ['Muhammad Rahimxon II', 'Eltuzarxon', 'Abulg\'ozixon', 'Asfandiyorxon'], undefined),
  Q('khanates', 10, "\"Shajarayi turk\" asarining muallifi bo'lgan Xiva xoni kim?", ["Abulg'ozixon", 'Muhammad Rahimxon II', 'Anushaxon', 'Eltuzarxon'], undefined),

  // ─── Mustamlaka davri ───
  Q('colonial', 1, "Toshkent Rossiya qo'shinlari tomonidan qaysi yilda bosib olingan?", ['1865-yil', '1867-yil', '1876-yil', '1898-yil'], undefined),
  Q('colonial', 2, "Turkiston general-gubernatorligi qaysi yilda tashkil etilgan?", ['1867-yil', '1865-yil', '1873-yil', '1917-yil'], undefined),
  Q('colonial', 3, "Turkistonning birinchi general-gubernatori kim?", ['K. P. fon Kaufman', 'M. G. Chernyayev', 'M. D. Skobelev', 'A. N. Kuropatkin'], undefined),
  Q('colonial', 4, "Xiva xonligi Rossiyaga qaram bo'lgan Gandimiyon shartnomasi qaysi yilda tuzilgan?", ['1873-yil', '1868-yil', '1876-yil', '1886-yil'], undefined),
  Q('colonial', 5, "1898-yilgi Andijon qo'zg'oloniga kim boshchilik qilgan?", ['Dukchi eshon', 'Namoz botir', 'Mahmudxo\'ja Behbudiy', 'Polvonniyoz'], undefined),
  Q('colonial', 6, "1916-yilgi xalq qo'zg'oloniga nima sabab bo'lgan?", ["Mardikorlikka olish to'g'risidagi farmon", 'Yer islohoti', 'Temir yo\'l qurilishi', 'Paxta narxining oshishi'], undefined),
  Q('colonial', 7, "\"Padarkush\" dramasining muallifi kim?", ["Mahmudxo'ja Behbudiy", 'Abdulla Avloniy', 'Munavvarqori', 'Abdurauf Fitrat'], "Birinchi o'zbek dramasi hisoblanadi."),
  Q('colonial', 8, "Jadidlar ochgan yangi usuldagi maktablar qanday atalgan?", ['Usuli jadid (usuli savtiya) maktablari', 'Madrasalar', 'Rus-tuzem maktablari', 'Qorixonalar'], undefined),
  Q('colonial', 9, "Turkiston muxtoriyati qaysi shaharda e'lon qilingan?", ["Qo'qon", 'Toshkent', 'Samarqand', 'Buxoro'], "1917-yil noyabr oyida e'lon qilinib, 1918-yil fevralda tor-mor etilgan."),
  Q('colonial', 10, "\"Turkiy guliston yoxud axloq\" asarining muallifi kim?", ['Abdulla Avloniy', "Mahmudxo'ja Behbudiy", "Cho'lpon", 'Hamza'], undefined),

  // ─── Sovet davri ───
  Q('soviet', 1, "O'zbekiston SSR qaysi yilda tashkil topgan?", ['1924-yil', '1917-yil', '1930-yil', '1936-yil'], "Milliy-hududiy chegaralash natijasida tuzilgan."),
  Q('soviet', 2, "O'zbekiston SSRning birinchi poytaxti qaysi shahar bo'lgan?", ['Samarqand', 'Toshkent', 'Buxoro', "Qo'qon"], "1930-yilda poytaxt Toshkentga ko'chirilgan."),
  Q('soviet', 3, "O'zbekiston SSR Xalq Komissarlari Sovetining birinchi raisi kim?", ["Fayzulla Xo'jayev", 'Akmal Ikromov', 'Usmon Yusupov', 'Sharof Rashidov'], undefined),
  Q('soviet', 4, "1938-yilda qatag'on qurboni bo'lgan yozuvchilar qaysi qatorda berilgan?", ["Abdulla Qodiriy, Cho'lpon, Fitrat", "G'afur G'ulom, Oybek, Hamid Olimjon", 'Navoiy, Bobur, Mashrab', 'Erkin Vohidov, Abdulla Oripov, Zulfiya'], undefined),
  Q('soviet', 5, "Fashistlar Germaniyasi SSSRga qaysi sanada hujum qilgan?", ['1941-yil 22-iyun', '1939-yil 1-sentabr', '1945-yil 9-may', '1941-yil 7-dekabr'], undefined),
  Q('soviet', 6, "Toshkentdagi kuchli zilzila qaysi yilda sodir bo'lgan?", ['1966-yil', '1956-yil', '1976-yil', '1988-yil'], "1966-yil 26-aprelda."),
  Q('soviet', 7, "1959–1983-yillarda O'zbekiston Kompartiyasi MK birinchi kotibi bo'lgan rahbar kim?", ['Sharof Rashidov', 'Usmon Yusupov', 'Islom Karimov', 'Akmal Ikromov'], undefined),
  Q('soviet', 8, "1980-yillarda o'zbek xalqiga qarshi uyushtirilgan qatag'on kampaniyasi qanday nom olgan?", ['\"Paxta ishi\"', '\"Hujum\" harakati', 'Kollektivlashtirish', 'Qo\'riq yerlar'], undefined),
  Q('soviet', 9, "O'zbek tiliga davlat tili maqomi qaysi yilda berilgan?", ['1989-yil', '1991-yil', '1992-yil', '1995-yil'], "1989-yil 21-oktyabrda."),
  Q('soviet', 10, "Ikkinchi jahon urushi qaysi yillarda bo'lgan?", ['1939–1945-yillar', '1914–1918-yillar', '1941–1944-yillar', '1937–1941-yillar'], undefined),

  // ─── Mustaqillik davri ───
  Q('independence', 1, "O'zbekiston Respublikasining davlat mustaqilligi qachon e'lon qilingan?", ['1991-yil 31-avgust', '1991-yil 1-sentabr', '1992-yil 8-dekabr', '1990-yil 20-iyun'], "1-sentabr — Mustaqillik kuni sifatida nishonlanadi."),
  Q('independence', 2, "O'zbekiston Respublikasi Konstitutsiyasi qachon qabul qilingan?", ['1992-yil 8-dekabr', '1991-yil 31-avgust', '1993-yil 2-sentabr', '1994-yil 1-iyul'], undefined),
  Q('independence', 3, "Yangi tahrirdagi Konstitutsiya bo'yicha referendum qachon o'tkazilgan?", ['2023-yil 30-aprel', '2021-yil 24-oktyabr', '2019-yil 22-dekabr', '2016-yil 4-dekabr'], undefined),
  Q('independence', 4, "Milliy valyuta — so'm qachondan muomalaga kiritilgan?", ['1994-yil 1-iyul', '1993-yil 15-noyabr', '1992-yil 2-mart', '1995-yil 1-yanvar'], undefined),
  Q('independence', 5, "O'zbekiston BMTga qachon a'zo bo'lgan?", ['1992-yil 2-mart', '1991-yil 18-noyabr', '1992-yil 2-iyul', '1993-yil 2-sentabr'], undefined),
  Q('independence', 6, "O'zbekiston Respublikasining Davlat bayrog'i qachon qabul qilingan?", ['1991-yil 18-noyabr', '1992-yil 2-iyul', '1992-yil 10-dekabr', '1991-yil 31-avgust'], undefined),
  Q('independence', 7, "O'zbekiston Respublikasining Davlat gerbi qachon qabul qilingan?", ['1992-yil 2-iyul', '1991-yil 18-noyabr', '1992-yil 10-dekabr', '1994-yil 1-iyul'], undefined),
  Q('independence', 8, "O'zbekiston Respublikasining Davlat madhiyasi qachon qabul qilingan?", ['1992-yil 10-dekabr', '1992-yil 2-iyul', '1991-yil 18-noyabr', '1992-yil 8-dekabr'], undefined),
  Q('independence', 9, "Lotin yozuviga asoslangan o'zbek alifbosini joriy etish to'g'risidagi qonun qachon qabul qilingan?", ['1993-yil 2-sentabr', '1989-yil 21-oktyabr', '1995-yil 6-may', '1992-yil 8-dekabr'], undefined),
  Q('independence', 10, "O'zbekiston asoschilaridan biri bo'lgan Shanxay hamkorlik tashkiloti qaysi yilda tuzilgan?", ['2001-yil', '1991-yil', '1996-yil', '2005-yil'], undefined),

  // ─── Jahon: qadimgi dunyo ───
  Q('ancientWorld', 1, "Xeops piramidasi qaysi mamlakatda joylashgan?", ['Misr', 'Mesopotamiya', 'Yunoniston', 'Hindiston'], undefined),
  Q('ancientWorld', 2, "Xammurapi qonunlari qaysi davlatda yaratilgan?", ['Bobil', 'Misr', 'Rim', 'Xitoy'], undefined),
  Q('ancientWorld', 3, "Mixxat yozuvini kimlar yaratgan?", ['Shumerlar', 'Misrliklar', 'Yunonlar', 'Finikiyaliklar'], undefined),
  Q('ancientWorld', 4, "Birinchi Olimpiya o'yinlari qachon o'tkazilgan?", ['Mil. av. 776-yil', 'Mil. av. 490-yil', 'Mil. av. 1200-yil', 'Mil. 476-yil'], undefined),
  Q('ancientWorld', 5, "Buddizm qaysi mamlakatda vujudga kelgan?", ['Hindiston', 'Xitoy', 'Eron', 'Misr'], undefined),
  Q('ancientWorld', 6, "Buyuk Xitoy devorining asosiy qismini qurdirishni boshlagan imperator kim?", ['Qin Shi Huangdi', 'Konfutsiy', 'Ashoka', 'Ramses II'], undefined),
  Q('ancientWorld', 7, "Afina demokratiyasining \"oltin davri\" kimning nomi bilan bog'liq?", ['Perikl', 'Solon', 'Iskandar', 'Sezar'], undefined),
  Q('ancientWorld', 8, "Qadimgi Rimdagi eng yirik qullar qo'zg'oloniga kim boshchilik qilgan?", ['Spartak', 'Yuliy Sezar', 'Gannibal', 'Oktavian'], "Mil. av. 74–71-yillar."),
  Q('ancientWorld', 9, "Rimda imperiya tuzumini o'rnatgan birinchi imperator kim?", ['Oktavian Avgust', 'Yuliy Sezar', 'Neron', 'Konstantin'], "Mil. av. 27-yilda."),
  Q('ancientWorld', 10, "G'arbiy Rim imperiyasi qaysi yilda qulagan?", ['476-yil', '395-yil', '1453-yil', '800-yil'], "Bu sana qadimgi dunyo tarixining tugashi hisoblanadi."),

  // ─── Jahon: o'rta asrlar ───
  Q('medievalWorld', 1, "Islom dini qaysi asrda vujudga kelgan?", ['VII asr', 'V asr', 'IX asr', 'I asr'], undefined),
  Q('medievalWorld', 2, "Hijrat qaysi yilda sodir bo'lgan?", ['622-yil', '610-yil', '632-yil', '570-yil'], "Hijriy yil hisobi shu yildan boshlanadi."),
  Q('medievalWorld', 3, "Vizantiya imperiyasining poytaxti qaysi shahar edi?", ['Konstantinopol', 'Rim', 'Afina', 'Bag\'dod'], undefined),
  Q('medievalWorld', 4, "Konstantinopol Usmonli turklar tomonidan qaysi yilda egallangan?", ['1453-yil', '1204-yil', '1096-yil', '1517-yil'], undefined),
  Q('medievalWorld', 5, "Birinchi salib yurishi qaysi yilda boshlangan?", ['1096-yil', '1204-yil', '1066-yil', '1291-yil'], undefined),
  Q('medievalWorld', 6, "Buyuk Karl qaysi yilda imperator deb e'lon qilingan?", ['800-yil', '843-yil', '962-yil', '732-yil'], undefined),
  Q('medievalWorld', 7, "\"Buyuk erkinliklar xartiyasi\" (Magna Carta) qaysi mamlakatda qabul qilingan?", ['Angliya', 'Fransiya', 'Germaniya', 'Ispaniya'], "1215-yilda."),
  Q('medievalWorld', 8, "Yuz yillik urush qaysi davlatlar o'rtasida bo'lgan?", ['Angliya va Fransiya', 'Ispaniya va Portugaliya', 'Germaniya va Italiya', 'Rossiya va Shvetsiya'], undefined),
  Q('medievalWorld', 9, "Yevropada kitob bosish dastgohini kim ixtiro qilgan?", ['Iogann Gutenberg', 'Leonardo da Vinchi', 'Galiley', 'Kopernik'], undefined),
  Q('medievalWorld', 10, "Uyg'onish (Renessans) davri qaysi mamlakatda boshlangan?", ['Italiya', 'Angliya', 'Fransiya', 'Gollandiya'], undefined),

  // ─── Jahon: yangi va eng yangi davr ───
  Q('modernWorld', 1, "Xristofor Kolumb Amerikaga birinchi marta qaysi yilda yetib borgan?", ['1492-yil', '1498-yil', '1519-yil', '1453-yil'], undefined),
  Q('modernWorld', 2, "Birinchi marta dunyo bo'ylab suzib chiqqan ekspeditsiyaga kim rahbarlik qilgan?", ['Fernan Magellan', 'Vasko da Gama', 'Kolumb', 'Jeyms Kuk'], "1519–1522-yillar."),
  Q('modernWorld', 3, "Sanoat to'ntarishi birinchi bo'lib qaysi mamlakatda boshlangan?", ['Angliya', 'Fransiya', 'Germaniya', 'AQSh'], undefined),
  Q('modernWorld', 4, "AQSh Mustaqillik deklaratsiyasi qaysi yilda qabul qilingan?", ['1776-yil', '1789-yil', '1783-yil', '1812-yil'], undefined),
  Q('modernWorld', 5, "Buyuk Fransuz inqilobi qaysi yilda boshlangan?", ['1789-yil', '1776-yil', '1815-yil', '1848-yil'], "Bastiliyaning olinishi — 14-iyul."),
  Q('modernWorld', 6, "Birinchi jahon urushi qaysi yillarda bo'lgan?", ['1914–1918-yillar', '1939–1945-yillar', '1904–1905-yillar', '1918–1922-yillar'], undefined),
  Q('modernWorld', 7, "Ikkinchi jahon urushi qaysi sanada boshlangan?", ['1939-yil 1-sentabr', '1941-yil 22-iyun', '1938-yil 12-mart', '1914-yil 28-iyul'], undefined),
  Q('modernWorld', 8, "Birlashgan Millatlar Tashkiloti qaysi yilda tuzilgan?", ['1945-yil', '1919-yil', '1949-yil', '1955-yil'], undefined),
  Q('modernWorld', 9, "Berlin devori qaysi yilda qulagan?", ['1989-yil', '1991-yil', '1961-yil', '1990-yil'], undefined),
  Q('modernWorld', 10, "SSSR qaysi yilda tarqalib ketgan?", ['1991-yil', '1989-yil', '1993-yil', '1985-yil'], undefined),
]

/** Fisher–Yates, nusxa qaytaradi. */
export function shuffle<T>(a: readonly T[]): T[] {
  const r = [...a]
  for (let i = r.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1))
    ;[r[i], r[j]] = [r[j], r[i]]
  }
  return r
}
