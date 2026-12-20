"""11-sinf «O'zbekiston tarixi» (2018) — 12–14-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Artur Taymazovning 2008 va 2012-yilgi oltin medallari keyinchalik doping sabab bekor qilingan (darslikda «bir necha karra chempion») — matnga kiritilmadi.
- Umid nihollari, Barkamol avlod va Universiada musobaqalari qaysi o'quvchilar uchunligi darslikdagidek berildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "6-bob. Mustaqillik yillarida ilm-fan va sportning rivojlanishi"

TEXT = {
    12: [
        "## Dastlabki qadamlar",
        "1992-yilda Oliy attestatsiya komissiyasi — OAK tuzildi. U ilmiy darajalar berilishini nazorat qiladi. Olimlar chet elga tajriba orttirishga yuborila boshladi. 1997-yilda Xorazm Ma'mun akademiyasi qayta tiklandi. 2000-yilda Sharqshunoslik institutining qo'lyozmalar fondi YuNESKO ro'yxatiga kiritildi.",
        "## Innovatsiya yarmarkalari",
        "2008-yildan Toshkentda innovatsion g'oyalar va texnologiyalar yarmarkasi o'tkaziladi. Sakkiz yilda to'rt mingdan ortiq ishlanma ko'rsatildi, uch mingdan ortiq shartnoma tuzildi. Olimlar kimyo, qishloq xo'jaligi, tibbiyot va seysmologiyada yutuqlarga erishdi. O'simlik moddalari haqidagi o'n jildlik ma'lumotnoma Londonda chop etildi.",
        "## Fan va ta'lim",
        "2012-yildan Fanlar akademiyasining bir necha instituti universitetlarga o'tkazildi. Maqsad fan bilan ta'limni yaqinlashtirish edi, ammo ilmiy salohiyat pasaydi. 2017-yilda to'qqizta ilmiy muassasa akademiya tarkibiga qaytarildi.",
        "## Yangi akademiklar",
        "2016-yil 30-dekabrda Shavkat Mirziyoyev yetakchi olimlar bilan uchrashdi. 1995-yildan beri akademiklar saylanmagan edi, 2017-yilga kelib ularning atigi 63 nafari qolgandi. 2017-yil 29-dekabrda 32 nafar yangi akademik tasdiqlandi.",
        "## Innovatsion rivojlanish vazirligi",
        "Bu vazirlik 2017-yilda tashkil etildi. U iqtisodiyot, qishloq xo'jaligi va ijtimoiy sohaga yangi texnologiyalarni olib kirish bilan shug'ullandi. O'sha davrda mamlakatda 400 ta ilmiy muassasa va 36 ming ilmiy xodim bor edi.",
    ],
    13: [
        "## Davlat qo'llovi",
        "\"Jismoniy tarbiya va sport to'g'risida\"gi qonun 1992-yilda qabul qilindi, 2015-yilda yangilandi. Ko'p shaharlarda zamonaviy sport majmualari qurildi. 2000-yildan maktab o'quvchilari uchun \"Umid nihollari\", kollej o'quvchilari uchun \"Barkamol avlod\", talabalar uchun \"Universiada\" musobaqalari o'tkaziladi.",
        "## Kurash",
        "O'zbek kurashi dunyoga tanildi. 1992-yilda Termiz va Shahrisabzda birinchi xalqaro musobaqa bo'ldi. 1998-yilda Toshkentda 28 davlat ishtirokida Xalqaro kurash assotsiatsiyasi tuzildi. 2003-yilda kurash Osiyo o'yinlari dasturiga kiritildi. Bu sport turi bugun ko'p davlatlarda rivojlangan.",
        "## Olimpiada",
        "Milliy Olimpiya qo'mitasi 1993-yilda xalqaro miqyosda to'la tan olindi. 1996-yilda Toshkentda Olimpiya shon-shuhrati muzeyi ochildi. 2016-yilgi Rio-de-Janeyro Olimpiadasida bokschilar yettita medal oldi. Hasanboy Do'stmatov, Shahobiddin Zoirov va Fazliddin G'oyibnazarov oltin medalga sazovor bo'ldi. Og'ir atletikachi Ruslan Nuriddinov ham chempion bo'ldi.",
        "## Futbol",
        "O'zbekiston terma jamoasi 1994-yilgi Osiyo o'yinlarida g'olib chiqdi. 2012-yilda 17 yoshgacha bo'lganlar, 2018-yilda Xitoyda 23 yoshgacha bo'lganlar jamoasi Osiyo chempioni bo'ldi.",
        "## Ravshan Ermatov",
        "Hakam Ravshan Ermatov besh marta Osiyoning eng yaxshi hakami deb topildi. U 2018-yilgacha jahon chempionatlarida 11 ta o'yinni boshqarib, rekord o'rnatgan. Unga \"O'zbekiston iftixori\" unvoni berilgan.",
    ],
    14: [
        "## Yoshlar tashkilotlari",
        "Mustaqillikning boshida Yoshlar ittifoqi tuzildi. 1996-yilda uning o'rniga \"Kamolot\" jamg'armasi paydo bo'ldi. 2001-yilda u \"Kamolot\" yoshlar ijtimoiy harakatiga aylandi. Harakat 14 yoshdan 28 yoshgacha bo'lgan yoshlarni ixtiyoriy birlashtirdi.",
        "## O'zbekiston yoshlar ittifoqi",
        "2017-yil 30-iyunda \"Kamolot\" tugatilib, O'zbekiston yoshlar ittifoqi tuzildi. Uning raisi bir vaqtda Prezidentning Davlat maslahatchisi ham bo'ldi. 30-iyun Yoshlar kuni deb belgilandi.",
        "## Qonunlar va imtiyozlar",
        "Yoshlarga oid davlat siyosati haqidagi birinchi qonun 1991-yil noyabrda chiqdi. 2016-yilda yangisi qabul qilindi. Unga ko'ra, 30 yoshgacha bo'lganlar yoshlar hisoblanadi. Ular aholining 60 foizidan ko'pini tashkil etadi. 1997-yilda iqtidorli yoshlarni chet elda o'qitish uchun \"Umid\" jamg'armasi ochildi. Harbiy xizmatni o'taganlarga oliygohga kirishda qo'shimcha ball berildi.",
        "## Mukofotlar",
        "1999-yilda iqtidorli qizlar uchun Zulfiya nomidagi davlat mukofoti ta'sis etildi. Yosh san'atkorlarga \"Nihol\" mukofoti beriladi. 2017-yilda jasur yoshlar uchun \"Mard o'g'lon\" mukofoti paydo bo'ldi.",
        "## Yangi maktablar",
        "2017-yilda harbiy litseylar \"Temurbeklar maktabi\" deb nomlandi. Axborot texnologiyalari chuqur o'qitiladigan al-Xorazmiy maktabi ochildi. U yerga o'quvchilar beshinchi sinfdan tanlov bilan olinadi. Shavkat Mirziyoyev BMTda yoshlar huquqlari haqidagi xalqaro konvensiyani ishlab chiqishni taklif qildi.",
    ],
}

TOPICS = [
    topic(12, "O'zbekistonda ilm-fan", TEXT[12], [
        tf("Xorazm Ma'mun akademiyasi 1997-yilda qayta tiklangan.", "T", "Fanlar akademiyasining mintaqaviy bo'limi sifatida."),
        tf("2017-yilda 63 nafar yangi akademik tasdiqlangan.", "F", "32 nafar; 63 nafar avvalgi akademiklardan qolgan edi."),
        tf("Innovatsion rivojlanish vazirligi 2017-yilda tuzilgan.", "T", "Yangi texnologiyalarni joriy qilish uchun."),
        tf("Innovatsiya yarmarkalari 1992-yildan o'tkaziladi.", "F", "2008-yildan."),
        mcq("OAK nima bilan shug'ullanadi?", ["Ilmiy darajalar berilishini nazorat qilish", "Maktab qurish", "Soliq yig'ish", "Musobaqa o'tkazish"], "Oliy attestatsiya komissiyasi."),
        mcq("Yangi akademiklar saylanmagan tanaffus necha yil davom etdi?", ["22 yil", "5 yil", "10 yil", "30 yil"], "1995-yildan 2017-yilgacha."),
        mcq("Qaysi fond 2000-yilda YuNESKO ro'yxatiga kirgan?", ["Sharqshunoslik instituti qo'lyozmalari", "Temuriylar muzeyi", "Navoiy teatri arxivi", "Olimpiya muzeyi"], "Dunyodagi boy xazinalardan biri."),
        mcq("2012-yildan ba'zi akademiya institutlari qayerga o'tkazildi?", ["Oliy ta'lim muassasalariga", "Vazirlik arxiviga", "Xorijiy filiallarga", "Viloyat hokimliklariga"], "2017-yilda ko'pi qaytarildi."),
    ], terms=[
        ("Innovatsiya", "amalda qo'llanadigan yangilik"),
        ("Akademik", "Fanlar akademiyasining haqiqiy a'zosi"),
        ("Integratsiya", "qismlarning birlashishi, yaqinlashishi"),
    ], dates=[
        ("1992-yil mart", "Oliy attestatsiya komissiyasi"),
        ("1997-yil", "Xorazm Ma'mun akademiyasi tiklandi"),
        ("2017-yil 29-dekabr", "32 nafar yangi akademik"),
    ], people=[
        ("Edvard Rtveladze", "tarixchi va arxeolog, akademik"),
        ("Ahmadali Asqarov", "arxeolog, akademik"),
    ]),

    topic(13, "Jismoniy tarbiya va sportning rivojlanishi", TEXT[13], [
        tf("Xalqaro kurash assotsiatsiyasi Toshkentda tuzilgan.", "T", "1998-yilda, 28 davlat ishtirokida."),
        tf("\"Umid nihollari\" musobaqasi talabalar uchun o'tkaziladi.", "F", "Maktab o'quvchilari uchun; talabalarga — \"Universiada\"."),
        tf("2016-yilgi Olimpiadada o'zbek bokschilari yettita medal olgan.", "T", "Uchtasi oltin."),
        tf("O'zbekiston 23 yoshgacha bo'lganlar jamoasi 1994-yilda Osiyo chempioni bo'lgan.", "F", "2018-yilda; 1994-yilda Osiyo o'yinlari yutilgan."),
        mcq("Ravshan Ermatov kim?", ["Futbol hakami", "Bokschi", "Kurashchi", "Shaxmatchi"], "Besh marta Osiyoning eng yaxshi hakami."),
        mcq("Kurash Osiyo o'yinlari dasturiga qachon kiritildi?", ["2003-yil", "1992-yil", "1998-yil", "2016-yil"], "Quvaytdagi assambleyada."),
        mcq("Rio Olimpiadasida og'ir atletika bo'yicha kim chempion bo'ldi?", ["Ruslan Nuriddinov", "Hasanboy Do'stmatov", "Shahobiddin Zoirov", "Bektemir Meliqo'ziyev"], "Olimpiada rekordini ham o'rnatgan."),
        mcq("Olimpiya shon-shuhrati muzeyi qachon ochildi?", ["1996-yil", "1993-yil", "2000-yil", "2018-yil"], "Toshkentda."),
    ], terms=[
        ("Universiada", "talabalar o'rtasidagi sport musobaqalari"),
        ("Assotsiatsiya", "tashkilotlar yoki shaxslar birlashmasi"),
        ("Terma jamoa", "mamlakatning eng yaxshi sportchilaridan tuzilgan jamoa"),
    ], dates=[
        ("1993-yil", "Milliy Olimpiya qo'mitasi to'la tan olindi"),
        ("1998-yil sentabr", "Xalqaro kurash assotsiatsiyasi"),
        ("2016-yil", "Rio-de-Janeyro Olimpiadasi"),
        ("2018-yil", "23 yoshgacha bo'lganlar Osiyo chempioni"),
    ], people=[
        ("Ravshan Ermatov", "xalqaro toifadagi futbol hakami"),
        ("Hasanboy Do'stmatov", "2016-yilgi Olimpiya chempioni, bokschi"),
        ("Ruslan Nuriddinov", "2016-yilgi Olimpiya chempioni, og'ir atletikachi"),
    ]),

    topic(14, "O'zbekistonda yoshlar siyosati", TEXT[14], [
        tf("O'zbekiston yoshlar ittifoqi 2017-yilda tuzilgan.", "T", "\"Kamolot\" o'rnida."),
        tf("2016-yilgi qonunga ko'ra 40 yoshgacha bo'lganlar yoshlar hisoblanadi.", "F", "30 yoshgacha."),
        tf("\"Umid\" jamg'armasi yoshlarni chet elda o'qitish uchun ochilgan.", "T", "1997-yilda."),
        tf("Zulfiya mukofoti iqtidorli yigitlarga beriladi.", "F", "Qizlarga."),
        mcq("Yoshlar kuni qachon nishonlanadi?", ["30-iyun", "1-sentabr", "14-yanvar", "8-mart"], "Yoshlar ittifoqi tuzilgan kun."),
        mcq("Al-Xorazmiy maktabida nima chuqur o'qitiladi?", ["Axborot texnologiyalari", "Harbiy ish", "Musiqa", "Diniy fanlar"], "2017-yilda ochilgan."),
        mcq("Harbiy litseylar 2017-yilda qanday nomlandi?", ["Temurbeklar maktabi", "Ijod maktabi", "Prezident maktabi", "Kamolot maktabi"], "Iyul oyidagi farmon."),
        mcq("\"Kamolot\" harakati qachon tuzildi?", ["2001-yil", "1991-yil", "2008-yil", "2017-yil"], "Undan oldin jamg'arma edi."),
    ], terms=[
        ("Yoshlar siyosati", "davlatning yoshlarga sharoit yaratishga qaratilgan ishlari"),
        ("Konvensiya", "biror masala bo'yicha xalqaro shartnoma"),
        ("Jamg'arma", "ma'lum maqsad uchun mablag' to'playdigan tashkilot"),
    ], dates=[
        ("1996-yil", "\"Kamolot\" jamg'armasi"),
        ("1999-yil", "Zulfiya nomidagi davlat mukofoti"),
        ("2016-yil", "yoshlar siyosati haqidagi yangi qonun"),
        ("2017-yil 30-iyun", "O'zbekiston yoshlar ittifoqi"),
    ]),
]
