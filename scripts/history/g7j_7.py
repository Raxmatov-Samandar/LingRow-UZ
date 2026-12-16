"""7-sinf «Jahon tarixi» (2022) — 14, 15, 16-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan."""
from helpers import mcq, tf, topic

CHAPTER = "II bob. V–XIII asrlarda Osiyo va Amerika"

TEXT = {
    14: [
        "## Choson mamlakati",
        "Ilk koreys davlati Choson (\"Tonggi tarovat\") deb atalgan. Rivoyatga ko'ra, samoviy hukmdorning o'g'li Xvanun odamlarga dehqonchilik, tibbiyot, duradgorlik, to'quvchilik va baliqchilikni o'rgatgan. Insonga aylanishni istagan yo'lbars va ayiqqa u yuz kun faqat ermon o'ti va sarimsoq yeb yashashni buyurgan; shartni bajargan ayiq qizga aylanib, Xvanunga turmushga chiqqan va ularning o'g'li Tangun Pxenyanda Choson davlatiga asos solgan. Koreyslar Tangun davrini xalqning tashkil topgan davri deb hisoblaydi. Miloddan avvalgi I asrda Choson o'zaro nizolar va xitoyliklar bilan urushlar tufayli parchalanib ketdi.",
        "## Uch qirollik davri",
        "Shundan keyin yarimorolda Koguryo, Pekche va Silla qirolliklari paydo bo'ldi; \"Uch qirollik davri\" qariyb yetti asr davom etgan. Aholi erkinlar va urushda asir olingan qullarga bo'lingan, qullarning sochi kalta qilib olingan. Shimoli-g'arbdagi Koguryoga Jumong (Tonmyon) asos solgan, uning poytaxti V asrda Pxenyanga ko'chirilgan. Koguryo qo'shini jangovarligi bilan mashhur bo'lib, IV asr boshida xitoyliklarni o'z hududidan butunlay haydab chiqardi. Koguryoda zodagonlar kuchli, qirollar esa zaif bo'lgan: hokimiyat besh-oltita nufuzli oilaning qo'lida edi. Qirollik Xitoyning Xan, Suy va Tan sulolalari bilan tinimsiz kurashgan, ammo 668-yilda Tan sulolasi uni bosib oldi.",
        "Janubdagi Pekche III–IV asrlarda vujudga kelib, IV asrda markazlashgan davlatga aylandi. Pekche orqali Koreyaga xitoy iyerogliflari va buddaviylik kirib kelgan, ilk budda tasvirlari Yaponiyaga ham shu qirollik orqali yetgan. Pekchelik tabib, hunarmand va olimlar Yaponiya madaniyatiga katta ta'sir ko'rsatgan, olim Van In hatto yapon taxt vorisiga ustozlik qilgan.",
        "## Silla va Koryo",
        "Janubi-sharqdagi Silla dastlab uch qirollikning eng zaifi edi, ammo 668-yilda Xitoyning Tan sulolasi bilan ittifoq tuzib, yarimorolni o'z hokimiyati ostida birlashtirdi; shunga qaramay Koreya Xitoyga boj to'lab turgan. Urushlar tugashi ishlab chiqarishni rivojlantirdi va VIII asr o'rtasida Sillaning \"oltin davri\" boshlandi. Keyin lashkarboshi Van Gon Koryo qirolligiga asos soldi; bu sulola 918–1392-yillarda hukmronlik qilgan, poytaxti Sonak (hozirgi Keson) edi. Van Gon Koguryoning yo'qotilgan yerlarini qaytarishni maqsad qilgan bo'lsa-da, bunga erisha olmadi. XIII asr boshida o'zaro kurashlardan zaiflashgan Koryoga 1231-yildan mo'g'ullar bostirib kirdi. \"Koreya\" nomi ham Koryo so'zidan kelib chiqqan.",
    ],
    15: [
        "## Geografik joylashuv",
        "Yaponiya Xitoy va Koreyadan sharqda, minglab orollarda joylashgan, ulardan to'rttasi yirik. Orollarning ko'p qismi tog'li bo'lgani uchun ekin yerlari kam edi. Orolda joylashgani mamlakatni Sharqning boshqa davlatlarini vayron qilgan ko'chmanchilar bosqinidan himoya qilgan, dengiz esa oziq bergan. Ammo sunami, zilzila va vulqonlar sohildagi shahar va qishloqlarni ko'p marta vayron qilgan; yaponlar shu sababli mehnatsevarlik va intizomni o'zlarida tarbiyalagan. Go'zal tabiat yaponlarda nafosatni his qilishni rivojlantirgan: she'riyat, tasviriy san'at, gullardan guldasta yasash — ikebana va bog' yaratish san'ati yuksalgan. Eng mashhur pavilionlardan biri tomi yupqa oltin bilan qoplangan \"Oltin pavilion\" bo'lib, bog'bonlarning ko'pi buddaviy rohiblar edi.",
        "## Xitoy ta'siri va mamlakat nomi",
        "Yaponlarning ajdodlari orollarga qit'adan ko'chib kelib, Xokkaydodagi aynlar kabi mahalliy qabilalarni siqib chiqargan. Ular Xitoydan choy, sholi, tibbiyot, harbiy ish va iyerogliflarni o'zlashtirgan; Xitoydan kelgan buddaviylik mahalliy dinlar bilan aralashib ketgan. VII asrdan mamlakat Nippon (\"kunchiqar mamlakat\") deb atala boshladi; bu iyerogliflar Xitoy janubida \"ya pon\" deb o'qilgani uchun Yevropa tillaridagi \"Yaponiya\" nomi kelib chiqqan.",
        "## Imperator va syogunlar",
        "IV asrda Yaponiyada qabilalar ittifoqi shakllandi. Rivoyatga ko'ra, uning yo'lboshchilari quyosh ilohidan tarqalgan urug' bo'lib, ular imperator (mikado) unvonini olgan. Imperator iloh deb hisoblangan, lekin real hokimiyatga ega bo'lmagan: uning nomidan eng nufuzli knyazlar boshqargan, XII asrdan bunday oliy harbiy hukmdorlar syogun unvonini olgan; birinchi syogun Minamoto-no Yoritomo edi. Zodagonlar juda kuchli bo'lgani uchun mamlakatda vaqti-vaqti bilan Yevropadagi kabi siyosiy tarqoqlik hukm surgan.",
        "## Samuraylar",
        "Knyazlar xizmatidagi jangchilar — samuraylar vaqt o'tib yopiq toifaga aylandi. Avval ular xizmati uchun yer olgan, keyin xo'jayin uyida uning ta'minotida yashagan. Harbiy ish ular uchun merosiy kasb bo'lgan. Samuraylar hayoti busido deb atalgan yozilmagan qoidalarga — burchga sadoqat, jasurlik va vafodorlikka asoslangan; ular burchni hayotdan yuqori qo'ygan. XIII asr oxirida mo'g'ullar Xitoy floti yordamida Yaponiyani bosib olishga urindi: birinchi gal dengiz to'foni xalaqit berdi, ikkinchisida samuraylarning qat'iy qarshiligi rejani barbod qildi.",
    ],
    16: [
        "## Amerikaning ilk aholisi",
        "Olimlarning fikricha, Amerikaga ilk odamlar Shimoliy Osiyodan hozirgi Bering bo'g'ozi orqali buyuk muzlik davrida, taxminan 40 ming yil avval o'ta boshlagan. Yevropaliklar kelgunga qadar bu yerda ko'plab qabila va elatlar shakllangan, ularning aksariyati ovchilik va baliqchilik bilan yashagan, urug'chilik jamoasida qolgan. Markaziy va Janubiy Amerikaning tog'li hududlarida esa dehqonchilik rivojlangan: kechua, mayya, astek, olmek, toltek qabilalari o'rmonni tosh bolta bilan kesib, kulini o'g'it qilgan. Ular yevropaliklarga noma'lum makkajo'xori, kartoshka, kungaboqar, pomidor, kakao va tamaki yetishtirgan. Ot, sigir, qo'y va echki bo'lmagan — ularni keyin yevropaliklar olib kelgan; shimolda it, janubda lama boqilgan, kurka va o'rdak saqlangan. Temir, omoch, g'ildirak va o'qotar qurollar ma'lum bo'lmagan. Faqat dehqonchilik qilgan mayyalar, asteklar va kechualar davlat tuzgan.",
        "## Mayyalar",
        "Mayyalar Yukatan yarimorolida (hozirgi Meksika) yashagan va milodiy I ming yillikda shahar-davlatlar tuzgan; har birini merosiy hokimiyatli \"buyuk kishi\" boshqargan. Ular iyeroglif yozuvini yaratgan, kohinlar dehqonchilik ishlari muddatini belgilagan. Mayyalar eng aniq taqvimlardan birini tuzgan va \"nol\" belgisini hindlardan avval qo'llagan. Chichen-Itsadagi rasadxonada kohinlar Quyosh va Oy tutilishini oldindan aytib bera olgan. Baland poydevorlarga zinapoyali ehromlar, saroy va ibodatxonalar qurilgan, ko'chalar toshdan yotqizilgan.",
        "## Asteklar",
        "Shimoldan kelgan asteklar XII asrda katta ko'l orolida Tenochtitlan shahriga asos soldi. Yer kam bo'lgani uchun ular ko'l tubidan loy va o'simlik ko'tarib, sollar ustida \"suzuvchi dalalar\" yaratgan va ulardan yiliga bir necha marta hosil olgan. Asosiy ekin makkajo'xori edi. Jamoa boshliqlari saylangan, oliy hukmdor — tlatoani ham lashkarboshi, ham bosh kohin bo'lgan. Kulolchilik, to'qimachilik, mis va oltindan zargarlik, qush patidan kashta tikish rivojlangan, ammo bolta va pichoqlar toshdan yasalgan. Asteklar mayyalar ixtirosi asosida quyosh taqvimi tuzgan, piktografik (rasmli) yozuv ishlatgan, ko'p xudoga sig'ingan. Tenochtitlanda zodagon va oddiy xalq bolalari uchun alohida maktablar bo'lgan, har yili shoirlar musobaqasi o'tkazilgan.",
        "## Inklar",
        "Kechua tilida so'zlashgan inklar XII–XIII asrlarda And tog'larida Kusko shahriga asos solib, Tinch okeanigacha bo'lgan ulkan hududni egalladi. Davlatni \"Quyosh o'g'li\" hisoblangan Oliy Inka boshqargan. \"Ink\" so'zi keyinchalik hukmron toifa nomiga aylangan, boshqa aholi esa jamoa bo'lib, ular uchun ishlagan. Hosil uchga bo'lingan: kohinlarga, Oliy Inkaga va jamoaga; davlat omborlaridagi zaxira qo'shin va amaldorlarga hamda ofat yillarida aholiga berilgan. Tog' yonbag'irlarida tosh devorli zinapoyasimon dalalar barpo etilib, kartoshka va makkajo'xori ekilgan. Lama va alpaka yuk tashishda ham ishlatilgan. Kuskoni viloyatlar bilan bog'lovchi minglab kilometr tosh yo'llar va yuguruvchi choparlar pochtasi bo'lgan. Yozuv bo'lmagani uchun \"tugunli xat\" — kipu ishlatilgan. Inklar 12 oylik aniq taqvim tuzgan, tabiblari bosh suyagida jarrohlik qila olgan. Machu-Pikchu inklarning mashhur tog' shahri hisoblanadi.",
    ],
}

TOPICS = [
    topic(14, "Koreya o'rta asrlarda", TEXT[14], [
        tf("Rivoyatga ko'ra, Choson davlatiga Tangun asos solgan.", "T", "Koreyslar Tangun davrini xalq shakllangan davr deb hisoblaydi."),
        tf("Uch qirollik davrining eng kuchlisi dastlab Silla bo'lgan.", "F", "Silla dastlab eng zaif qirollik bo'lgan."),
        tf("Koreyaga iyerogliflar va buddaviylik Pekche orqali kirib kelgan.", "T", "Pekche hukmdorlari orqali."),
        tf("Koryo qirolligi Yaponiyani bosib olgan.", "N", "Matnda bunday ma'lumot yo'q."),
        mcq("Yarimorolni 668-yilda qaysi qirollik birlashtirdi?", ["Silla", "Koguryo", "Pekche", "Koryo"], "Silla Tan sulolasi bilan ittifoqda."),
        mcq("Koryo qirolligiga kim asos solgan?", ["Van Gon", "Jumong", "Tangun", "Van In"], "Lashkarboshi Van Gon."),
        mcq("Koryo sulolasi qaysi yillarda hukmronlik qilgan?", ["918–1392", "668–918", "1231–1392", "313–668"], "918–1392-yillarda."),
        mcq("Koguryoni 668-yilda kim bosib oldi?", ["Xitoyning Tan sulolasi", "Mo'g'ullar", "Yaponlar", "Pekche"], "Tan sulolasi."),
    ], terms=[
        ("Choson", "ilk koreys davlati, \"Tonggi tarovat\""),
        ("Uch qirollik davri", "Koguryo, Pekche va Silla hukmronlik qilgan davr"),
    ], dates=[
        ("668-yil", "Koguryo quladi, Silla yarimorolni birlashtirdi"),
        ("918–1392-yillar", "Koryo sulolasi"),
        ("1231-yil", "mo'g'ullar Koryoga bostirib kirdi"),
    ], people=[
        ("Tangun", "rivoyatdagi Choson asoschisi"),
        ("Jumong (Tonmyon)", "Koguryo asoschisi"),
        ("Van In", "yapon shahzodasiga ustozlik qilgan pekchelik olim"),
        ("Van Gon", "Koryo qirolligi asoschisi"),
    ]),

    topic(15, "O'rta asrlarda kunchiqar mamlakat – Yaponiya", TEXT[15], [
        tf("Yaponiyaning orollarda joylashuvi uni ko'chmanchilar bosqinidan himoya qilgan.", "T", "Bu tabiiy himoya vositasi bo'lgan."),
        tf("Yapon imperatorlari mamlakatni o'zlari bevosita boshqargan.", "F", "Real hokimiyat nufuzli knyazlar, XII asrdan syogunlar qo'lida bo'lgan."),
        tf("Samuraylar hayoti busido qoidalariga asoslangan.", "T", "Sadoqat, jasorat va vafodorlik."),
        tf("Yaponlar porox va kompasni kashf qilgan.", "N", "Matnda bunday gap yo'q; bular Xitoy kashfiyotlari."),
        mcq("\"Nippon\" so'zi nimani anglatadi?", ["Kunchiqar mamlakat", "Tonggi tarovat", "Osmonosti", "Oltin orol"], "\"Kunchiqar mamlakat\"."),
        mcq("XII asrdan Yaponiyadagi oliy harbiy hukmdorlar qanday unvonga ega bo'lgan?", ["Syogun", "Mikado", "Vasilevs", "Roja"], "Syogun."),
        mcq("Xokkaydo orolida yashagan mahalliy qabila qaysi?", ["Aynlar", "Asteklar", "Kechualar", "Pikt"], "Aynlar."),
        mcq("Mo'g'ullarning Yaponiyani bosib olishiga birinchi gal nima xalaqit berdi?", ["Dengiz to'foni", "Zilzila", "Samuraylar qo'zg'oloni", "Xitoy floti"], "Birinchi gal to'fon, ikkinchisida samuraylar qarshiligi."),
    ], terms=[
        ("Mikado", "Yaponiya imperatori"),
        ("Syogun", "imperator nomidan boshqargan oliy harbiy hukmdor"),
        ("Samuray", "yapon jangchi toifasi vakili"),
        ("Busido", "samuraylarning yozilmagan sharaf qoidalari"),
        ("Ikebana", "gullardan guldasta yasash san'ati"),
    ], dates=[
        ("IV asr", "qabilalar ittifoqi shakllandi"),
        ("VII asr", "mamlakat Nippon deb atala boshladi"),
        ("XII asr", "syogunlar hokimiyati"),
        ("XIII asr oxiri", "mo'g'ullar bosqini qaytarildi"),
    ], people=[
        ("Minamoto-no Yoritomo", "birinchi syogun"),
    ]),

    topic(16, "Amerika o'rta asrlarda", TEXT[16], [
        tf("Amerikaga ilk odamlar Bering bo'g'ozi orqali o'tgan deb hisoblanadi.", "T", "Taxminan 40 ming yil avval."),
        tf("Amerika hindulari temir va g'ildirakni bilgan.", "F", "Temir, omoch, g'ildirak va o'qotar qurollarni bilmagan."),
        tf("Mayyalar \"nol\" belgisini hindlardan avval qo'llagan.", "T", "Shunday."),
        tf("Asteklar Kusko shahrini qurgan.", "F", "Kuskoni inklar, Tenochtitlanni asteklar qurgan."),
        mcq("Asteklarning poytaxti qaysi?", ["Tenochtitlan", "Kusko", "Chichen-Itsa", "Machu-Pikchu"], "XII asrda ko'l orolida qurilgan."),
        mcq("Inklarning \"tugunli xati\" qanday atalgan?", ["Kipu", "Busido", "Patta", "Tlatoani"], "Kipu."),
        mcq("Quyidagi hayvonlardan qaysi biri Amerikada yevropaliklar kelgunga qadar bo'lgan?", ["Lama", "Ot", "Sigir", "Qo'y"], "Lama; ot, sigir va qo'yni yevropaliklar olib kelgan."),
        mcq("Asteklarda oliy hukmdor va bosh kohin qanday atalgan?", ["Tlatoani", "Oliy Inka", "Mikado", "Syogun"], "Tlatoani."),
    ], terms=[
        ("Suzuvchi dalalar", "asteklarning sol ustidagi ekinzorlari"),
        ("Tlatoani", "asteklarda oliy hukmdor va bosh kohin"),
        ("Oliy Inka", "inklar davlatining hukmdori, \"Quyosh o'g'li\""),
        ("Kipu", "inklarning tugunli xati"),
        ("Piktografik yozuv", "rasmli yozuv"),
    ], dates=[
        ("~40 ming yil avval", "odamlar Amerikaga o'ta boshlagan"),
        ("I ming yillik", "mayyalarda shahar-davlatlar"),
        ("XII asr", "Tenochtitlanga asos solindi"),
        ("XII–XIII asrlar", "inklar Kuskoga asos soldi"),
    ]),
]
