"""11-sinf «O'zbekiston tarixi» (2018) — 15–16-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Sharof Rashidov nomidagi tuman, haykallar va markazlar haqidagi ma'lumotlar 2018-yilgi holat bo'yicha.
"""
from helpers import mcq, tf, topic

CHAPTER = "7-bob. Mustaqillik yillarida ma'naviy va madaniy taraqqiyot"

TEXT = {
    15: [
        "## Buyuk ajdodlar xotirasi",
        "1991-yilda Alisher Navoiyning 550 yilligi, 1994-yilda Mirzo Ulug'bekning 600 yilligi nishonlandi. 1996-yil Amir Temur yili deb e'lon qilindi: uning 660 yilligi Parijda ham o'tkazildi. Toshkent, Samarqand va Shahrisabzda Amir Temur haykallari o'rnatildi, Toshkentda Temuriylar tarixi davlat muzeyi ochildi.",
        "## Alloma va shaharlar yubileylari",
        "Imom Buxoriy, Imom Termiziy, Bahouddin Naqshband, Ahmad al-Farg'oniy kabi allomalar yubileylari keng nishonlandi. 1997-yilda Buxoro va Xivaning 2500, 2007-yilda Samarqandning 2750, 2009-yilda Toshkentning 2200 yilligi bo'ldi.",
        "## Yaqin o'tmish",
        "Sharof Rashidovning nomi oqlandi, 2017-yilda Jizzaxda uning 100 yilligi nishonlandi. Islom Karimov uchun Samarqandda yodgorlik majmuasi qurildi, Toshkent va Qarshida haykal qo'yildi. Erkin Vohidov, Abdulla Oripov va Muhammad Yusuf nomidagi ijod maktablari ochildi.",
        "## Qadriyatlar",
        "1991-yildan 21-mart — Navro'z umumxalq bayrami bo'ldi. 1992-yildan Ramazon va Qurbon hayitlari dam olish kuni qilindi. Haj ziyoratiga yo'l ochildi. Qur'oni Karim o'zbek tiliga tarjima qilinib, chop etildi. 2016-yilda o'zbek palovi YuNESKO ro'yxatiga kiritildi.",
        "## Xotira kunlari",
        "9-may — Xotira va qadrlash kuni, 31-avgust — Qatag'on qurbonlarini yod etish kuni. 1994-yilda tashkil etilgan \"Ma'naviyat va ma'rifat\" markazi targ'ibot ishlarini olib boradi.",
    ],
    16: [
        "## Teatr",
        "Viloyatlarda yangi qo'g'irchoq teatrlari ochildi. 2001-yilda O'zbek davlat akademik drama teatriga \"Milliy teatr\" maqomi berildi. 2015-yilda Alisher Navoiy nomidagi katta teatr ta'mirdan keyin qayta ochildi. 2018-yilda Mudofaa vazirligi qoshida \"Turon\" teatr-studiyasi tuzildi. Mamlakatda o'sha paytda 37 ta teatr ishlardi.",
        "## Musiqa va raqs",
        "1996-yildan \"O'zbekiston — Vatanim manim\" qo'shiq tanlovi o'tkaziladi. 1997-yildan har ikki yilda Samarqandda \"Sharq taronalari\" festivali bo'ladi. Birinchisida 31 mamlakat, 2015-yilda 66 mamlakat qatnashdi. 2018-yildan Shahrisabzda maqom san'ati festivali boshlandi. Shashmaqom, Katta ashula va Askiya YuNESKO ro'yxatiga kirgan.",
        "## Tasviriy san'at va kino",
        "1997-yilda Badiiy akademiya ochildi. Hunarmandlar soliqdan ozod qilindi, \"Xalq ustasi\" unvoni ta'sis etildi. 2004-yilda \"O'zbekkino\" milliy agentligi tuzildi.",
        "## Adabiyot",
        "Yozuvchilar Amir Temur, Ulug'bek va Bobur obrazini yangicha yoritdi. Said Ahmad, Abdulla Oripov va Erkin Vohidov O'zbekiston Qahramoni bo'ldi. 2010-yilda \"Ijod\" fondi tuzildi, yosh ijodkorlarning ilk kitoblari davlat hisobidan chiqarildi. 2017-yilda \"Yosh kitobxon\" tanlovi boshlandi.",
        "## Muzeylar",
        "1990-yillar boshida 73 ta muzey bor edi, 2017-yilda ularning soni 450 ga yaqinlashdi. 2002-yilda Toshkentda Qatag'on qurbonlari xotirasi, Termizda Arxeologiya muzeyi ochildi. \"Moziydan sado\" jurnali uch tilda chiqadi.",
    ],
}

TOPICS = [
    topic(15, "Ma'naviy va tarixiy merosning tiklanishi", TEXT[15], [
        tf("1996-yil Amir Temur yili deb e'lon qilingan.", "T", "660 yilligi munosabati bilan."),
        tf("Mirzo Ulug'bekning 600 yilligi 1991-yilda nishonlangan.", "F", "1994-yilda; 1991-yilda Navoiy yubileyi bo'lgan."),
        tf("O'zbek palovi YuNESKO ro'yxatiga kiritilgan.", "T", "2016-yilda."),
        tf("Toshkentning 2750 yilligi nishonlangan.", "F", "2200 yilligi; 2750 — Samarqand."),
        mcq("Qatag'on qurbonlarini yod etish kuni qachon?", ["31-avgust", "9-may", "21-mart", "2-sentabr"], "2001-yildan nishonlanadi."),
        mcq("Navro'z qaysi yildan umumxalq bayrami bo'ldi?", ["1991-yil", "1996-yil", "2001-yil", "2009-yil"], "21-mart."),
        mcq("Sharof Rashidovning 100 yilligi qaysi shaharda nishonlandi?", ["Jizzax", "Samarqand", "Qarshi", "Namangan"], "2017-yil noyabr."),
        mcq("Temuriylar tarixi davlat muzeyi qaysi shaharda?", ["Toshkent", "Samarqand", "Shahrisabz", "Buxoro"], "1996-yilda ochilgan."),
    ], terms=[
        ("Tarixiy xotira", "xalqning o'z o'tmishi haqidagi bilimi va hurmati"),
        ("Qadriyat", "xalq e'zozlaydigan urf-odat, meros va tushunchalar"),
        ("Qatag'on", "begunoh odamlarni ommaviy jazolash"),
    ], dates=[
        ("1991-yil", "Alisher Navoiyning 550 yilligi"),
        ("1994-yil", "Mirzo Ulug'bekning 600 yilligi"),
        ("1996-yil", "Amir Temur yili"),
        ("2017-yil", "Sharof Rashidovning 100 yilligi"),
    ], people=[
        ("Sharof Rashidov", "davlat arbobi va yozuvchi"),
        ("Amir Temur", "buyuk davlat arbobi va sarkarda"),
        ("Imom Buxoriy", "mashhur hadis olimi"),
    ]),

    topic(16, "Madaniyat va san'at", TEXT[16], [
        tf("\"Sharq taronalari\" festivali Samarqandda o'tkaziladi.", "T", "Har ikki yilda bir marta."),
        tf("\"Turon\" teatr-studiyasi Madaniyat vazirligi qoshida tuzilgan.", "F", "Mudofaa vazirligi qoshida."),
        tf("Badiiy akademiya 1997-yilda ochilgan.", "T", "O'zbekistonda birinchi marta."),
        tf("Mustaqillik yillarida muzeylar soni kamaygan.", "F", "73 tadan 450 taga yaqinlashgan."),
        mcq("\"Milliy teatr\" maqomi 2001-yilda qaysi teatrga berildi?", ["O'zbek davlat akademik drama teatri", "Ilhom teatri", "Yoshlar teatri", "\"Eski masjid\" teatri"], "2014-yilda 100 yilligi nishonlangan."),
        mcq("\"O'zbekkino\" milliy agentligi qachon tuzildi?", ["2004-yil", "1991-yil", "1997-yil", "2017-yil"], "Kino san'atini rivojlantirish uchun."),
        mcq("Maqom san'ati festivali qaysi shaharda o'tkaziladi?", ["Shahrisabz", "Jizzax", "Nukus", "Farg'ona"], "2018-yildan."),
        mcq("\"Moziydan sado\" nima?", ["Muzeyshunoslik jurnali", "Teatr", "Qo'shiq tanlovi", "Kinofilm"], "O'zbek, rus va ingliz tillarida chiqadi."),
    ], terms=[
        ("Nomoddiy madaniy meros", "qo'shiq, raqs, urf-odat kabi ko'zga ko'rinmas boylik"),
        ("Festival", "san'at yutuqlari ko'rsatiladigan bayram, tanlov"),
        ("Maqom", "sharq mumtoz musiqasining yirik turkumi"),
    ], dates=[
        ("1997-yil", "birinchi \"Sharq taronalari\" festivali"),
        ("2001-yil", "\"Milliy teatr\" maqomi"),
        ("2015-yil", "Navoiy teatri qayta ochildi"),
    ], people=[
        ("Erkin Vohidov", "shoir, O'zbekiston Qahramoni"),
        ("Said Ahmad", "yozuvchi, O'zbekiston Qahramoni"),
        ("Muhammad Yusuf", "O'zbekiston xalq shoiri"),
    ]),
]
