"""11-sinf «O'zbekiston tarixi» (2025, A. Zamonov, O. Abdimo'minov, I. Bobojonov) — 6–9-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- 1991–2016-yillarda aholi 11 millionga yaqin ko'paygan (darslikda 1 million; o'sha sahifadagi 20,6 va 32 million raqamlariga zid).
- Darslikdagi «ocharchilik ostonasi», «faqat O'zbekistonda o'sish» kabi bahsli baholar olinmadi.
"""
from helpers import mcq, tf, topic

CHAPTER = "2-bob. Iqtisodiy islohotlar va ijtimoiy siyosat"

TEXT = {
    6: [
        "## Bozor iqtisodiyotiga o'tish",
        "Mustaqillikning boshida iqtisodiyot og'ir ahvolda edi. Rejali xo'jalikdan bozor iqtisodiyotiga o'tish kerak bo'ldi. Islom Karimov beshta tamoyilni taklif qildi: iqtisodiyot siyosatdan ustun, davlat bosh islohotchi, qonun ustuvor, ijtimoiy himoya kuchli, islohotlar bosqichma-bosqich. Bu yo'l \"o'zbek modeli\" deb ataldi.",
        "## Milliy valyuta",
        "Dastlab mamlakatda rubl ishlatildi, bu narxlarni beqaror qilardi. 1993-yil noyabrda vaqtinchalik so'm-kupon chiqarildi. 1994-yil 1-iyulda milliy valyuta — so'm muomalaga kiritildi.",
        "## Xususiylashtirish",
        "1991-yil noyabrda mulkni davlat tasarrufidan chiqarish haqida qonun qabul qilindi. Avval uy-joy, do'kon va kichik korxonalar, 1995-yildan yirikroq korxonalar xususiy qo'lga o'tdi. 2017-yildan davlat ulushi yana qisqartirildi va so'm erkin ayirboshlanadigan bo'ldi.",
        "## Transport",
        "Yangi temiryo'llar, jumladan, Toshguzar–Boysun–Qumqo'rg'on va Angren–Pop yo'nalishlari qurildi. 2011-yilda tezyurar \"Afrosiyob\" poyezdi qatnay boshladi. 2016-yilda Qamchiq tunneli Farg'ona vodiysini poytaxt bilan bog'ladi. Toshkent metrosi 70 kilometrdan oshdi. 1996-yilda Asakada avtomobil zavodi, 2020-yillarda Jizzaxda yangi zavodlar ish boshladi.",
        "## Qishloq xo'jaligi",
        "1990-yilda g'allaning 82 foizi chetdan keltirilardi. Yer dehqon va fermerlarga uzoq muddatli ijaraga berildi. O'zbekiston g'alla mustaqilligiga erishdi. Keyinroq paxtani yetishtirish va qayta ishlashni birlashtirgan klasterlar paydo bo'ldi. Paxta maydonlarining bir qismi bog'larga aylantirildi, tomchilab sug'orish kengaydi.",
    ],
    7: [
        "## Iqtisodiyotni yangilash",
        "Sovet davrida O'zbekiston asosan xomashyo, birinchi navbatda paxta yetkazib berardi. Mustaqillikdan keyin yangi sanoat korxonalari qurildi. Buxoro neftni qayta ishlash zavodi, Sho'rtan gaz-kimyo majmuasi, Qo'ng'irot soda zavodi, Samarqand avtobus zavodi shular jumlasidan.",
        "## 2017-yildan keyingi islohotlar",
        "2017-yilda valyuta bozori erkinlashtirildi. Odamlar xorijiy pulni bankdan bemalol sotib oladigan va sotadigan bo'ldi. Ijtimoiy soliq stavkasi 25 foizdan 12 foizga tushirildi. Ipoteka krediti bo'yicha yordam joriy etildi. \"Tashabbusli byudjet\" orqali aholi qaysi loyihaga pul ajratilishini ovoz berib tanlaydi.",
        "## Erkin iqtisodiy zonalar",
        "Bunday hududda investorlarga soliq va bojxona yengilliklari beriladi. Maqsad — korxona ochish, ish o'rni yaratish va eksportni oshirish. Dastlab \"Navoiy\", keyin \"Angren\" va \"Jizzax\" zonalari tashkil etildi. \"Urgut\", \"G'ijduvon\" va boshqalar ham qo'shildi. Dori ishlab chiqaradigan maxsus zonalar ham bor.",
        "## Jahon bozoriga chiqish",
        "O'zbekistonning yirik savdo hamkorlari — Xitoy, Rossiya, Qozog'iston va Turkiya. Mamlakat Jahon savdo tashkilotiga kirish uchun 1994-yilda ariza bergan. Uzoq tanaffusdan keyin muzokaralar qayta tiklandi.",
        "## Moliya bozori",
        "2018-yilda O'zbekiston birinchi marta kredit reytingini oldi. 2019-yilda London birjasida ilk yevroobligatsiyalar joylashtirildi. Davlat bu qimmatli qog'ozlarni sotib, qarz mablag'i oladi. 2023-yilda yalpi ichki mahsulot birinchi marta 100 milliard dollardan oshdi. Xitoy–Qirg'iziston–O'zbekiston temiryo'li kabi loyihalar yangi savdo yo'llarini ochadi.",
    ],
    8: [
        "## Aholi soni",
        "1991-yilda O'zbekistonda 20,6 million kishi yashardi. 2016-yilda aholi 32 milliondan, 2024-yilda 37 milliondan oshdi. Shahar va qishloq aholisi deyarli teng. Aholining katta qismini yoshlar tashkil etadi.",
        "## O'tish davri qiyinchiliklari",
        "1990-yillarda ko'p bolali va kam daromadli oilalar qiynaldi. Davlat byudjetida pul yetishmadi, maosh va pensiyalar past edi. Shu sababli yordam eng muhtojlarga, mahalla orqali manzilli berila boshladi.",
        "## Ijtimoiy himoya",
        "Keyingi yillarda \"Temir daftar\", \"Ayollar daftari\" va \"Yoshlar daftari\" tuzildi. Ularga yordamga muhtoj odamlar kiritildi. 2023-yilda Ijtimoiy himoya milliy agentligi tashkil etildi. Tumanlarda \"Inson\" ijtimoiy xizmatlar markazlari ochildi. Darslikda kambag'allik darajasi 6,6 foizgacha tushgani aytiladi.",
        "## Sog'liqni saqlash",
        "1996-yilda fuqarolar sog'lig'ini saqlash haqida qonun qabul qilindi. Qishloq vrachlik punktlari, shoshilinch yordam tizimi va ixtisoslashgan markazlar yaratildi. Xususiy shifoxonalar ko'paydi. O'zbekistonda suyak ko'migini donordan ko'chirib o'tkazish yo'lga qo'yildi. O'rtacha umr 1990-yildagi 67 yoshdan 2023-yilda 74 yoshga yaqinlashdi.",
        "## Ish va uy-joy",
        "Tuman va shaharlarda bandlikka ko'maklashish markazlari ochildi. Oilaviy tadbirkorlik uchun imtiyozli kreditlar beriladi. 2009–2016-yillarda qishloqlarda 70 mingdan ortiq namunaviy uy qurildi. Keyin barcha viloyatlarda \"Yangi O'zbekiston\" massivlari barpo etila boshladi. Ular maktab, bog'cha va shifoxonasi bor yangi turar joylardir. 2024-yilda ikki mingdan ortiq ko'p qavatli uy bitkazildi.",
    ],
    9: [
        "## Ko'p millatli mamlakat",
        "O'zbekistonda 130 dan ortiq millat va elat vakillari yashaydi. Aholining 84 foizga yaqini o'zbeklar. Qozoq, tojik, qoraqalpoq, rus, koreys va boshqa xalqlar ham bor. Konstitutsiya hamma millatning tili, urf-odati va an'analarini hurmat qilishni kafolatlaydi.",
        "## Madaniy markazlar",
        "1992-yilda Respublika baynalmilal madaniyat markazi tashkil etildi. Avval 10 ta milliy-madaniy markaz bor edi, hozir ular 150 dan ortiq. Viloyatlarda \"Do'stlik uylari\" ochilgan. Maktab, gazeta va ko'rsatuvlar bir necha tilda ishlaydi. Ruslarning \"Maslennitsa\", tatarlarning \"Sabantuy\" kabi bayramlari nishonlanadi.",
        "## Diniy erkinlik",
        "Sovet davrida dinga qattiq cheklov qo'yilgan edi. 1990-yildan boshlab musulmonlar haj ziyoratiga erkinroq bora boshladi. Ramazon va Qurbon hayiti dam olish kuni bo'ldi. Qur'on va hadislar o'zbek tilida chop etildi, masjidlar ta'mirlandi. Konstitutsiyaga ko'ra har kim istagan dinga e'tiqod qiladi yoki hech qaysi dinga e'tiqod qilmaydi.",
        "## Bag'rikenglik",
        "2017-yilda O'zbekiston BMT minbarida \"Ma'rifat va diniy bag'rikenglik\" rezolyutsiyasini taklif qildi. 2018-yilda u bir ovozdan qabul qilindi. 16-noyabr — Xalqaro bag'rikenglik kuni.",
        "## Ilmiy markazlar",
        "Toshkentda Islom sivilizatsiyasi markazi va Imom Moturidiy xalqaro markazi tashkil etildi. Samarqandda hadis va kalom, Buxoroda tasavvuf ilmi maktablari ochildi. Ularda allomalar merosi o'rganiladi. Imom Termiziy va Bahouddin Naqshband ziyoratgohlari obod qilindi. Mamlakatda pravoslav va boshqa xristian jamoalari ham erkin faoliyat yuritadi.",
    ],
}

TOPICS = [
    topic(6, "Milliy iqtisodiyotning barpo etilishi", TEXT[6], [
        tf("So'm 1994-yil 1-iyulda muomalaga kiritilgan.", "T", "So'm-kupon o'rniga."),
        tf("\"O'zbek modeli\" uchta tamoyildan iborat.", "F", "Beshta tamoyildan."),
        tf("\"Afrosiyob\" — tezyurar poyezd.", "T", "2011-yildan qatnaydi."),
        tf("1990-yilda O'zbekiston g'allani chetdan olmagan.", "F", "82 foizi chetdan kelgan."),
        mcq("Farg'ona vodiysini Toshkent bilan nima bog'ladi?", ["Qamchiq tunneli", "Amudaryo ko'prigi", "Navoiy zonasi", "Yunusobod metrosi"], "2016-yilda ochilgan."),
        mcq("Qaysi biri \"o'zbek modeli\" tamoyili?", ["Bosqichma-bosqich o'tish", "Bir kunda xususiylashtirish", "Pulni bekor qilish", "Yerni sotish"], "Beshinchi tamoyil."),
        mcq("1996-yilda avtomobil zavodi qayerda ish boshladi?", ["Asakada", "Nukusda", "Termizda", "Navoiyda"], "Andijon viloyati."),
        mcq("So'm-kupon qachon chiqarildi?", ["1993-yil", "1991-yil", "1994-yil", "1996-yil"], "Vaqtinchalik pul edi."),
    ], terms=[
        ("Bozor iqtisodiyoti", "narx va ishlab chiqarishni talab hamda taklif belgilaydigan tizim"),
        ("Xususiylashtirish", "davlat mulkini xususiy egalarga o'tkazish"),
        ("Klaster", "mahsulotni yetishtirishdan qayta ishlashgacha birlashtirgan tizim"),
    ], dates=[
        ("1994-yil 1-iyul", "so'm muomalaga kirdi"),
        ("1996-yil", "Asaka avtomobil zavodi"),
        ("2011-yil", "\"Afrosiyob\" poyezdi"),
        ("2016-yil", "Qamchiq tunneli"),
    ]),

    topic(7, "Mamlakatda ishlab chiqarish salohiyatining oshishi va jahon iqtisodiyotiga integratsiyalashuv", TEXT[7], [
        tf("2017-yilda valyuta bozori erkinlashtirilgan.", "T", "Valyuta bankda erkin sotiladi."),
        tf("Erkin iqtisodiy zonada soliqlar yuqoriroq.", "F", "Yengilliklar beriladi."),
        tf("O'zbekiston yevroobligatsiyalari ilk bor 2019-yilda joylashtirilgan.", "T", "London birjasida."),
        tf("O'zbekiston Jahon savdo tashkilotiga 1994-yilda a'zo bo'lgan.", "F", "O'sha yili jarayon boshlangan, xolos."),
        mcq("\"Tashabbusli byudjet\"da loyihani kim tanlaydi?", ["Aholi ovoz berib", "Xorijiy banklar", "Faqat vazirlar", "Investorlar"], "Portal orqali."),
        mcq("YAIM birinchi marta 100 milliard dollardan qachon oshdi?", ["2023-yil", "2016-yil", "2019-yil", "1996-yil"], "Yalpi ichki mahsulot."),
        mcq("Ijtimoiy soliq necha foizga tushirildi?", ["12", "25", "30", "1"], "Ilgari 25 foiz edi."),
        mcq("Eng avval tashkil etilgan zona qaysi?", ["\"Navoiy\"", "\"Urgut\"", "\"Termiz\"", "\"G'ijduvon\""], "Logistika markazi bilan birga."),
    ], terms=[
        ("Investor", "foyda olish uchun mablag' kiritadigan shaxs yoki tashkilot"),
        ("Erkin iqtisodiy zona", "soliq va bojxona yengilliklari bor maxsus hudud"),
        ("Obligatsiya", "qarz majburiyatini bildiruvchi qimmatli qog'oz"),
    ], dates=[
        ("2017-yil", "valyuta islohoti"),
        ("2018-yil", "birinchi kredit reytingi"),
        ("2019-yil", "ilk yevroobligatsiyalar"),
    ]),

    topic(8, "Ijtimoiy siyosat va uni amalga oshirish bosqichlari", TEXT[8], [
        tf("2024-yilda aholi 37 milliondan oshgan.", "T", "1991-yilda 20,6 million edi."),
        tf("O'rtacha umr 1990-yildan beri qisqargan.", "F", "67 dan 74 yoshga yaqinlashgan."),
        tf("\"Temir daftar\"ga yordamga muhtojlar kiritilgan.", "T", "Manzilli yordam uchun."),
        tf("Ijtimoiy himoya milliy agentligi 1996-yilda tuzilgan.", "F", "2023-yilda."),
        mcq("\"Inson\" markazlari nima qiladi?", ["Ijtimoiy xizmat ko'rsatadi", "Valyuta sotadi", "Harbiy tayyorlaydi", "Kitob chop etadi"], "Tuman va shaharlarda."),
        mcq("1991-yilda aholi qancha edi?", ["20,6 million", "37 million", "10 million", "32 million"], "Mustaqillik yili."),
        mcq("Fuqarolar sog'lig'ini saqlash qonuni qachon qabul qilindi?", ["1996-yil", "2001-yil", "2017-yil", "1991-yil"], "Sohaning huquqiy asosi."),
        mcq("\"Yangi O'zbekiston\" massivlari nima?", ["Yangi turar joylar", "Sport o'yinlari", "Jurnallar", "Paxta maydonlari"], "Maktab va bog'chasi bilan quriladi."),
    ], terms=[
        ("Demografiya", "aholi soni va tarkibini o'rganuvchi fan"),
        ("Ijtimoiy himoya", "muhtojlarga davlat yordami tizimi"),
        ("Subsidiya", "davlat qaytarmaslik sharti bilan beradigan pul yordami"),
    ], dates=[
        ("1996-yil", "sog'liqni saqlash qonuni"),
        ("2023-yil", "Ijtimoiy himoya milliy agentligi"),
    ]),

    topic(9, "Millatlararo totuvlik va diniy bag'rikenglik", TEXT[9], [
        tf("O'zbekistonda 130 dan ortiq millat va elat yashaydi.", "T", "Ko'p millatli mamlakat."),
        tf("Konstitutsiya hammani bir dinga e'tiqod qilishga majburlaydi.", "F", "Vijdon erkinligini kafolatlaydi."),
        tf("Baynalmilal madaniyat markazi 1992-yilda tuzilgan.", "T", "Milliy markazlarni birlashtirgan."),
        tf("16-noyabr — Mustaqillik kuni.", "F", "Xalqaro bag'rikenglik kuni."),
        mcq("\"Ma'rifat va diniy bag'rikenglik\" rezolyutsiyasini qaysi tashkilot qabul qildi?", ["BMT", "NATO", "MDH", "Jahon banki"], "2018-yilda."),
        mcq("Aholining necha foizi o'zbeklar?", ["84 ga yaqin", "50 ga yaqin", "30 ga yaqin", "99 ga yaqin"], "Eng katta millat."),
        mcq("Imom Moturidiy markazi nimani o'rganadi?", ["Alloma merosi va kalom ilmini", "Paxta navlarini", "Kosmosni", "Bozor narxlarini"], "Toshkentda joylashgan."),
        mcq("\"Sabantuy\" qaysi xalq bayrami?", ["Tatarlar", "Koreyslar", "Ruslar", "Uyg'urlar"], "Boshqirdlarda ham bor."),
    ], terms=[
        ("Bag'rikenglik", "boshqalarning dini va qarashiga hurmat"),
        ("Vijdon erkinligi", "istagan dinga e'tiqod qilish yoki qilmaslik huquqi"),
        ("Konfessiya", "diniy jamoa yoki yo'nalish"),
    ], dates=[
        ("1992-yil", "Baynalmilal madaniyat markazi"),
        ("2018-yil", "BMTning bag'rikenglik rezolyutsiyasi"),
    ]),
]
