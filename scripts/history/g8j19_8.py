"""8-sinf «Jahon tarixi» (2019) — V bob, 26–29-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Xun Syutsyuan Nankin olinishidan biroz oldin vafot etgan (darslikda shahar olingach o'z joniga qasd qilgan).
- «Tevongun» — hokim emas, qirolning otasiga beriladigan unvon; Li Xa In regent bo'lgan.
- Xon Gyon Ne qo'zg'oloni 1811–1812-yillarda bo'lgan (darslikda yili yo'q, qo'shildi).
- Meydzi nomi bilan atalgan davr 1868-yildan boshlangan (darslikda 1867).
"""
from helpers import mcq, tf, topic

CHAPTER = "V bob. 1800–1870-yillarda Osiyo va Afrika mamlakatlari"

TEXT = {
    26: [
        "## Mustamlaka boshqaruvi",
        "Buyuk Britaniya Hindistonni boshqarish uchun maxsus nazorat kengashi tuzdi. Ost-Indiya kompaniyasining Kalkuttadagi gubernatori barcha ingliz yerlarining general-gubernatori bo'ldi. Arzon ingliz gazlamalari bozorni to'ldirib, minglab hind to'quvchilarini xonavayron qildi.",
        "## Sipohiylar",
        "Kompaniya hindlardan yollanma qo'shin tuzdi, askarlari sipohiy deb atalgan, zobitlari esa inglizlar bo'lgan. Mahalliy xalq urf-odatlarining mensilmasligi norozilikni kuchaytirdi. Yangi miltiq patronining yog'langan qog'ozini tish bilan yirtish kerak edi. Yog' sigir va cho'chqanikidan, degan xabar ham hindlarni, ham musulmonlarni g'azablantirdi.",
        "## 1857-yilgi qo'zg'olon",
        "1857-yilda sipohiylar qo'zg'olon ko'tarib, Dehlini egalladi. Boburiylarning so'nggi vakili Bahodirshoh II xalqni kurashga chorlovchi murojaatga imzo chekdi. Ammo qo'zg'olonchilarda yagona rahbarlik yo'q edi. Britaniya qo'shimcha qo'shin yuborib, shaharlarni qayta oldi va asirlarni shafqatsiz qatl qildi.",
        "## Natijalari",
        "1858-yilda Ost-Indiya kompaniyasi tugatildi, Hindiston bevosita Britaniya tojiga bo'ysundirildi. Hukumat yon berishga majbur bo'ldi: yer solig'ini o'zboshimchalik bilan oshirish cheklandi, mahalliy rojalarning yerga egalik huquqi tan olindi.",
        "## Ziyolilar",
        "Maktab va kollejlar ochildi, hind yoshlari Yevropa universitetlarida ham o'qiy boshladi. Shu tariqa ingliz tilini biladigan, ilg'or g'oyalardan xabardor ziyolilar qatlami paydo bo'ldi. Keyinchalik aynan ular milliy-ozodlik harakatiga boshchilik qildi. Mamlakatda sekin bo'lsa-da kapitalizm ham rivojlandi.",
    ],
    27: [
        "## Yopiq eshiklar",
        "1757-yilda Xitoy imperatori chet elliklar ko'payishidan xavfsirab, portlarni yopdi. Tashqi savdo faqat Guanchjou orqali olib borilardi. Bu siyosat mamlakatni vaqtincha himoya qilgan bo'lsa ham, uni fan va texnika yangiliklaridan uzib, qoloqlikka olib keldi.",
        "## Birinchi afyun urushi",
        "Ingliz savdogarlari Hindistondan Xitoyga yashirincha giyohvand modda — afyun olib kirardi. Xitoy hukumati uni musodara qilgach, 1840-yilda Britaniya urush boshladi. 1842-yilda yengilgan Xitoy Gonkongni berdi va beshta portini chet el savdosi uchun ochdi.",
        "## Ikkinchi afyun urushi",
        "1856–1860-yillarda Xitoyga Britaniya bilan Fransiya birgalikda hujum qildi. Ular Pekin yaqinidagi yozgi saroyni taladi va yoqib yubordi. Yangi portlar ochildi, chet elliklar Xitoy sudiga bo'ysunmaydigan bo'ldi.",
        "## Taypinlar davlati",
        "1850-yilda janubda qishloq o'qituvchisi Xun Syutsyuan boshchiligida dehqonlar qo'zg'oldi. Ular Nankinni poytaxt qilib, \"Samoviy farovonlik davlati\"ni barpo etdi. Unda yerni teng bo'lish va mahsulotni birgalikda iste'mol qilish rejalashtirildi, hayot harbiy tartibda uyushtirildi.",
        "## Mag'lubiyat",
        "Tenglik rejasi mulkdorlarni uzoqlashtirdi, rahbarlar orasida nizo chiqdi, yer ololmagan dehqonlar umidsizlikka tushdi. Britaniya, Fransiya va AQSH chin sulolasiga yordam berdi. Xun Syutsyuan 1864-yilda vafot etdi, shu yili Nankin ham olindi. Xitoy kuchli davlatlarning yarimmustamlakasiga aylandi: portlarini, bojini va savdosini asosan chet elliklar nazorat qilardi.",
    ],
    28: [
        "## Yaponiyaning ochilishi",
        "XVII asrdan buyon Yaponiya tashqi dunyo uchun yopiq edi. 1854-yilda AQSH harbiy floti kuch bilan shartnoma tuzdirdi: ikki port ochildi. 1858-yildan yana bir necha port ochilib, amerikaliklar yapon sudiga bo'ysunmaydigan bo'ldi. Keyin Yevropa davlatlari ham xuddi shunday teng bo'lmagan shartnomalar tuzdi.",
        "## Syogun hokimiyatining qulashi",
        "Chet el tovarlari mahalliy hunarmandlarni xonavayron qildi. Samuraylar va ziyolilar syogunni ag'darib, mamlakatni zamonaviylashtirishni talab qildi. 1867-yilda so'nggi tokugava syoguni hokimiyatni imperator Mutsuxitoga topshirdi. Uning boshqaruvi Meydzi — \"ma'rifatli boshqaruv\" davri deb ataladi.",
        "## Agrar va ma'muriy islohotlar",
        "Yerni sotish va sotib olishga ruxsat berildi, dehqonlar yer egasi bo'ldi. Biroq og'ir soliq tufayli ko'pchilik yerini yo'qotib, ijarachiga aylandi. Knyazlar hokimiyati tugatilib, viloyatlarga imperator tayinlagan gubernatorlar yuborildi.",
        "## Armiya va mafkura",
        "Samuraylarning alohida imtiyozlari bekor qilinib, umumiy harbiy majburiyat joriy etildi. Qo'shin Yevropa namunasida tuzildi, fransuz mutaxassislari taklif qilindi. Yoshlarga imperatorga cheksiz sodiqlik va yapon millatining ustunligi g'oyasi singdirildi; bu keyinchalik bosqinchilik urushlariga zamin bo'ldi.",
        "## Sanoat",
        "Yagona pul birligi — iyena joriy qilindi. Yirik zavodlarni davlat qurib, so'ng imtiyozli shartda xususiy firmalarga sotdi. Yaponiya Osiyoda birinchi bo'lib sanoatlashgan davlatga aylandi va mustaqilligini saqladi.",
    ],
    29: [
        "## Ichki inqiroz",
        "XIX asr boshida Koreyada li sulolasi zaiflashdi. 1811–1812-yillarda Xon Gyon Ne boshchiligida yirik qo'zg'olon bo'ldi, u bostirilib, rahbari halok bo'ldi. 1813-yilda Jejudo orolidagi dehqon va baliqchilar bosh ko'tardi. Qurg'oqchilik, ochlik va vabo ko'p odamning umriga zomin bo'ldi.",
        "## Missionerlar",
        "1831-yilda Rim papasi Koreya yepiskopligini tuzdi, fransuz ruhoniylari yashirincha kirib kela boshladi. Hukumat xristianlarni ta'qib qilib, missionerlarni qatl etdi. Bunga javoban Fransiya harbiy kemalar yubordi, lekin ikkitasi sayozlikka o'tirib qoldi va yurish natijasiz tugadi.",
        "## Chet el bosimi",
        "1832-yilda ingliz kemasi savdo aloqalari o'rnatishni so'rab rad javobini oldi. Amerikaliklar ham Koreya portlarini ochishga bir necha bor urindi, ammo qattiq qarshilikka uchradi. Xitoyning zo'rlik bilan ochilishini ko'rgan Seul hukmdorlari mamlakatni yanada mahkam yopdi.",
        "## Tevongun islohotlari",
        "1863-yilda taxtga 12 yoshli Kojon o'tirdi, uning nomidan mamlakatni otasi Li Xa In — tevongun boshqardi. U noron partiyasi zodagonlarining hukmronligini cheklab, savdogar va o'ziga to'q dehqonlarga ham davlat xizmatiga yo'l ochdi. Harbiy soliq o'rniga barcha uchun majburiy soliq joriy etildi, yaponlar yoqib yuborgan Kyonbokkun saroyi tiklandi.",
        "## Oqibat",
        "Iqtisodiy islohotlar o'tkazilmadi, yakkalanish siyosati davom etdi. Mamlakat qoloqlikda qoldi, bu keyinchalik Koreyaning Yaponiya mustamlakasiga aylanishiga olib keldi.",
    ],
}

TOPICS = [
    topic(26, "1800–1870-yillarda Hindiston", TEXT[26], [
        tf("Sipohiylar qo'zg'oloni 1857-yilda boshlandi.", "T", "Ular Dehlini egallagan."),
        tf("Sipohiylar qo'shinining zobitlari hindlar edi.", "F", "Zobitlar inglizlar edi."),
        tf("Qo'zg'olondan keyin Ost-Indiya kompaniyasi yanada kuchaydi.", "F", "U 1858-yilda tugatildi."),
        tf("Qo'zg'olonda 100 ming sipohiy qatnashgan.", "N", "Matnda ularning soni aytilmagan."),
        mcq("Qo'zg'olonga bevosita nima turtki bo'ldi?", ["yog'langan patronlar", "yangi soliq", "Dehlining yopilishi", "maktab ochilishi"], "Yog' sigir va cho'chqaniki degan xabar tarqaldi."),
        mcq("Murojaatga imzo chekkan so'nggi boburiy hukmdor kim?", ["Bahodirshoh II", "Akbar", "Avrangzeb", "Humoyun"], "U qo'zg'olonchilar talabi bilan imzolagan."),
        mcq("1858-yilda nima yuz berdi?", ["Hindiston bevosita Britaniya tojiga o'tdi", "Hindiston mustaqil bo'ldi", "Dehli poytaxt bo'ldi", "sipohiylar g'alaba qozondi"], "Kompaniya tugatildi."),
        mcq("Ingliz gazlamalari hind hunarmandlariga qanday ta'sir qildi?", ["ularni xonavayron qildi", "boyitdi", "ta'sir qilmadi", "soliqdan ozod etdi"], "Ular raqobatga dosh bera olmadi."),
    ], terms=[("Sipohiy", "ingliz zobitlari qo'mondonligidagi hind askari"), ("Roja", "hind knyazi")],
        dates=[("1857", "sipohiylar qo'zg'oloni"), ("1858", "Ost-Indiya kompaniyasi tugatildi")],
        people=[("Bahodirshoh II", "so'nggi boburiy hukmdor")]),
    topic(27, "1800–1870-yillarda Xitoy", TEXT[27], [
        tf("Birinchi afyun urushi 1840–1842-yillarda bo'ldi.", "T", "Xitoy mag'lub bo'ldi."),
        tf("Ikkinchi afyun urushida Fransiya Xitoy tomonida edi.", "F", "Fransiya Britaniya bilan birga hujum qildi."),
        tf("Kuchli davlatlar taypinlarga yordam berdi.", "F", "Ular chin sulolasini qo'lladi."),
        tf("Taypinlar qo'shinida bir million kishi bo'lgan.", "N", "Matnda qo'shin soni yo'q."),
        mcq("Birinchi urushdan keyin Britaniya qaysi orolni oldi?", ["Gonkongni", "Tayvanni", "Jejudoni", "Filippinni"], "Gonkong 1842-yilda berildi."),
        mcq("Taypinlar davlatining markazi qaysi shahar edi?", ["Nankin", "Pekin", "Guanchjou", "Shanxay"], "U 1864-yilda olindi."),
        mcq("Taypinlarga kim boshchilik qilgan?", ["Xun Syutsyuan", "Abaxay", "Shunchji", "Van Yanmin"], "Qishloq o'qituvchisi."),
        mcq("1757-yilda tashqi savdo qaysi port orqali qoldirildi?", ["Guanchjou", "Nankin", "Gonkong", "Pekin"], "Boshqa portlar yopildi."),
    ], terms=[("Afyun", "kuchli giyohvand modda"), ("Yopiq eshiklar siyosati", "mamlakatni tashqi dunyodan ajratib qo'yish"), ("Yarimmustamlaka", "rasman mustaqil, amalda qaram davlat")],
        dates=[("1757", "portlar yopildi"), ("1840–1842", "Birinchi afyun urushi"), ("1850–1864", "taypinlar qo'zg'oloni"), ("1856–1860", "Ikkinchi afyun urushi")],
        people=[("Xun Syutsyuan", "taypinlar yo'lboshchisi")]),
    topic(28, "1800–1870-yillarda Yaponiya", TEXT[28], [
        tf("Yaponiyani ochilishga birinchi bo'lib AQSH majbur qildi.", "T", "1854-yilda harbiy flot yordamida."),
        tf("Meydzi islohotlari knyazlar hokimiyatini kuchaytirdi.", "F", "Knyazlar hokimiyati tugatildi."),
        tf("Islohotdan keyin armiyada faqat samuraylar xizmat qildi.", "F", "Umumiy harbiy majburiyat joriy etildi."),
        tf("1854-yilda Yaponiyaga AQSHning 9 ta kemasi kelgan.", "N", "Matnda kemalar soni yo'q."),
        mcq("\"Meydzi\" so'zi nimani anglatadi?", ["ma'rifatli boshqaruv", "kunchiqar yurt", "harbiy hukmdor", "yangi pul"], "Imperator Mutsuxito davri nomi."),
        mcq("Yaponiyaning yagona pul birligi qanday nomlandi?", ["iyena", "dollar", "rupiya", "yuan"], "Meydzi davrida joriy etildi."),
        mcq("So'nggi syogun hokimiyatdan qachon voz kechdi?", ["1867-yilda", "1854-yilda", "1858-yilda", "1603-yilda"], "Imperator foydasiga."),
        mcq("Yapon armiyasi uchun mutaxassislar qaysi davlatdan chaqirilgan?", ["Fransiyadan", "Xitoydan", "Rossiyadan", "Koreyadan"], "Qo'shin yevropacha tuzildi."),
    ], terms=[("Modernizatsiya", "zamonaviylashtirish"), ("Eksterritoriallik", "chet ellikning mahalliy sudga bo'ysunmasligi")],
        dates=[("1854", "AQSH bilan birinchi shartnoma"), ("1858", "yangi portlar ochildi"), ("1867", "syogunlik tugadi")],
        people=[("Mutsuxito", "Meydzi davri imperatori")]),
    topic(29, "1800–1870-yillarda Koreya", TEXT[29], [
        tf("Kojon 1863-yilda 12 yoshida taxtga o'tirdi.", "T", "Mamlakatni otasi boshqardi."),
        tf("Koreya 1832-yilda inglizlar bilan savdo shartnomasi tuzdi.", "F", "Ularga rad javobi berildi."),
        tf("Tevongun noron zodagonlarining hokimiyatini kuchaytirdi.", "F", "U ularning hukmronligini chekladi."),
        tf("Vabodan 100 ming koreys o'lgan.", "N", "Matnda aniq son yo'q."),
        mcq("1811–1812-yilgi qo'zg'olonga kim rahbarlik qilgan?", ["Xon Gyon Ne", "Li Sun Sin", "Kojon", "Li Xa In"], "Qo'zg'olon bostirilgan."),
        mcq("Li Xa In nimani tikladi?", ["Kyonbokkun saroyini", "Pekin saroyini", "Edo qal'asini", "Seul portini"], "Saroy yaponlar bosqinida yongan edi."),
        mcq("Fransiya Koreyaga nega kema yubordi?", ["missionerlar qatl etilgani uchun", "qurol sotish uchun", "ocharchilikka yordam uchun", "qirol taklifi bilan"], "Yurish natijasiz tugadi."),
        mcq("Xitoy ochilgach, Koreya qanday yo'l tutdi?", ["yanada yopildi", "portlarini ochdi", "Fransiyaga qo'shildi", "Yaponiya bilan birlashdi"], "Yakkalanish siyosati kuchaydi."),
    ], terms=[("Tevongun", "qirolning otasiga beriladigan unvon"), ("Missioner", "o'z dinini boshqa yurtda targ'ib qiluvchi ruhoniy")],
        dates=[("1811–1812", "Xon Gyon Ne qo'zg'oloni"), ("1831", "Koreya yepiskopligi tuzildi"), ("1863", "Kojon taxtga o'tirdi")],
        people=[("Li Xa In", "Kojon nomidan boshqargan tevongun"), ("Kojon", "Koreya qiroli")]),
]
