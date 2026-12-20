"""10-sinf «O'zbekiston tarixi» (2017, Q. Rajabov, A. Zamonov) — 23–25-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Muruntov: kon 1958-yilda topilgan, birinchi sanoat oltini 1969-yilda olingan (darslikda 1961 va 1963).
"""
from helpers import mcq, tf, topic

CHAPTER = "5-bob. O'zbekiston barqaror rivojlanish davrida (1959–1983)"

TEXT = {
    23: [
        "## Sharof Rashidov",
        "1959-yil 15-martda O'zbekiston Kompartiyasining birinchi kotibi etib Sharof Rashidov saylandi. U 1917-yilda Jizzaxda tug'ilgan, taniqli yozuvchi ham edi. Respublikani umrining oxirigacha, 1983-yilgacha boshqardi. Uning davrida yangi shaharlar qurildi, cho'llar o'zlashtirildi.",
        "## Toshkentning tiklanishi",
        "1966-yil aprelda Toshkentda kuchli zilzila bo'ldi. Shahar boshqa respublikalar yordamida qayta qurildi. 1977-yil noyabrda Markaziy Osiyodagi birinchi metro ishga tushdi. Uning birinchi navbatida to'qqizta bekat bor edi.",
        "## Boshqa rahbarlar",
        "1959–1970-yillarda Oliy Sovet Prezidiumiga Yodgor Nasriddinova raislik qildi. U SSSRda va Sharqda yuqori davlat lavozimiga ko'tarilgan ilk ayollardan edi. Hukumatni Orif Alimov, Rahmonqul Qurbonov va Normuhammadi Xudoyberdiyev boshqardi.",
        "## Xalq turmushi",
        "1960–1980-yillarda odamlarning ahvoli yaxshilandi. Yangi uylar qurildi, xonadonlarda televizor, muzlatkich va kir yuvish mashinasi paydo bo'ldi. Ammo iqtisodiyot avvalgidek Moskvaga bo'ysunardi.",
        "## Partiya hukmronligi",
        "1977-yilgi SSSR Konstitutsiyasining 6-moddasi Kommunistik partiyani jamiyatning yetakchi kuchi deb belgiladi. Saylangan Sovetlar partiya ruxsatisiz hatto kichik masalani ham hal qila olmasdi. Muhim lavozimlarga faqat partiya tasdiqlagan kishilar tayinlanardi. Bu tartib nomenklatura deb atalgan. Saylovlarda odatda bitta nomzod qatnashardi, xalqning tanlash imkoni yo'q edi.",
    ],
    24: [
        "## Yer osti boyliklari",
        "O'zbekistonda oltin, uran, mis, gaz, neft va ko'mir konlari topildi. Ularni Moskvaga bo'ysunadigan korxonalar qazib oldi. Foydaning juda oz qismi, taxminan bir foizi respublika byudjetiga tushardi. Oltin va uran haqidagi ma'lumotlar maxfiy saqlanardi.",
        "## Gazli",
        "1956-yilda Buxoro viloyatida ulkan Gazli gaz koni topildi. Uning zaxirasi 500 milliard kub metr edi. Gaz qazib olish 1960-yildagi 0,4 milliard kub metrdan 1975-yilda 33,7 milliardga yetdi. Gazning ko'p qismi quvur orqali Rossiyaga ketdi. Mahalliy qishloqlar esa gazsiz qoldi.",
        "## Oltin va uran",
        "1958-yilda Navoiy kon-metallurgiya kombinati va Navoiy shahri qurila boshladi. Qizilqumda dunyodagi eng yirik oltin konlaridan biri — Muruntov topildi. 1970–1980-yillarda respublika yiliga ellik tonnacha oltin berdi. Bu SSSR oltinining katta qismi edi.",
        "## Yopiq shaharlar",
        "Navoiy, Zarafshon va Uchquduq kabi shaharlar konlar yonida paydo bo'ldi. Ular bevosita Markazga hisob berardi. Ishchilar asosan boshqa respublikalardan keltirildi va navbatsiz uy oldi. Mahalliy yoshlar uchun esa u yerda yaxshi ish topish va uy olish qiyin edi.",
        "## Aholi tarkibi",
        "Ko'chib kelganlar hisobiga aholi yanada ko'p millatli bo'ldi. 1980-yillarda O'zbekistonda 127 millat va elat vakillari yashardi. Yirik sanoat korxonalarida o'zbek ishchilar kam edi. Bu adolatsizlik odamlarda norozilik uyg'otdi.",
    ],
    25: [
        "## Tabiatga bosim",
        "1960–1980-yillarda yangi yerlar ochildi, zavod va elektr stansiyalar ko'paydi. Tabiatni asrash haqida o'ylanmadi. Hokimiyat \"bizda ekologik muammo yo'q\" deb turib oldi. Olimlarga xavf haqida ochiq gapirishga ruxsat berilmadi.",
        "## Zaharlangan havo va suv",
        "Kimyo zavodlari Navoiy, Chirchiq va Farg'ona kabi aholisi ko'p shaharlarda qurildi. Olmaliq, Bekobod va Toshkentda ham havo iflos edi. Paxta dalalariga samolyotlardan zaharli moddalar sepildi. G'o'za bargini to'kish uchun ishlatilgan butifos ayniqsa xavfli edi. U 1981-yilda taqiqlandi, lekin ba'zi xo'jaliklar undan keyin ham foydalandi.",
        "## Orolning qurishi",
        "Amudaryo va Sirdaryo suvi cho'llarni sug'orishga olib ketildi. 1960-yillardan Orol dengiziga suv kam quyila boshladi. Dengiz sayozlashdi, suvi sho'rlandi, baliqlar qirildi. Keyinchalik dengiz bir necha bo'lakka ajraldi.",
        "## Orolbo'yi fojiasi",
        "Baliqchilik va ovchilik yo'q bo'ldi. Mo'ynoqliklarning ko'pi ishsiz qoldi, kemalar qumda qolib ketdi. Suv va havo ifloslangani uchun kamqonlik, sariq kasalligi va saraton ko'paydi. Chaqaloqlar o'limi ham oshdi.",
        "## Orolqum",
        "Dengizning qurigan tubida yangi cho'l — Orolqum paydo bo'ldi. Uning maydoni qirq ming kvadrat kilometrdan oshdi. Shamol u yerdan tuz va qumni yuzlab kilometrga uchiradi. Mustaqillikdan keyin mintaqa davlatlari muammoni birgalikda hal qilishga kirishdi. Qurigan tubga saksovul ekilmoqda.",
    ],
}

TOPICS = [
    topic(23, "O'zbekistonning siyosiy hayotidagi o'zgarishlar va sovetlarning partiyaga qaramligi", TEXT[23], [
        tf("Sharof Rashidov 1959–1983-yillarda respublikaga rahbarlik qilgan.", "T", "Umrining oxirigacha."),
        tf("Toshkent metrosi 1966-yilda ochilgan.", "F", "1977-yilda."),
        tf("Sovetlar partiyadan mustaqil ishlagan.", "F", "Partiya ruxsatisiz qaror qilolmagan."),
        tf("1977-yilda SSSRning yangi Konstitutsiyasi qabul qilingan.", "T", "7-oktabrda."),
        mcq("Sharof Rashidov qayerda tug'ilgan?", ["Jizzaxda", "Qo'qonda", "Toshkentda", "Buxoroda"], "1917-yilda."),
        mcq("1959–1970-yillarda Oliy Sovet Prezidiumi raisi kim edi?", ["Yodgor Nasriddinova", "Nazar Matchonov", "Inomjon Usmonxo'jayev", "Orif Alimov"], "Ayol davlat arbobi."),
        mcq("Nomenklatura nima?", ["Partiya tasdiqlaydigan lavozimlar tizimi", "Saylov turi", "Gazeta", "Soliq"], "Rahbarlar shunday tanlangan."),
        mcq("Konstitutsiyaning 6-moddasi nima haqida edi?", ["Partiyaning yetakchi roli", "Davlat tili", "Paxta rejasi", "Xususiy mulk"], "Bir partiyaviy tuzum asosi."),
    ], terms=[
        ("Nomenklatura", "partiya tasdiqlagan mas'ul lavozimlar ro'yxati"),
        ("Oliy Sovet", "sovet davridagi qonun chiqaruvchi organ"),
        ("Totalitar", "jamiyatni butunlay nazorat qiladigan tuzum"),
    ], dates=[
        ("1959-yil 15-mart", "Sharof Rashidov saylandi"),
        ("1966-yil 26-aprel", "Toshkent zilzilasi"),
        ("1977-yil noyabr", "Toshkent metrosi ochildi"),
    ], people=[
        ("Sharof Rashidov", "davlat arbobi va yozuvchi"),
        ("Yodgor Nasriddinova", "Oliy Sovet Prezidiumi raisi"),
        ("Leonid Brejnev", "SSSR rahbari, 1964–1982"),
    ]),

    topic(24, "Yoqilg'i va tog'-kon sanoati hamda aholi milliy tarkibidagi o'zgarishlar", TEXT[24], [
        tf("Gazli koni 1956-yilda topilgan.", "T", "Buxoro viloyatida."),
        tf("Oltin daromadining asosiy qismi O'zbekistonda qolgan.", "F", "Markazga ketgan."),
        tf("Navoiy shahri 1958-yilda qurila boshlagan.", "T", "Kombinat bilan birga."),
        tf("Yopiq shaharlarda asosan mahalliy yoshlar ishlagan.", "F", "Chetdan kelganlar ishlagan."),
        mcq("Muruntovda nima qazib olinadi?", ["Oltin", "Ko'mir", "Tuz", "Neft"], "Qizilqumda joylashgan."),
        mcq("1975-yilda qancha gaz qazib olindi?", ["33,7 mlrd m³", "0,4 mlrd m³", "500 mlrd m³", "5 mlrd m³"], "1960-yilda 0,4 mlrd edi."),
        mcq("1980-yillarda O'zbekistonda nechta millat yashagan?", ["127", "27", "62", "300"], "Sovet davri ma'lumoti."),
        mcq("Yopiq shahar kimga hisob berardi?", ["Markazga", "Viloyatga", "Tumanga", "Mahallaga"], "Maxfiy korxonalar sababli."),
    ], terms=[
        ("Yopiq shahar", "maxfiy korxonasi bor, kirish cheklangan shahar"),
        ("Strategik xomashyo", "mudofaa uchun muhim boylik"),
        ("Demografiya", "aholi soni va tarkibini o'rganuvchi fan"),
    ], dates=[
        ("1956-yil", "Gazli koni"),
        ("1958-yil sentabr", "Navoiy shahri"),
        ("1982-yil aprel", "Navoiy viloyati"),
    ]),

    topic(25, "O'zbekistonda ekologik vaziyatning og'irlashishi va Orol fojiasi", TEXT[25], [
        tf("Orolning qurishiga daryo suvlarining sug'orishga olinishi sabab bo'lgan.", "T", "Amudaryo va Sirdaryo suvi."),
        tf("Hokimiyat ekologik xavf haqida ochiq gapirgan.", "F", "Muammo yo'q deb kelgan."),
        tf("Butifos inson uchun zararsiz edi.", "F", "Juda zaharli."),
        tf("Orolqum dengiz qurigan joyda paydo bo'lgan.", "T", "Yangi cho'l."),
        mcq("Qaysi shahar baliqchilik markazi bo'lgan?", ["Mo'ynoq", "Guliston", "Navoiy", "Chirchiq"], "Orol bo'yida."),
        mcq("Orol dengiziga qaysi daryolar quyilgan?", ["Amudaryo va Sirdaryo", "Zarafshon va Chirchiq", "Volga va Ural", "Norin va Murg'ob"], "Ularning suvi kamaygan."),
        mcq("Butifos nima uchun ishlatilgan?", ["G'o'za bargini to'kish uchun", "Suvni tozalash uchun", "Yo'l qurish uchun", "Dori sifatida"], "Defoliatsiya."),
        mcq("Orol qachondan sayozlasha boshladi?", ["1960-yillardan", "1920-yillardan", "1990-yillardan", "1945-yildan"], "Yangi yerlar ochilgach."),
    ], terms=[
        ("Ekologiya", "tirik mavjudot va muhit munosabati haqidagi fan"),
        ("Defoliatsiya", "o'simlik bargini kimyoviy yo'l bilan to'kish"),
        ("Pestitsid", "zararkunandalarga qarshi zaharli modda"),
    ], dates=[
        ("1960-yillar", "Orol sayozlasha boshladi"),
        ("1981-yil", "butifos taqiqlandi"),
    ]),
]
