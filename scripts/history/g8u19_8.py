"""8-sinf «O'zbekiston tarixi» (2019) — 26–29-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Hasanbek Rumlu "Ahsan ut-tavorix"ni XVI asrda (1570-yillar) yozgan — darslikdagi "XVII asr" o'rniga.
- Xivaning "mil. avv. V asrda bunyod etilgani" an'anaviy sana sifatida berildi (2500 yillik 1997-yilda nishonlangan).
- Beneveni Xivaga 1725-yilda Buxorodan qaytishda kelgan.
"""
from helpers import mcq, tf, topic

CHAPTER = "III bob. Xiva xonligi"

TEXT = {
    26: [
        "## Yer egaligi",
        "Barcha yer davlat mulki hisoblangan va davlat (podshoh), mulk hamda vaqf yerlariga bo'lingan. Xon va uning qarindoshlariga tegishli yerlar mulki xolis, mulki xossa, amloki xossa deb atalib, ulardan xazinaga soliq to'lanmagan. Yirik amaldorlarga xizmati uchun tarxon yerlari berilgan — ularni meros qoldirib yoki boshqaga o'tkazib bo'lmagan. Davlat yerining bir qismi sotilib, xususiy mulkka aylangan; egasiga vasiqa (hujjat) berilgan. Xazina daromadi asosan mayda dehqon xo'jaliklaridan tushgan: yer hajmiga qarab yiliga 1 dan 3 tillagacha soliq olingan. Davlat yerini ijaraga oluvchi bevatan, xususiy yerni ijaraga oluvchi koranda, vaqf yerini ijaraga oluvchi vaqfchi deb atalgan. Vaqf yerlari sug'oriladigan yerlarning 40 foizga yaqinini egallagan.",
        "## Otliq yer va soliqlar",
        "Xivada boshqa xonliklarda bo'lmagan shartli yer egaligi — otliq bo'lgan: xonlar turkman otliqlariga tayangani uchun har bir otliq hisobiga 30–50 tanob yer berilgan, yer egasi esa chaqiriq bo'lganda qurollangan otliq yuborgan. Yerlar har uch yilda qayta xatlangan. Asosiy yer solig'i salg'ut deb atalgan; hunarmand, savdogar va chorvadorlar mulk qiymatining 2,5 foizi miqdorida zakot to'lagan. Soliqni yil boshida yoki bir necha yil oldindan undirish barot deb atalgan. Aholi har yili 12 kunlik begar majburiyatini o'tab, kanal qazish, yo'l va bino qurishda ishlagan.",
        "## Shaharlar",
        "Xorazmda turli davrlarda Ko'hna Urganch (Gurganj), Vazir, Yangi Urganch va Xiva poytaxt bo'lgan. Gurganj 995-yilda Ma'mun ibn Muhammad xorazmshoh bo'lgach poytaxtga aylangan, u yerda Beruniy va Ibn Sino ishlagan Ma'mun akademiyasi faoliyat ko'rsatgan; keyin mo'g'ullar shaharni vayron qilgan. Amudaryo o'zanini o'zgartirgach shahar suvsiz qoldi va Abulg'oziy Bahodirxon 1646-yilda Yangi Urganchni qurdirdi. Xiva XVII asr boshidan 1920-yilgacha poytaxt bo'lgan; 1997-yilda uning 2500 yilligi nishonlandi. Shahar ichki qism — Ichan qal'a va tashqi qism — Dishan qal'aga bo'lingan. Ichan qal'aga to'rt darvoza orqali kirilgan; 26 gektarli bu hududda 54 tarixiy obida bor, 1990-yilda u YUNESKO Butunjahon merosi ro'yxatiga kiritilgan. Dishan qal'ani 1842-yilda Olloqulixon uzunligi 6250 metr, balandligi 7–8 metrli devor bilan o'ratgan, unda 10 darvoza bo'lgan.",
        "## Savdo",
        "Xivaning usti yopiq bozori ichki savdoda muhim edi. Xonlikdan qorako'l teri, gilam, ipak, kunjut, bug'doy, turkman otlari chiqarilgan; Eron, Afg'oniston va Buxoro bilan savdo qiluvchilar \"buxorochi\" deb atalgan. Rossiyaga paxta, jun, ipak chiqarilib, undan gazlama, qand, metall buyumlar keltirilgan. Xivaning Rossiyaga eksporti 1844-yilda 137 ming rubldan 1867-yilda 1,5 million rublga o'sgan.",
    ],
    27: [
        "## Qo'shnilar bilan munosabatlar",
        "XIX asrning birinchi yarmida Xiva Buxoro, Qo'qon, Afg'oniston, Eron, Hindiston va Usmonlilar bilan savdo va elchilik aloqalarini rivojlantirdi: xonlik orqali Kaspiy dengiziga, u yerdan Makkaga yo'l o'tardi. Marv uchun Buxoro bilan kurash davom etdi; Muhammad Rahimxon I 1822-yilda Marvni qaytarib oldi va 1845-yilda Xiva uni uzil-kesil qo'shib oldi. 1812-yilda Eron va qozoqlarning O'rta juzidan elchilar keldi. Muhammad Rahimxon I Afg'onistonda Shoh Mahmudning taxtga qaytishiga yordam berib, evaziga xivalik savdogarlar Kobulda erkin savdo huquqini oldi. 1843–1844-yillarda Qo'qon elchilari bilan do'stlik va savdo bo'yicha kelishildi. Olloqulixon chet ellik savdogarlar uchun 14 gumbazli tim, ikki qavatli 105 hujrali karvonsaroy va omborxonadan iborat majmua qurdirdi.",
        "## Rossiya bilan savdo va ziddiyatlar",
        "Ikki davlat savdodan manfaatdor edi: Xiva uchun Rossiyaga yo'l xavfsiz, rus sanoat mollari kerakli edi; Rossiya esa Xivani o'z mollari bozori va arzon xomashyo manbai deb bilardi. Xiva savdogarlari Nijniy Novgorod yarmarkasida qatnashgan. Ammo har ikki tomon Kichik juz qozoqlari va qoraqalpoqlarni o'z fuqarosi deb hisoblagani va boj masalasi munosabatlarni buzdi. Rossiya 1822-yilda O'rta juzni, 1824-yilda Kichik juzni bo'ysundirgach, chegaralar yaqinlashdi; Rossiya Amudaryoda o'z kemalari suzishiga ruxsat ham talab qildi.",
        "## Perovskiy yurishi va \"Majburiyatlar akti\"",
        "1839-yilda V. Perovskiy harbiy ekspeditsiyasi Xivaga yo'l oldi, ammo Ustyurtdagi qattiq sovuq, oziq-ovqat va yem-xashak yetishmasligidan katta talafot ko'rib, orqaga qaytdi. Shunga qaramay bu yurish Xiva xonini kelishuvga majbur qildi. G. Danilevskiy missiyasi natijasida 1842-yil 27-dekabrda \"Majburiyatlar akti\" imzolandi: Xiva Rossiyaga qarshi harakat qilmaslik, karvonlar talanishiga yo'l qo'ymaslik, rus fuqarolari xavfsizligini ta'minlash majburiyatini oldi, rus mollari bojining 5 foizdan oshmasligi belgilandi. Bu shartlar aslida Rossiya xohishining majburan qabul qildirilishi edi.",
        "## O'zbek davlatlarining yakkalanishi",
        "1847-yilda Rossiya xonliklar yo'lida harbiy istehkomlar qurdi — bu harbiy bosqin tomon burilish edi. Afg'onistonda mag'lubiyatga uchragan Britaniya Rossiya bilan kelishib, Afg'onistonni ikki imperiya o'rtasidagi bufer hudud deb tan oldi va Rossiyaning O'rta Osiyodagi siyosatiga qarshilik qilmaydigan bo'ldi. Endi o'zbek davlatlarini faqat o'zaro ittifoq qutqarishi mumkin edi, ammo ichki ziddiyatlar va qo'rquv tufayli ular birlasha olmadi.",
    ],
    28: [
        "## Madaniy siyosat",
        "Xiva xonlari Xorazmning avvalgi shon-shuhratini tiklab, O'rta Osiyo markazi bo'lishga intilgani uchun boshqa xonliklarga qaraganda madaniyatga ko'proq e'tibor bergan. Xorazm Ma'mun akademiyasi va Xorazmshohlar saltanati vatani edi. Xiva davri ilm-fani ma'muniylar darajasiga yeta olmagan bo'lsa ham, shahar qurilishi, kanallar va boy kutubxonaga katta mablag' sarflangan, bizga ajoyib me'moriy meros qolgan.",
        "## Adabiyot: Munis va Ogahiy",
        "Shermuhammad Munis Xorazmiy 1800-yilda saroy kotibi bo'ldi, 1804-yilda birinchi devonini tuzdi; uning she'rlar to'plami 20 mingdan ortiq misradan iborat. Ta'limga bag'ishlangan \"Savodi ta'lim\" she'riy qo'llanmasi o'qish va husnixatni o'rgatishga mo'ljallangan. Uning jiyani Muhammad Rizo Ogahiy 1809-yilda Qiyot qishlog'ida mirob oilasida tug'ilgan, Xiva madrasalarida o'qib, arab va fors tillarini, Navoiy ijodini chuqur o'rgangan. 1829-yilda Munis vafot etgach, mirob etib tayinlangan. Ogahiy she'rlari 19 ming misradan iborat bo'lib, g'azallari Shashmaqom kuylariga tushadi. U Sa'diyning \"Guliston\"i, Jomiyning \"Yusuf va Zulayho\"si va Nizomiy dostonlarini o'zbek tiliga tarjima qilgan.",
        "## Tarixnavislik",
        "Xorazm tarixnavislik maktabiga Abulg'oziy Bahodirxon asos solgan: uning o'zbek tilida yozilgan \"Shajarayi turk\" asarida Xorazmning 1512–1663-yillardagi tarixi ham bor. Uning topshirig'i bilan temuriylar shajarasini sharhlagan \"Dastur ul-amal\" yozilgan. Munisning \"Firdavs ul-iqbol\" asari Xorazm tarixini 1825-yilgacha yoritadi; uni Ogahiy tugatgan. Ogahiy \"Riyoz ud-davla\" (1825–1842), \"Zubdat ut-tavorix\" (1843–1846), \"Jomi ul-voqeati sultoniy\" (1846–1855) asarlarida keyingi voqealarni bayon etgan.",
        "## Kitob san'ati va ta'lim",
        "XVI asrdan Xiva xonlari kutubxonalarida xattotlik maktabi shakllandi: xattot Hamadoniy 1556-yilda \"Shohnoma\"ni ko'chirgan, XVII–XVIII asrlarda Muhammad Yusuf Roziy, Bobojon Sanoiy kabi ustalar ijod qilgan. Bir kitobni yaratishda kotib-xattot, muzahhib (oltin suvi yurituvchi), lavvoh (sarlavha bituvchi), miniatyurachi va sahhof (muqovalovchi) birga ishlagan. XIX asrda xonlikda 1,5 mingga yaqin boshlang'ich maktab va 103 madrasa bo'lib, shundan 22 tasi Xivada edi. Madrasada diniy ilmlardan tashqari arab grammatikasi, mantiq, matematika, geografiya, tarix o'qitilgan; bitiruvchilar qozi, imom yoki mudarris bo'lgan. Ta'lim xarajatlari vaqf daromadidan qoplangan.",
    ],
    29: [
        "## Arxiv hujjatlari",
        "Xiva xonligi tarixi haqidagi bilimlarimiz, avvalo, tarixiy hujjatlarga tayanadi. 1873-yilda xonlik bosib olingach, xon devoni hujjatlari Peterburgga olib ketildi va faqat 1962-yilda Toshkentga — O'zbekiston davlat arxiviga qaytarildi. Bir qismi Beruniy nomidagi Sharqshunoslik institutida saqlanadi. Bu hujjatlar davlat tuzumi, soliqlar, pul muomalasi, ma'muriy bo'linish va savdo haqida qimmatli ma'lumot beradi.",
        "## Mahalliy mualliflar",
        "Hasanbek Rumluning XVI asrda yozilgan \"Ahsan ut-tavorix\" (\"Eng go'zal tarix\") asari XVI asrning birinchi yarmidagi Xiva tarixini yoritadi. Abulg'oziy Bahodirxonning (1603–1664) \"Shajarayi turk\" asari turkiy qabilalar shajarasi va Abulg'oziyning davlatni birlashtirish uchun kurashi haqida hikoya qiladi; uning 1512–1663-yillar voqealariga bag'ishlangan bobi ayniqsa muhim. Munisning \"Firdavs ul-iqbol\" asari Xorazmning 1572–1825-yillardagi tarixini izchil bayon etadi, uni Ogahiy davom ettirgan. Xudoyberdi Avaz Muhammadning \"Dili g'aroyib\" asari ham shaharlar haqida ma'lumot beradi.",
        "## Rus va Yevropa mualliflari",
        "Rus elchisi I. D. Xoxlov (1620–1622) Xiva va Buxoro o'rtasidagi sovuq munosabatlar, hatto viloyatlar orasida ham boj olinishi haqida yozgan. Florio Beneveni 1725-yilda Xivaga kelgan; uning esdaliklarida Rossiyaning Sherg'oziyxonga qarshi kuchlarni qo'llash niyati aks etgan. 1819-yilda kelgan N. N. Muravyovning esdaliklari obidalar, boshqaruv, hunarmandchilik va savdo haqida batafsil bo'lib, fransuz va nemis tillariga tarjima qilingan; u xivaliklar mehnati cho'lni bog'-rog'ga aylantirganini yozgan. G. Danilevskiy va R. Baziner Xiva savdosi va sanoati haqida asar yozgan, N. Ignatyev 1858-yilgi missiya esdaliklarini qoldirgan. Ingliz A. Jenkinsonning XVI asrdagi safar esdaliklari va venger sharqshunosi X. Vamberining \"O'rta Osiyo bo'ylab sayohat\" asari ham muhim manbalardir.",
        "## O'zbekiston olimlari",
        "Akademik I. Mo'minov rahbarligida \"Xorazmning qadimgi davrdan hozirgi kungacha bo'lgan tarixi\" (1976) yaratildi. Akademik Ya. G'ulomovning \"Xorazmning sug'orilish tarixi\", M. Yo'ldoshevning Xiva xonligidagi yer egaligi va davlat tuzilishiga oid asari, D. Alimova tahriridagi \"O'zbekiston tarixi\" va 1997-yilda chop etilgan \"Xiva — ming gumbaz shahri\" kitobi ham muhim tadqiqotlardir.",
    ],
}

TOPICS = [
    topic(26, "Xiva xonligida ijtimoiy-iqtisodiy hayot. Shaharlar", TEXT[26], [
        tf("Xivada otliq deb atalgan shartli yer egaligi bo'lgan.", "T", "Har bir otliq uchun 30–50 tanob yer berilgan."),
        tf("Ichan qal'a 1990-yilda YUNESKO ro'yxatiga kiritilgan.", "T", "Butunjahon merosi sifatida."),
        tf("Tarxon yerlarini meros qoldirish mumkin bo'lgan.", "F", "Undan faqat vaqtincha foydalanilgan."),
        tf("Yangi Urganchni Arab Muhammadxon qurdirgan.", "F", "Uni 1646-yilda Abulg'oziy Bahodirxon qurdirgan."),
        mcq("Xiva xonligida asosiy yer solig'i qanday atalgan?", ["Salg'ut", "Xiroj", "Barot", "Begar"], "Salg'ut."),
        mcq("Vaqf yerini ijaraga oluvchi qanday atalgan?", ["Vaqfchi", "Koranda", "Bevatan", "Tanhodor"], "Koranda — xususiy yer ijarachisi."),
        mcq("Dishan qal'a devorini kim qurdirgan?", ["Olloqulixon", "Muhammad Aminxon", "Abulg'oziy", "Eltuzarxon"], "1842-yilda, uzunligi 6250 metr."),
        mcq("Aholi o'taydigan 12 kunlik davlat majburiyati qanday atalgan?", ["Begar", "Yasoq", "Barot", "Zakot"], "Begar."),
    ], terms=[
        ("Otliq", "otliq askar berish sharti bilan beriladigan yer"),
        ("Vasiqa", "mulk hujjati"),
        ("Salg'ut", "Xivadagi yer solig'i"),
        ("Ichan qal'a", "Xivaning ichki shahri"),
    ], dates=[
        ("995-yil", "Gurganj Xorazm poytaxti bo'ldi"),
        ("1646-yil", "Yangi Urganch qurildi"),
        ("1990-yil", "Ichan qal'a YUNESKO ro'yxatida"),
        ("1997-yil", "Xivaning 2500 yilligi"),
    ], people=[
        ("Ma'mun ibn Muhammad", "Xorazmshoh"),
        ("Olloqulixon", "Dishan qal'a devorini qurdirgan"),
    ]),

    topic(27, "Xiva xonligining tashqi siyosati", TEXT[27], [
        tf("\"Majburiyatlar akti\" 1842-yilda imzolangan.", "T", "27-dekabrda."),
        tf("Xiva 1845-yilda Marvni uzil-kesil egallagan.", "T", "Buxoro bilan uzoq kurashdan so'ng."),
        tf("Perovskiy ekspeditsiyasi 1839-yilda Xivani bosib olgan.", "F", "Sovuq va ochlikdan orqaga qaytgan."),
        tf("Britaniya o'zbek davlatlarini Rossiyadan himoya qilishga va'da bergan.", "F", "U Rossiya bilan kelishib, qarshilik qilmaydigan bo'lgan."),
        mcq("Rossiya Kichik juzni qaysi yili bo'ysundirgan?", ["1824", "1822", "1839", "1847"], "O'rta juz — 1822-yilda."),
        mcq("\"Majburiyatlar akti\" bo'yicha rus mollari boji qanchadan oshmasligi kerak edi?", ["5 foiz", "10 foiz", "2,5 foiz", "20 foiz"], "Rossiya bu bandni ham bajarmagan."),
        mcq("Shartnomaga erishgan rus elchisi kim?", ["G. Danilevskiy", "V. Perovskiy", "N. Ignatyev", "N. Muravyov"], "Danilevskiy missiyasi."),
        mcq("Ikki imperiya o'rtasida bufer hudud deb qaysi davlat tan olingan?", ["Afg'oniston", "Eron", "Xiva", "Qo'qon"], "Afg'oniston."),
    ], terms=[
        ("Bufer hudud", "ikki raqib davlatni ajratib turuvchi hudud"),
        ("Istehkom", "harbiy mudofaa inshooti"),
        ("Yarmarka", "katta mavsumiy savdo"),
    ], dates=[
        ("1822-yil", "Xiva Marvni qaytarib oldi"),
        ("1839-yil", "Perovskiy yurishi"),
        ("1842-yil", "\"Majburiyatlar akti\""),
        ("1847-yil", "Rossiya istehkomlar qurdi"),
    ], people=[
        ("Muhammad Rahimxon I", "Xiva xoni"),
        ("V. Perovskiy", "rus generali"),
        ("G. Danilevskiy", "rus elchisi"),
    ]),

    topic(28, "Xiva xonligida madaniy hayot", TEXT[28], [
        tf("Ogahiy Munisning jiyani bo'lgan.", "T", "Munis vafotidan keyin mirob bo'lgan."),
        tf("\"Shajarayi turk\" o'zbek tilida yozilgan.", "T", "Muallifi Abulg'oziy Bahodirxon."),
        tf("\"Firdavs ul-iqbol\"ni Munis to'liq yozib tugatgan.", "F", "Asarni Ogahiy tugatgan."),
        tf("XIX asrda Xiva xonligida madrasa bo'lmagan.", "F", "103 madrasa bo'lgan, 22 tasi Xivada."),
        mcq("Munisning savod o'rgatishga mo'ljallangan asari qaysi?", ["Savodi ta'lim", "Firdavs ul-iqbol", "Dastur ul-amal", "Riyoz ud-davla"], "1804-yilda yozilgan."),
        mcq("\"Guliston\"ni o'zbek tiliga kim tarjima qilgan?", ["Ogahiy", "Munis", "Abulg'oziy", "Bedil"], "Ogahiy mohir tarjimon edi."),
        mcq("Kitobga oltin suvi yurituvchi usta qanday atalgan?", ["Muzahhib", "Sahhof", "Lavvoh", "Kotib"], "Sahhof — muqovalovchi."),
        mcq("Ogahiy qaysi yili tug'ilgan?", ["1809", "1778", "1829", "1804"], "Qiyot qishlog'ida."),
    ], terms=[
        ("Muzahhib", "kitobni oltin bilan bezovchi"),
        ("Sahhof", "muqovalovchi usta"),
        ("Tarixnavislik", "tarix yozish an'anasi"),
    ], dates=[
        ("1804-yil", "Munisning birinchi devoni"),
        ("1809-yil", "Ogahiy tug'ildi"),
        ("1829-yil", "Munis vafot etdi"),
    ], people=[
        ("Munis Xorazmiy", "shoir, tarixchi"),
        ("Ogahiy", "shoir, tarixchi, tarjimon"),
        ("Abulg'oziy Bahodirxon", "\"Shajarayi turk\" muallifi"),
    ]),

    topic(29, "Xiva xonligi tarixi bo'yicha manbalar", TEXT[29], [
        tf("Xiva xonlari arxivi 1962-yilda Toshkentga qaytarilgan.", "T", "Hozir O'zbekiston davlat arxivida."),
        tf("N. Muravyov esdaliklari fransuz va nemis tillariga tarjima qilingan.", "T", "U 1819-yilda Xivada bo'lgan."),
        tf("Xiva arxivi 1873-yildan beri doim Xivada saqlangan.", "F", "U Peterburgga olib ketilgan edi."),
        tf("X. Vamberi rus elchisi bo'lgan.", "F", "U venger sharqshunosi, sayyoh edi."),
        mcq("\"Firdavs ul-iqbol\" Xorazm tarixini qaysi yillar bo'yicha yoritadi?", ["1572–1825", "1512–1663", "1825–1842", "1846–1855"], "300 yillik tarix."),
        mcq("\"Dili g'aroyib\" asari muallifi kim?", ["Xudoyberdi Avaz Muhammad", "Ogahiy", "Munis", "Hasanbek Rumlu"], "1831–1832-yillarda yozilgan."),
        mcq("\"Xorazmning sug'orilish tarixi\" muallifi kim?", ["Ya. G'ulomov", "I. Mo'minov", "M. Yo'ldoshev", "D. Alimova"], "Akademik Yahyo G'ulomov."),
        mcq("Xivaga 1819-yilda kelgan rus elchisi kim?", ["N. Muravyov", "F. Beneveni", "I. Xoxlov", "N. Ignatyev"], "Uning esdaliklari qimmatli manba."),
    ], terms=[
        ("Arxiv", "hujjatlar saqlanadigan joy"),
        ("Manba", "tarixiy ma'lumot olinadigan hujjat yoki asar"),
        ("Esdalik", "guvoh yozib qoldirgan xotiralar"),
    ], dates=[
        ("1873-yil", "arxiv Peterburgga olib ketildi"),
        ("1962-yil", "arxiv Toshkentga qaytarildi"),
        ("1976-yil", "\"Xorazmning qadimgi davrdan...\" tarixi"),
    ], people=[
        ("Hasanbek Rumlu", "tarixchi"),
        ("N. Muravyov", "rus elchisi"),
        ("X. Vamberi", "venger sharqshunosi"),
    ]),
]
