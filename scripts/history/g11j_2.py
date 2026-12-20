"""11-sinf «Jahon tarixi» (2025) — 4–7-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Rossiyada narxlar 1992-yil 2-yanvardan erkin qo'yilgan (darslikda 1-yanvar).
- Checheniston urushlari: 1994–1996 va 1999-yildan (darslikda 1996–2000).
- Kravchuk 1991-yil 1-dekabrda saylangan (darslikda mart); Dodon 2016-yil noyabrda saylangan (darslikda 2017).
- Ilhom Aliyev 2003-yil oktabrda, otasi hayotligida saylangan (darslikda vafotidan so'ng).
- Qirg'izistondagi 2010-yil voqealari «Atirgullar inqilobi» emas (u — Gruziya, 2003).
- Tojikistondagi urush qurbonlari soni turlicha baholanadi (darslikda 150 ming).
"""
from helpers import mcq, tf, topic

CHAPTER = "2-bob. Mustaqil Davlatlar Hamdo'stligi mamlakatlari"

TEXT = {
    4: [
        "## Og'ir islohotlar",
        "1992-yil yanvarda Rossiyada narxlar erkin qo'yib yuborildi. Bu keskin islohot \"shok terapiyasi\" deb ataldi. Narxlar juda tez oshdi, ishlab chiqarish qisqardi. Korxonalar xususiylashtirildi, lekin ko'pchilik aholi kambag'allashdi. 1998-yilda mamlakat moliyaviy inqirozga uchradi.",
        "## Siyosiy kurash",
        "1993-yilda prezident Boris Yelsin bilan Oliy Sovet o'rtasida keskin ziddiyat chiqdi. Parlament binosi tankdan o'qqa tutildi. Dekabrda yangi Konstitutsiya qabul qilindi. Federatsiya Kengashi va Davlat Dumasidan iborat yangi parlament saylandi.",
        "## Milliy masala",
        "Rossiyada ko'p millat yashaydi. Tatariston 1994-yilda markaz bilan vakolatlarni bo'lishish haqida shartnoma imzoladi. Checheniston esa mustaqillik talab qildi. U yerda 1994–1996-yillarda va 1999-yildan boshlab ikki urush bo'ldi. O'n minglab odam halok bo'ldi.",
        "## Vladimir Putin davri",
        "1999-yil dekabrda Yelsin iste'foga chiqdi. 2000-yilda Vladimir Putin prezident etib saylandi. U markaziy hokimiyatni kuchaytirdi. 2008-yil avgustda Rossiya va Gruziya o'rtasida besh kunlik urush bo'ldi.",
        "## Ukraina bilan urush",
        "2014-yilda Rossiya Qrimni o'ziga qo'shib oldi. Jahondagi ko'pchilik davlat buni tan olmadi. 2022-yil 24-fevralda Rossiya Ukrainaga qo'shin kiritdi va keng ko'lamli urush boshlandi. G'arb davlatlari Rossiyaga qarshi sanksiyalar e'lon qildi. BMTdagi ko'pchilik davlat Ukrainaning hududiy yaxlitligini yoqladi.",
    ],
    5: [
        "## Ukraina mustaqilligi",
        "Ukraina 1991-yil 24-avgustda mustaqilligini e'lon qildi. 1-dekabrda xalq uni referendumda yoqladi, Leonid Kravchuk birinchi prezident bo'ldi. 1996-yilda Konstitutsiya qabul qilindi va grivna muomalaga kiritildi. Iqtisodiy ahvol uzoq vaqt og'ir bo'lib qoldi.",
        "## Siyosiy inqirozlar",
        "2004-yilgi saylov natijasiga norozilik \"To'q sariq inqilob\"ga aylandi, Viktor Yushchenko prezident bo'ldi. 2010-yilda Viktor Yanukovich saylandi. U 2013-yilda Yevropa Ittifoqi bilan bitimni imzolamadi. Kiyevda \"Yevromaydon\" namoyishlari boshlandi, Yanukovich mamlakatdan ketdi.",
        "## Urush",
        "2014-yilda Rossiya Qrimni qo'shib oldi, Donetsk va Luganskda janglar boshlandi. Minsk kelishuvlari tinchlik keltirmadi. 2019-yilda Vladimir Zelenskiy prezident etib saylandi. 2022-yil fevralda keng ko'lamli urush boshlandi. Millionlab odamlar uyini tashlab ketdi.",
        "## Belarus",
        "1994-yilda Konstitutsiya qabul qilindi va Aleksandr Lukashenko prezident bo'ldi. O'shandan beri u hokimiyatda. Belarus Rossiya bilan Ittifoq davlati tuzish haqida shartnoma imzolagan. Mamlakatda mashinasozlik va qishloq xo'jaligi rivojlangan.",
        "## Moldova",
        "Moldova 1991-yil 27-avgustda mustaqil bo'ldi. Dnestrbo'yida rusiyzabon aholi alohida respublika e'lon qildi va 1992-yilda urush bo'ldi. Iqtisodiyot asosan qishloq xo'jaligiga tayanadi. 2020-yilda saylangan Mayya Sandu mamlakatni Yevropa Ittifoqiga yaqinlashtirish siyosatini olib bormoqda.",
    ],
    6: [
        "## Ozarbayjon",
        "Ozarbayjon 1991-yil 18-oktabrda mustaqilligini tikladi. Mamlakat neft va gazga boy. 1992-yilda Abulfayz Elchibey, 1993-yilda Haydar Aliyev prezident bo'ldi. Aliyev mamlakatda barqarorlik o'rnatdi. 2003-yilda uning o'g'li Ilhom Aliyev prezident etib saylandi.",
        "## Tog'li Qorabog'",
        "Tog'li Qorabog' Ozarbayjon hududida, lekin aholisining ko'pi armanlar edi. Ular Armanistonga qo'shilishni talab qildi. Birinchi urush 1994-yilda o't ochishni to'xtatish bilan tugadi. 2020-yildagi ikkinchi urushda Ozarbayjon yerlarining katta qismini qaytardi. 2023-yilda butun Qorabog' ustidan nazoratni tikladi.",
        "## Gruziya",
        "1991-yil 9-aprelda Gruziya mustaqilligi tiklandi. Birinchi prezident Zviad Gamsaxurdiya tezda ag'darildi, uning o'rniga Eduard Shevardnadze keldi. 2003-yildagi \"Atirgullar inqilobi\"dan keyin Mixail Saakashvili prezident bo'ldi. U poraxo'rlikka qarshi kurashdi va davlat xizmatlarini yangiladi.",
        "## 2008-yilgi urush",
        "2008-yil avgustda Janubiy Osetiya sababli Gruziya va Rossiya o'rtasida urush bo'ldi. Rossiya Abxaziya va Janubiy Osetiyani mustaqil deb tan oldi. 2012-yildan \"Gruziya orzusi\" partiyasi hokimiyatda.",
        "## Armaniston",
        "1991-yil 21-sentabrdagi referendumda Armaniston mustaqillikni tanladi. Levon Ter-Petrosyan birinchi prezident bo'ldi. Ozarbayjon va Turkiya bilan chegaralar yopiq bo'lgani uchun mamlakat uzoq vaqt Rossiyaga tayandi. 2018-yildagi \"Baxmal inqilob\" natijasida Nikol Pashinyan bosh vazir bo'ldi. Keyinroq u G'arb bilan yaqinlasha boshladi.",
    ],
    7: [
        "## Qozog'iston",
        "Qozog'iston 1991-yil 16-dekabrda mustaqil bo'ldi. Nursulton Nazarboyev birinchi prezident etib saylandi. 1993-yilda tenge joriy qilindi. Poytaxt Olmaotadan Oqmolaga ko'chirildi, 1998-yilda shahar Ostona deb ataldi. Iqtisodiyot neft, gaz va metallga tayandi. 2019-yilda Qosim-Jomart To'qayev prezident bo'ldi. 2022-yil yanvardagi tartibsizliklardan keyin siyosiy islohotlar boshlandi.",
        "## Turkmaniston",
        "1991-yil oktabrda referendumda aholi mustaqillikni yoqladi. Saparmurod Niyozov 2006-yilgacha hukm surdi. Undan keyin Gurbanguli Berdimuhamedov, 2022-yilda uning o'g'li Serdar Berdimuhamedov prezident bo'ldi. Mamlakatning asosiy boyligi — tabiiy gaz.",
        "## Tojikiston",
        "Tojikiston 1991-yil 9-sentabrda mustaqilligini e'lon qildi. 1992–1997-yillarda fuqarolar urushi bo'ldi, o'n minglab odam qurbon bo'ldi. 1994-yilda Emomali Rahmon prezident etib saylandi. Tog' daryolarida yirik gidroelektr stansiyalar qurilmoqda.",
        "## Qirg'iziston",
        "Qirg'iziston 1991-yil 31-avgustda mustaqil bo'ldi. Asqar Akayev 2005-yilda \"Lolalar inqilobi\" paytida, Kurmanbek Bakiyev 2010-yilda xalq noroziligi tufayli hokimiyatdan ketdi. 2021-yilda Sadir Japarov prezident etib saylandi. Qumtor oltin koni davlat ixtiyoriga qaytarildi.",
        "## Mintaqa va O'zbekiston",
        "O'zbekiston uchun Markaziy Osiyo tashqi siyosatning asosiy yo'nalishidir. 2017-yildan chegaralar ochildi, savdo o'sdi. 2018-yilda BMT mintaqada tinchlik va barqaror taraqqiyot haqida maxsus rezolyutsiya qabul qildi. 2021-yilda Orolbo'yi ekologik innovatsiyalar hududi deb e'lon qilindi.",
    ],
}

TOPICS = [
    topic(4, "Rossiya Federatsiyasi", TEXT[4], [
        tf("\"Shok terapiyasi\" — keskin iqtisodiy islohotlar.", "T", "Narxlar birdan erkin qo'yilgan."),
        tf("Rossiya Konstitutsiyasi 2000-yilda qabul qilingan.", "F", "1993-yil dekabrda."),
        tf("Vladimir Putin birinchi marta 2000-yilda prezident etib saylangan.", "T", "Yelsin iste'fosidan keyin."),
        tf("Qrimning Rossiyaga qo'shilishini hamma davlatlar tan olgan.", "F", "Ko'pchilik tan olmagan."),
        mcq("Rossiyaning birinchi prezidenti kim?", ["Boris Yelsin", "Vladimir Putin", "Mixail Gorbachyov", "Mintimer Shaymiyev"], "1991–1999-yillar."),
        mcq("Besh kunlik urush qaysi davlat bilan bo'ldi?", ["Gruziya", "Ukraina", "Moldova", "Ozarbayjon"], "2008-yil avgust."),
        mcq("Davlat Dumasi nima?", ["Parlament palatasi", "Banklar ittifoqi", "Harbiy vazirlik", "Siyosiy partiya"], "Quyi palata."),
        mcq("Ukrainaga qarshi keng ko'lamli urush qachon boshlandi?", ["2022-yil 24-fevral", "2014-yil 16-mart", "2008-yil 8-avgust", "2019-yil aprel"], "Sanksiyalar e'lon qilingan."),
    ], terms=[
        ("Shok terapiyasi", "bozor iqtisodiyotiga birdaniga o'tish siyosati"),
        ("Inflyatsiya", "pulning qadrsizlanishi va narxlarning oshishi"),
        ("Sanksiya", "davlatga qarshi iqtisodiy yoki siyosiy chora"),
    ], dates=[
        ("1993-yil", "yangi Konstitutsiya"),
        ("2000-yil", "Putin prezident etib saylandi"),
        ("2014-yil", "Qrim qo'shib olindi"),
        ("2022-yil 24-fevral", "Ukrainaga qarshi keng ko'lamli urush"),
    ], people=[
        ("Boris Yelsin", "Rossiyaning birinchi prezidenti"),
        ("Vladimir Putin", "Rossiya prezidenti"),
    ]),

    topic(5, "Ukraina, Belarus va Moldova respublikalari", TEXT[5], [
        tf("Ukraina 1991-yil 24-avgustda mustaqilligini e'lon qilgan.", "T", "Referendum uni tasdiqlagan."),
        tf("Grivna — Belarus valyutasi.", "F", "Ukraina valyutasi."),
        tf("Aleksandr Lukashenko 1994-yildan prezident.", "T", "Belarusda."),
        tf("Moldova iqtisodiyoti asosan neftga tayanadi.", "F", "Qishloq xo'jaligiga."),
        mcq("\"Yevromaydon\" namoyishlari nimadan boshlandi?", ["Yevropa Ittifoqi bilan bitim imzolanmaganidan", "Narxlar pasayganidan", "Sport o'yinidan", "Yangi valyutadan"], "2013-yil, Kiyev."),
        mcq("2019-yilda Ukraina prezidenti kim bo'ldi?", ["Vladimir Zelenskiy", "Pyotr Poroshenko", "Viktor Yushchenko", "Leonid Kravchuk"], "Saylov aprelda o'tgan."),
        mcq("Dnestrbo'yi qaysi davlat bilan bog'liq muammo?", ["Moldova", "Belarus", "Gruziya", "Latviya"], "1992-yilda urush bo'lgan."),
        mcq("Mayya Sandu qaysi siyosat tarafdori?", ["Yevropa Ittifoqiga yaqinlashish", "SSSRni tiklash", "Yopiq iqtisod", "Harbiy boshqaruv"], "Moldova prezidenti."),
    ], terms=[
        ("Grivna", "Ukraina milliy valyutasi"),
        ("Yevromaydon", "2013–2014-yillardagi Kiyev namoyishlari"),
        ("Korrupsiya", "mansabni shaxsiy manfaat uchun suiiste'mol qilish"),
    ], dates=[
        ("1991-yil 24-avgust", "Ukraina mustaqilligi"),
        ("1994-yil", "Belarus Konstitutsiyasi"),
        ("2014-yil", "Minsk kelishuvi"),
    ], people=[
        ("Leonid Kravchuk", "Ukrainaning birinchi prezidenti"),
        ("Vladimir Zelenskiy", "Ukraina prezidenti"),
        ("Aleksandr Lukashenko", "Belarus prezidenti"),
    ]),

    topic(6, "Kavkazorti davlatlari", TEXT[6], [
        tf("2023-yilda Ozarbayjon butun Qorabog' ustidan nazoratni tiklagan.", "T", "2020-yilgi urushdan keyin."),
        tf("\"Atirgullar inqilobi\" Armanistonda bo'lgan.", "F", "Gruziyada, 2003-yilda."),
        tf("Nikol Pashinyan 2018-yilda bosh vazir bo'lgan.", "T", "\"Baxmal inqilob\"dan keyin."),
        tf("Rossiya Abxaziyani Gruziya qismi deb tan oladi.", "F", "2008-yilda mustaqil deb tan olgan."),
        mcq("Ozarbayjonning asosiy boyligi nima?", ["Neft va gaz", "Olmos", "Paxta", "Baliq"], "Kaspiy dengizi bo'yida."),
        mcq("Gruziyaning birinchi prezidenti kim?", ["Zviad Gamsaxurdiya", "Eduard Shevardnadze", "Mixail Saakashvili", "Salome Zurabishvili"], "1991-yilda saylangan."),
        mcq("Birinchi Qorabog' urushi qachon to'xtadi?", ["1994-yil", "1991-yil", "2003-yil", "2020-yil"], "O't ochishni to'xtatish kelishuvi."),
        mcq("1993-yilda Ozarbayjon prezidenti kim bo'ldi?", ["Haydar Aliyev", "Ilhom Aliyev", "Abulfayz Elchibey", "Ayaz Mutalibov"], "O'n yil rahbarlik qilgan."),
    ], terms=[
        ("Kavkazorti", "Ozarbayjon, Gruziya va Armaniston joylashgan hudud"),
        ("Muxolifat", "hukumat siyosatiga qarshi kuchlar"),
        ("Suverenitet", "davlatning o'z hududidagi to'liq hokimiyati"),
    ], dates=[
        ("1991-yil 9-aprel", "Gruziya mustaqilligi"),
        ("2003-yil", "\"Atirgullar inqilobi\""),
        ("2020-yil", "ikkinchi Qorabog' urushi"),
    ], people=[
        ("Haydar Aliyev", "Ozarbayjon prezidenti, 1993–2003"),
        ("Mixail Saakashvili", "Gruziya prezidenti"),
        ("Nikol Pashinyan", "Armaniston bosh vaziri"),
    ]),

    topic(7, "Markaziy Osiyo davlatlari", TEXT[7], [
        tf("Qozog'iston valyutasi — tenge.", "T", "1993-yilda joriy qilingan."),
        tf("Tojikistonda fuqarolar urushi 2005-yilda boshlangan.", "F", "1992–1997-yillarda bo'lgan."),
        tf("Turkmanistonning asosiy boyligi tabiiy gaz.", "T", "Eksportning asosini tashkil qiladi."),
        tf("\"Lolalar inqilobi\" Turkmanistonda bo'lgan.", "F", "Qirg'izistonda, 2005-yilda."),
        mcq("Qozog'istonning birinchi prezidenti kim?", ["Nursulton Nazarboyev", "Qosim-Jomart To'qayev", "Asqar Akayev", "Saparmurod Niyozov"], "1991–2019-yillar."),
        mcq("2021-yilda Qirg'iziston prezidenti kim bo'ldi?", ["Sadir Japarov", "Almazbek Atambayev", "Roza Otunbayeva", "Kurmanbek Bakiyev"], "Vakolatlari referendumda kengaygan."),
        mcq("Qumtor nima?", ["Oltin koni", "Suv ombori", "Poytaxt", "Milliy taom"], "Qirg'izistonda."),
        mcq("Tojikiston iqtisodida nima katta imkoniyat beradi?", ["Gidroenergetika", "Dengiz porti", "Neft", "Atom energiyasi"], "Tog' daryolari ko'p."),
    ], terms=[
        ("Gidroenergetika", "suv kuchidan elektr olish"),
        ("Mehnat migranti", "ishlash uchun boshqa davlatga borgan odam"),
        ("Referendum", "umumxalq ovoz berishi"),
    ], dates=[
        ("1991-yil 16-dekabr", "Qozog'iston mustaqilligi"),
        ("1992–1997-yillar", "Tojikistonda fuqarolar urushi"),
        ("2005-yil", "\"Lolalar inqilobi\""),
    ], people=[
        ("Nursulton Nazarboyev", "Qozog'istonning birinchi prezidenti"),
        ("Emomali Rahmon", "Tojikiston prezidenti"),
        ("Serdar Berdimuhamedov", "Turkmaniston prezidenti"),
    ]),
]
