"""8-sinf «Jahon tarixi» (2024) — 22–25-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Sorbonna alohida "eng katta universitet" emas, Parij universitetining ilohiyot kolleji (1257) edi.
- Gutenberg bosma dastgohi 1440-yillar o'rtasida yaratilgan; "42 qatorli Injil" taxminan 1455-yil.
- Gotika minoralarining "150 m gacha" balandligi va Shartr soborining "Parijda" ekani noto'g'ri — tushirildi/tuzatildi.
- Marog'a maktabi Ptolemey modelini tanqid qilib, yangi geometrik modellar yaratgan; "Yerning aylanishini isbotlagan"
  emas. Ularning modellari keyinchalik Kopernik ishlarida uchraydi.
- Ulug'bek ilmiy maktabi XIV emas, XV asrda; Mansa Muso XIII emas, XIV asrda hukm surgan.
- Mazachchoning "Statir mo'jizasi" ko'pincha "Soliq tangasi" deb ham ataladi. Jenne madrasasidagi "bezgak va ko'z jarrohligi"
  haqidagi da'volar umumiy ("tibbiyot ham o'qitilgan") qilib berildi. Musiqa bo'limidagi kam ma'lum nomlar tushirildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "III bob. XIII–XV asrlarda jahon xalqlarining ijtimoiy-iqtisodiy va madaniy hayoti"

TEXT = {
    22: [
        "## Cherkov va dunyo haqidagi tasavvur",
        "O'rta asrlarda ta'lim va fan cherkov ta'sirida edi. Ilmiy tafakkur Injil va cherkov otalarining qarashlariga tayangan, eng muhim fan ilohiyot (teologiya) hisoblangan. Cherkov ta'limotiga ko'ra olamning markazida Yer turgan, ko'pchilik Yerni okean bilan o'ralgan tekis doira deb tasavvur qilgan. XIII asrdan tajribaga asoslangan bilim kuchaya boshladi. Venetsiyalik Marko Polo 1271–1295-yillarda Yaqin Sharq, Eron va O'rta Osiyo orqali Xitoyga borib, Xubilay xizmatida bo'lgani va Osiyo bo'ylab sayohatlarini kitobida hikoya qildi. U yevropaliklarga qog'oz pul va yoqilg'i sifatida ko'mir haqida birinchilardan bo'lib xabar berdi, kitobi Osiyoga qiziqishni oshirdi.",
        "## Maktab va universitetlar",
        "Maktablarda diniy ta'lim bilan birga \"Yetti erkin san'at\" o'qitilgan: birinchi bosqich — trivium (grammatika, ritorika, dialektika), ikkinchisi — kvadrivium (arifmetika, geometriya, astronomiya, musiqa). Bu fanlar ham cherkovga xizmat qilgan: masalan, astronomiya diniy bayramlar sanasini hisoblash uchun kerak edi. Iqtisodiyot va davlat boshqaruvi o'sgani sari yirik cherkov maktablari universitetlarga aylandi: Bolonya, Parij, Oksford, Kembrij. Universitet o'zini o'zi boshqargan, o'qituvchilar fakultetlarga birlashgan, dekan va rektor saylangan. Odatda san'at, huquq, tibbiyot va ilohiyot fakultetlari bo'lgan; tibbiyot va huquq 5–6, ilohiyot kamida 8 yil o'qitilgan. Darslar lotin tilida ma'ruza va bahs shaklida o'tgan, qimmat kitoblar ijaraga olinib ko'chirilgan. XV asrga kelib Yevropada 80 ga yaqin universitet bor edi: Bolonya huquq, Salerno va Monpelye tibbiyot, Parij ilohiyot bilan mashhur bo'lgan.",
        "## Fan va adabiyot",
        "XIII asrda Foma Akvinskiy Arastu falsafasini xristian ta'limoti bilan birlashtirdi. Alkimyogarlar oddiy metallni oltinga aylantiradigan moddani izlab, ko'p tajribalar o'tkazdi va bu bilan kimyoga asos qo'ydi. Rojer Bekon va Buyuk Albert tajribaga e'tibor qaratdi; Bekon yorug'lik va rangni o'rganib, linzalar ustida ishladi. XV asr oxirida matematik Luka Pacholi algebra va geometriyani rivojlantirdi. Lotin bilan bir qatorda xalq tillarida adabiyot yaratildi: \"Sid haqida qo'shiq\", \"Nibelunglar qo'shig'i\", Robin Gud haqidagi balladalar. Shaharlarda zodagon va ruhoniylarni masxara qiluvchi hajviy janrlar — Fransiyada fablio, Germaniyada shvank paydo bo'ldi; \"Tulki haqida roman\"da ayyor tulki Renar bo'ri, ayiq va hatto sher-qirol ustidan g'alaba qiladi.",
        "## Kitob bosish",
        "Maorif yoyilgani sari kitobga talab oshdi. 1440-yillarda Maynslik Iogann Gutenberg alohida quyilgan metall harflardan sahifa terib, siyoh surtib bosadigan dastgoh yaratdi. Harflarni qayta terib, istalgan sahifani tez chop etish mumkin bo'ldi, kitob arzonlashdi. Taxminan 1455-yilda uning bosmaxonasida mashhur Injil chop etildi. Bu ixtiro ilm va yangi g'oyalarning Yevropa bo'ylab tez tarqalishiga yo'l ochdi.",
    ],
    23: [
        "## Roman uslubi",
        "O'rta asrlar Yevropasida me'morchilik, ayniqsa cherkov qurilishi yuksaldi. X–XII asrlardagi roman uslubida og'ir tosh tom va gumbazni ushlab turish uchun qalin devor va yo'g'on ustunlar kerak bo'lgan, derazalar kichik bo'lgani uchun ichi qorong'i, tashqi ko'rinishi qal'aga o'xshash edi. Puatye, Tuluza, Vorms, Mayns soborlari shu uslubning mashhur namunalari.",
        "## Gotika",
        "XII asrda Fransiyada paydo bo'lib, XIII asrda yuksalgan gotika uslubida uchli ravoqlar, qovurg'ali gumbazlar va binoning tashqarisidagi ravoqsimon tayanchlar (kontrforslar) tom og'irligini taqsimlagan. Shuning uchun devorlar yupqalashib, ulkan rangli oynali derazalar — vitrajlar bilan to'ldirildi, bino yengil va ko'kka intilgandek bo'ldi. Ichkariga tushadigan rangli yorug'lik ilohiy nur timsoli sanalgan. Shaharlar eng baland sobor qurishda bellashgan, qurilish ba'zan bir asrga cho'zilgan. Tosh kam joylarda, masalan, Lyubekda g'ishtdan gotika ibodatxonalari qurildi. Mashhur yodgorliklar: Parijdagi Notr-Dam, Reyms va Shartr soborlari, Vestminster abbatligi, Milan sobori, Bryussel shahar ratushasi.",
        "## Qal'alar",
        "Feodal qal'alari avval yog'ochdan, keyin toshdan qurildi. Ular baland qalin devor, suvli xandaq bilan o'ralgan; darvozani oldinga chiqib turgan istehkom — barbakan himoya qilgan, devor tepasidagi mashikuli tirqishlaridan dushmanga tosh, o'q va qaynoq suyuqlik tashlangan. XIII asr boshida qurilgan Kusi qal'asining (Fransiya) markaziy minorasi 60 metrdan baland, devorlari 7 metrgacha qalin edi.",
        "## Tasviriy san'at va teatr",
        "Aholining ko'pchiligi savodsiz bo'lgani uchun cherkov dinni haykal, rasm, freska, vitraj va ikonalar orqali tushuntirgan — \"tasvir savodsizlar uchun kitob\" deyilgan. Gotika haykallari qahramonlarning azob yoki quvonchini ifodalay boshladi, Shartr soborida minglab haykal bor. Cherkov dastlab teatrni yoqtirmasa ham, keyin Injil voqealarini ibodatxona ayvonida sahnalashtirdi; tomoshalar asta-sekin bozor maydoniga ko'chib, ularni shaharliklar o'ynay boshladi. Sayyor artistlar — Fransiyada jonglyorlar, Germaniyada shpilmanlar, Angliyada menestrellar — XIII–XV asrlarda yarmarka va bayramlarda qo'shiq, raqs, ko'zbo'yamachilik va hayvonlar bilan tomosha ko'rsatgan, keyin qo'g'irchoq teatri paydo bo'ldi.",
    ],
    24: [
        "## Uyg'onish nima va qayerda boshlandi",
        "Renessans — \"qayta tug'ilish\", qadimgi yunon va rim madaniyatiga qiziqishning tiklanishi bilan boshlangan madaniy harakat. XIV asrda Florensiya, Venetsiya, Genuya, Milan Osiyo bilan savdo orqali boyidi; boy savdogarlar va bankirlar san'at homiylariga aylandi. Italiya qadimgi Rim merosiga — Panteon, Kolizey xarobalari, haykallarga eng yaqin joy edi. Cherkovning hamma sohani nazorat qilishiga qarshi kayfiyat ham yangi dunyoqarashga turtki berdi. Odatda Uyg'onish uch bosqichga bo'linadi: Ilk Uyg'onish (XV asr), Yuksak Uyg'onish (XVI asr boshi) va So'nggi Uyg'onish (XVI asr).",
        "## Gumanizm",
        "XIV asr oxiridan grammatika, notiqlik, she'riyat, tarix, yunon va lotin tillari kabi gumanitar fanlar qadrlandi va insonparvarlik — gumanizm dunyoqarashi shakllandi: diqqat markazida xudo emas, inson va uning qadr-qimmati turdi. Olimlar unutilgan qadimiy qo'lyozmalarni topib o'rgandi. Dante Aligyeri asarlarini lotincha emas, italyan tilida yozdi; Franchesko Petrarka va Jovanni Bokkachcho ham xalq tilida yozib, yangi adabiyotga yo'l ochdi.",
        "## Ilk Uyg'onish san'ati",
        "Florensiyalik Filippo Brunelleski (1377–1446) Uyg'onish me'morchiligining asoschisi bo'ldi: u Santa-Mariya-del-Fyore soborining ulkan gumbazini va Yetimlar uyi galereyasini qurdi. Tommazo Mazachcho (1401–1428) Ilk Uyg'onishning birinchi buyuk rassomi hisoblanadi, uning \"Statir mo'jizasi\" (\"Soliq tangasi\") freskasi hajm va makonni jonli ko'rsatadi. Andrea Mantenya, Jovanni Bellini, Pyetro Perujino turli shaharlarda ijod qildi. Haykaltarosh va rassom Andrea del Verrokkio ustaxonasida Bottichelli, Perujino va Leonardo da Vinchi tahsil oldi; uning Venetsiyadagi sarkarda Kolleoni otliq haykali namunaga aylandi.",
        "## Shimoliy Yevropa va musiqa",
        "Italiyada o'qigan talabalar, sayohatchilar va kitob bosish yangi g'oyalarni Fransiya, Germaniya va Niderlandiyaga olib bordi. Shimollik rassomlar oddiy odamlar va kundalik hayotni juda aniq, real tasvirladi. Flamand rassomi Yan van Eyk moybo'yoq texnikasini takomillashtirib, yorug'lik va eng mayda detallarni ajoyib aniqlikda tasvirladi (\"Arnolfini portreti\"). Musiqa ham o'zgardi: odamlar faqat cherkovda emas, uyda ham musiqa tinglay boshladi, gumanistlar uni barkamol inson uchun zarur deb bildi. Bosma notalar tarqaldi, bastakorlar diniy va dunyoviy asarlar yozdi.",
    ],
    25: [
        "## Osiyoda ilm-fan",
        "XIII–XV asrlarda Osiyoda astronomiya, geografiya, matematika va falsafa rivojlandi; islom olamida umumiy ilm tili — arab tili olimlarning hamkorligini osonlashtirdi. Marog'a, Samarqand va Istanbulda rasadxonalar ishladi. XIII asrda Nosiriddin at-Tusiy boshchiligidagi Marog'a maktabi (Qutbiddin Sheroziy, Muayyaddin al-Urdiy, keyinroq Ibn ash-Shotir) Ptolemey tizimining kamchiliklarini ko'rsatib, yangi geometrik modellar yaratdi; ularning bir qismi keyinchalik Kopernik asarlarida uchraydi. Ibn Battuta XIV asrda Afrika, O'rta Osiyo, Hindiston va Xitoygacha sayohat qildi. XV asrda Mirzo Ulug'bek Samarqandda rasadxona, madrasa va kutubxonadan iborat ilmiy markaz tuzdi. Koreyada Sejon davrida olimlar akademiyasi ishlab, 28 harfli koreys alifbosi yaratildi.",
        "## Osiyo me'morchiligi",
        "Osiyo me'morlari matematik hisob asosida loy, tosh, g'isht va gipsdan murakkab geometrik naqshlarga boy binolar qurdi. Mashhur yodgorliklar: Dehlidagi Qutb minor, Ko'nyo yaqinidagi Sulton Xon karvonsaroyi, Pekindagi Oq pagoda, Kiotodagi Oltin pavilyon (1397, syogun Asikaga Yoshimitsu) va Kumush pavilyon, Samarqanddagi Go'ri Amir, Turkistondagi Xo'ja Ahmad Yassaviy maqbarasi, Istanbuldagi To'pqopi saroyi. Buyuk Xitoy devorining bugun saqlangan qismlari asosan Min davrida g'isht va toshdan qurilgan.",
        "## Afrika madaniyati",
        "Mali va Songayda islom madaniyat rivojiga katta ta'sir qildi. Mansa Muso (XIV asr) masjid va madrasalar qurdirib, ta'limni qo'llab-quvvatladi. Timbuktu, Jenne va Gao ilm markazlariga aylandi: madrasalarda diniy fanlar bilan birga grammatika, matematika, astronomiya, tibbiyot va huquq o'qitilgan, bitiruvchilar qozi va mudarris bo'lgan. Songay hukmdori Askiya Muhammad davrida Timbuktudagi Sankore madrasasiga butun G'arbiy Afrikadan talabalar kelgan, u yerda ko'plab qo'lyozmalar to'plangan. G'arbiy Afrikada yog'och, bronza, loy va fil suyagidan ajdodlar va xudolarni tasvirlovchi haykallar yasalgan, marosim raqslarida hayvon qiyofasidagi bo'yalgan yog'och niqoblar taqilgan.",
        "## Amerika madaniyati",
        "Atsteklar quyosh, yomg'ir va urush xudolariga sig'inib, Tenochtitlan markazida ulkan zinapoyali ibodatxona qurgan va qurbonliklar keltirgan. Ular mayyalarnikiga o'xshash kalendar tuzib, ekish va marosim vaqtini belgilagan, 100 dan ortiq dorivor o'simlikni bilgan, zodagon bolalari amaldor, harbiy va ruhoniy tayyorlaydigan maktablarda o'qigan. Inklar Quyosh xudosiga sig'ingan, ammo bo'ysundirilgan xalqlarning mahalliy xudolarini taqiqlamagan. Ularda yozuv bo'lmay, ma'lumot kipu — tugunli iplar yordamida saqlangan, tarix esa qo'shiq va dostonlar orqali yod olingan. Inka me'morlari toshlarni shunchalik aniq yo'nganki, devorlar qorishmasiz terilib, orasiga pichoq tig'i ham sig'magan.",
    ],
}

TOPICS = [
    topic(22, "Yevropada ilm-fan", TEXT[22], [
        tf("O'rta asrlarda eng muhim fan ilohiyot hisoblangan.", "T", "Boshqa fanlar unga xizmat qilgan."),
        tf("Kvadriviumga arifmetika, geometriya, astronomiya va musiqa kirgan.", "T", "Bu ikkinchi bosqich edi."),
        tf("O'rta asr universitetlarida darslar asosan xalq tillarida o'tgan.", "F", "Lotin tilida o'tgan."),
        tf("Gutenberg bosma dastgohni XIII asrda ixtiro qilgan.", "F", "XV asrning 40-yillarida."),
        mcq("Kitob bosishni Yevropada kim joriy qilgan?", ["Iogann Gutenberg", "Rojer Bekon", "Luka Pacholi", "Foma Akvinskiy"], "Alohida metall harflar bilan."),
        mcq("Arastu falsafasini xristian ta'limoti bilan birlashtirgan olim kim?", ["Foma Akvinskiy", "Marko Polo", "Buyuk Albert", "Gutenberg"], "XIII asrda."),
        mcq("Triviumga qaysi fan kirmagan?", ["Geometriya", "Grammatika", "Ritorika", "Dialektika"], "Geometriya kvadriviumda."),
        mcq("Qaysi universitet huquq bilan mashhur bo'lgan?", ["Bolonya", "Salerno", "Monpelye", "Kembrij"], "Italiyada."),
    ], terms=[
        ("Ilohiyot (teologiya)", "din haqidagi ta'limot"),
        ("Trivium", "grammatika, ritorika, dialektika"),
        ("Kvadrivium", "arifmetika, geometriya, astronomiya, musiqa"),
        ("Fablio", "hajviy qisqa hikoya"),
    ], dates=[
        ("1271–1295-yillar", "Marko Polo sayohati"),
        ("1440-yillar", "Gutenberg bosma dastgohi"),
        ("XV asr", "Yevropada 80 ga yaqin universitet"),
    ], people=[
        ("Marko Polo", "venetsiyalik sayyoh"),
        ("Foma Akvinskiy", "ilohiyotchi"),
        ("Rojer Bekon", "olim"),
        ("Iogann Gutenberg", "kitob bosish ixtirochisi"),
    ]),

    topic(23, "Yevropada me'morchilik va san'at", TEXT[23], [
        tf("Gotika uslubi XII asrda Fransiyada paydo bo'lgan.", "T", "XIII asrda yuksalgan."),
        tf("Vitraj — rangli oynali deraza.", "T", "Gotika soborlarining bezagi."),
        tf("Roman uslubidagi cherkovlar katta derazali va yorug' bo'lgan.", "F", "Ular qalin devorli va qorong'i edi."),
        tf("Cherkov hech qachon teatrdan foydalanmagan.", "F", "Injil voqealarini sahnalashtirgan."),
        mcq("Qal'a darvozasini himoyalovchi istehkom qanday atalgan?", ["Barbakan", "Mashikuli", "Vitraj", "Sobor"], "Oldinga chiqib turgan minora."),
        mcq("Qaysi yodgorlik gotika uslubida?", ["Notr-Dam sobori", "Panteon", "Kolizey", "Go'ri Amir"], "Parijda."),
        mcq("Angliyadagi sayyor artistlar qanday atalgan?", ["Menestrellar", "Jonglyorlar", "Shpilmanlar", "Gildiyalar"], "Fransiyada jonglyorlar."),
        mcq("Tom og'irligini tashqariga taqsimlagan gotika tayanchi qanday?", ["Ravoqsimon tayanch (kontrfors)", "Mashikuli", "Barbakan", "Xandaq"], "Devorlarni yupqa qilishga imkon bergan."),
    ], terms=[
        ("Sobor", "yirik bosh ibodatxona"),
        ("Barbakan", "darvoza oldidagi istehkom"),
        ("Mashikuli", "devor tepasidagi otish tirqishi"),
        ("Vitraj", "rangli oynali deraza"),
    ], dates=[
        ("X–XII asrlar", "roman uslubi"),
        ("XII–XV asrlar", "gotika uslubi"),
    ], people=[],
    ),

    topic(24, "Ilk Uyg'onish davri madaniyati", TEXT[24], [
        tf("Uyg'onish davri Italiyada boshlangan.", "T", "Keyin Yevropaga tarqalgan."),
        tf("Dante asarlarini italyan tilida yozgan.", "T", "Lotincha emas."),
        tf("Gumanizm markazida inson emas, faqat xudo turgan.", "F", "Markazda inson va uning qadr-qimmati turgan."),
        tf("Shimollik rassomlar faqat Injil voqealarini chizgan.", "F", "Ular kundalik hayotni ham chizgan."),
        mcq("Uyg'onish me'morchiligining asoschisi kim?", ["Filippo Brunelleski", "Mazachcho", "Van Eyk", "Verrokkio"], "Florensiya sobori gumbazi."),
        mcq("Ilk Uyg'onishning birinchi buyuk rassomi kim?", ["Tommazo Mazachcho", "Leonardo da Vinchi", "Rafael", "Bellini"], "1401–1428."),
        mcq("Moybo'yoq texnikasini takomillashtirgan flamand rassomi kim?", ["Yan van Eyk", "Bottichelli", "Perujino", "Mantenya"], "\"Arnolfini portreti\"."),
        mcq("Leonardo da Vinchi kimning ustaxonasida o'qigan?", ["Andrea del Verrokkio", "Brunelleski", "Petrarka", "Dante"], "Bottichelli ham u yerda o'qigan."),
    ], terms=[
        ("Renessans", "Uyg'onish, qayta tug'ilish"),
        ("Gumanizm", "insonparvarlik dunyoqarashi"),
        ("Statir", "antik davr tangasi"),
    ], dates=[
        ("XV asr", "Ilk Uyg'onish"),
    ], people=[
        ("Dante Aligyeri", "italyan shoiri"),
        ("Franchesko Petrarka", "gumanist shoir"),
        ("Filippo Brunelleski", "me'mor"),
        ("Yan van Eyk", "flamand rassomi"),
    ]),

    topic(25, "Osiyo, Afrika va Amerika xalqlari madaniyati", TEXT[25], [
        tf("Kiotodagi Oltin pavilyon 1397-yilda qurilgan.", "T", "Syogun Asikaga Yoshimitsu qurdirgan."),
        tf("Inklar ma'lumotni kipu — tugunli iplar bilan saqlagan.", "T", "Ularda yozuv bo'lmagan."),
        tf("Ulug'bek ilmiy markazi XIII asrda tuzilgan.", "F", "XV asrda."),
        tf("Inklar bo'ysundirilgan xalqlarga mahalliy xudolarga sig'inishni qat'iyan taqiqlagan.", "F", "Taqiqlamagan."),
        mcq("Marog'a astronomiya maktabining boshlig'i kim?", ["Nosiriddin at-Tusiy", "Ulug'bek", "Ibn Battuta", "Ibn Sino"], "XIII asrda."),
        mcq("Timbuktudagi mashhur madrasa qaysi?", ["Sankore", "Al-Azhar", "Nizomiya", "Ulug'bek"], "Askiya Muhammad davrida gullagan."),
        mcq("Turkistondagi mashhur maqbara kimga atalgan?", ["Xo'ja Ahmad Yassaviy", "Amir Temur", "Ulug'bek", "Bahouddin Naqshband"], "XIV–XV asr."),
        mcq("Butun Afrika va Osiyoni kezgan arab sayyohi kim?", ["Ibn Battuta", "Marko Polo", "Chjan Xe", "Ibn Sino"], "XIV asrda."),
    ], terms=[
        ("Rasadxona", "osmon jismlarini kuzatish joyi"),
        ("Kipu", "inklarning tugunli iplari"),
        ("Astrolyabiya", "yulduzlar holatini o'lchash asbobi"),
    ], dates=[
        ("XIII asr", "Marog'a rasadxonasi"),
        ("1397-yil", "Oltin pavilyon"),
        ("1446-yil", "koreys alifbosi e'lon qilindi"),
    ], people=[
        ("Nosiriddin at-Tusiy", "astronom"),
        ("Ibn Battuta", "sayyoh"),
        ("Mirzo Ulug'bek", "astronom hukmdor"),
        ("Askiya Muhammad", "Songay hukmdori"),
    ]),
]
