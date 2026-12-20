"""11-sinf «O'zbekiston tarixi» (2025, A. Zamonov, O. Abdimo'minov, I. Bobojonov) — 1–5-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Senat tarkibi 2024-yildan 65 nafar (darslikdagi jadvalda o'quvchi to'ldirishi uchun bo'sh qoldirilgan).
- 2005-yilgi saylovdan keyin quyi palatada 120 deputat bo'lgan, 150 nafar keyinroq (darslik jadvalida 2005-yildan 150) — matnga kiritilmadi.
"""
from helpers import mcq, tf, topic

CHAPTER = "1-bob. Milliy davlatchilikning tiklanishi"

TEXT = {
    1: [
        "## Mustaqillik deklaratsiyasi",
        "1980-yillar oxirida O'zbekistonda mustaqillikka intilish kuchaydi. 1990-yil 20-iyunda Oliy Sovet Mustaqillik deklaratsiyasini qabul qildi. Bu hali to'liq mustaqillik emas edi, ammo unga qo'yilgan ilk muhim qadam bo'ldi. Shu kuni yangi Konstitutsiyani tayyorlash uchun 64 kishilik komissiya ham tuzildi.",
        "## 31-avgust",
        "1991-yil 31-avgustda Oliy Kengash sessiyasida Islom Karimov davlat mustaqilligini e'lon qildi. Deputatlar 17 moddadan iborat \"Davlat mustaqilligi asoslari to'g'risida\"gi qonunni qabul qildi. Bu hujjat Konstitutsiya qabul qilinguncha uning vazifasini bajardi. 1-sentabr Mustaqillik kuni deb belgilandi.",
        "## Konstitutsiya va davlat ramzlari",
        "1991-yil 18-noyabrda davlat bayrog'i, 1992-yil 2-iyulda gerb, 10-dekabrda madhiya tasdiqlandi. Madhiya so'zini Abdulla Oripov, musiqasini Mutal Burhonov yozdi. Konstitutsiya umumxalq muhokamasidan so'ng 1992-yil 8-dekabrda qabul qilindi.",
        "## Prezidentlik instituti",
        "Prezident lavozimi O'zbekistonda ittifoqdosh respublikalar orasida birinchi bo'lib, 1990-yil 24-martda joriy qilindi. Bu lavozimga Islom Karimov saylandi. 1991-yil 29-dekabrda u umumxalq saylovida g'olib chiqdi. Keyin 2000, 2007 va 2015-yillarda qayta saylandi.",
        "## 2016-yildan keyin",
        "2016-yil 2-sentabrda Islom Karimov vafot etdi va Samarqandga dafn qilindi. Prezident vazifasini vaqtincha Bosh vazir Shavkat Mirziyoyev bajardi. 4-dekabrdagi saylovda u 88,61 foiz ovoz bilan Prezident bo'ldi.",
    ],
    2: [
        "## Boshqaruv shakllari",
        "Dunyoda prezidentlik, parlament va aralash respublikalar bor. AQSHda asosiy rahbar prezident, Germaniyada esa hukumatni parlament shakllantiradi. O'zbekiston mustaqillikning boshida kuchli prezidentlik boshqaruvini tanladi.",
        "## Ijro hokimiyati",
        "1990-yilda Ministrlar Soveti o'rniga Vazirlar Mahkamasi tuzildi, unga Prezidentning o'zi rahbarlik qildi. Vitse-prezident lavozimini Shukrullo Mirsaidov egalladi. 1992-yilda bu lavozim Bosh vazir lavozimi bilan almashtirildi. Birinchi Bosh vazir Abdulhoshim Mutalov bo'ldi. Keyin Prezident hukumat raisi bo'lmay qoldi.",
        "## Parlament",
        "Dastlab qonunlarni 500 deputatli Oliy Kengash, 1995-yildan 250 deputatli Oliy Majlis qabul qildi. 2002-yilgi referendumdan keyin parlament ikki palatali bo'ldi. Quyi palata — Qonunchilik palatasini xalq saylaydi. Yuqori palata — Senat hududlar manfaatini ifodalaydi. 2011-yildan Bosh vazir nomzodini saylovda eng ko'p o'rin olgan partiya ko'rsatadigan bo'ldi.",
        "## Sud tizimi",
        "Hokimiyat uch tarmoqqa bo'lingan: qonun chiqaruvchi, ijro etuvchi va sud. 2017-yilda Oliy sud va Oliy xo'jalik sudi birlashtirildi. Sud ishini ko'rish bosqichlari kamaytirildi. Sudyalar oliy kengashi va ma'muriy sudlar tuzildi. Ayrim sanksiyalarni berish huquqi prokurordan sudga o'tdi.",
        "## Inson huquqlari",
        "Qiynoq uchun javobgarlik kuchaytirildi. Ushlangan shaxsga so'roqdan oldin advokat bilan yolg'iz uchrashish huquqi berildi. Nizolarni tinch hal qiladigan mediatsiya joriy etildi.",
    ],
    3: [
        "## Fuqarolik jamiyati nima",
        "Fuqarolik jamiyatida odamlar partiya, mahalla, matbuot va jamoat tashkilotlari orqali davlat ishiga ta'sir o'tkazadi. Davlatga qaram bo'lmagan va foyda ko'zlamaydigan tashkilotlar nodavlat notijorat tashkilotlari, qisqacha NNT deyiladi. Ular jamiyat va davlat o'rtasida ko'prik bo'ladi.",
        "## Rivojlanish bosqichlari",
        "1991–2000-yillarda huquqiy asoslar yaratildi. 2001–2010-yillarda ikki palatali parlament tuzildi, mahallaning vakolati kengaydi. 2011–2016-yillarda NNTlar soni oshdi. 2016-yildan keyin ularni ro'yxatdan o'tkazish soddalashtirildi. 2023-yilgi Konstitutsiyaga fuqarolik jamiyati haqida alohida bob kiritildi.",
        "## Siyosiy partiyalar",
        "1991-yilda birinchi bo'lib Xalq demokratik partiyasi tuzildi. 1995-yilda \"Adolat\" va \"Milliy tiklanish\", 2003-yilda Liberal-demokratik partiya — O'zLiDeP paydo bo'ldi. \"Fidokorlar\" partiyasi 2008-yilda \"Milliy tiklanish\" bilan birlashdi. 2008-yilda tuzilgan Ekologik harakat 2019-yilda Ekologik partiyaga aylandi.",
        "## Saylov",
        "Fuqarolar davlat ishida bevosita yoki o'zlari saylagan vakillar orqali qatnashadi. Saylov va referendumlarni Markaziy saylov komissiyasi o'tkazadi. Saylovda nomzod tanlanadi, referendumda esa muhim masalaga javob beriladi.",
        "## Beshta referendum",
        "1991-yil mart oyida yangilangan ittifoq, dekabrda davlat mustaqilligi haqida so'raldi. 1995-yilda Prezident vakolati uzaytirildi. 2002-yilda ikki palatali parlament ma'qullandi. 2023-yil 30-aprelda yangi tahrirdagi Konstitutsiya qabul qilindi. Bu referendum mamlakat tarixida beshinchisi edi.",
    ],
    4: [
        "## Harakatlar strategiyasi",
        "2017-yilda O'zbekistonni rivojlantirishning 2017–2021-yillarga mo'ljallangan Harakatlar strategiyasi qabul qilindi. U beshta ustuvor yo'nalishdan iborat edi. Har bir yilga alohida nom berildi va davlat dasturi tuzildi. Masalan, 2017-yil \"Xalq bilan muloqot va inson manfaatlari yili\" deb ataldi. Besh yilda 300 ga yaqin qonun qabul qilindi.",
        "## Taraqqiyot strategiyasi",
        "2021-yilda Shavkat Mirziyoyev qayta Prezident etib saylandi. Shundan keyin Yangi O'zbekistonning Taraqqiyot strategiyasi e'lon qilindi. U oldingi islohotlarni davom ettirishga qaratilgan edi.",
        "## Konstitutsiyaviy islohot",
        "2022-yil mayda Konstitutsiyaviy komissiya tuzildi. U uch bosqichda ishladi: takliflar yig'ildi, loyiha xalq muhokamasiga qo'yildi va referendum o'tkazildi. Boshqa davlatlarning tajribasi ham o'rganildi. 2023-yil 30-aprelda fuqarolar yangi tahrirni yoqladi, u 1-maydan kuchga kirdi.",
        "## Konstitutsiyadagi yangiliklar",
        "Bosh qonunda O'zbekiston suveren, demokratik, huquqiy, ijtimoiy va dunyoviy davlat deb belgilandi. Ijtimoiy davlat aholiga munosib turmush sharoiti yaratishga intiladi. Davlatning ijtimoiy majburiyatlari uch barobar ko'paydi. 2023-yil 9-iyulda muddatidan oldin Prezident saylovi bo'ldi, unda Shavkat Mirziyoyev g'olib chiqdi.",
        "## \"O'zbekiston — 2030\"",
        "2023-yilda uzoq muddatli \"O'zbekiston — 2030\" strategiyasi qabul qilindi. Uning beshta yo'nalishi inson salohiyati, iqtisodiy o'sish, suv va tabiatni asrash, qonun ustuvorligi hamda xavfsizlik va tinch siyosatga bag'ishlangan. Asosiy maqsad — daromadi o'rtachadan yuqori davlatlar qatoriga kirish.",
    ],
    5: [
        "## Milliy armiyaning tuzilishi",
        "Mustaqillik e'lon qilingach, respublikadagi sovet harbiy qismlari O'zbekiston Prezidentiga bo'ysundirildi. Mudofaa ishlari vazirligi tuzildi. 1992-yilda chegara qo'shinlari boshqarmasi tashkil etildi. Prezident Qurolli Kuchlarning Oliy Bosh Qo'mondoni hisoblanadi. 14-yanvar — Vatan himoyachilari kuni.",
        "## Harbiy ta'lim",
        "Qurolli Kuchlar akademiyasi va bir nechta harbiy bilim yurti ochildi. 2001-yildan serjantlar maktablari ishladi. Yoshlarni harbiy kasbga \"Temurbeklar maktabi\" tayyorlaydi. Jasur yoshlarga \"Mard o'g'lon\" davlat mukofoti beriladi. Muddatli harbiy xizmat 12 oy, oliy ma'lumotlilar uchun 9 oy.",
        "## Mudofaa doktrinasi",
        "1995-yilda Harbiy doktrina qabul qilindi. Doktrina — davlatning harbiy siyosati yo'nalishlarini belgilovchi hujjat. 2018-yilda yangi Mudofaa doktrinasi tasdiqlandi. Unda terrorizmga qarshi kurash va axborot xavfsizligiga ham e'tibor berilgan.",
        "## Ichki ishlar organlari",
        "Dastlabki yillarda milliy kadrlar yetishmasdi. Boshqa respublikalarda xizmat qilgan ofitserlar yurtga qaytdi, yangi mutaxassislar tayyorlandi. 2017-yildan tizim qayta isloh qilindi. \"Xavfsiz shahar\" loyihasi bilan ko'chalarga videokuzatuv o'rnatildi. 25-oktabr — ichki ishlar xodimlari kuni.",
        "## Davlat xavfsizligi",
        "1991-yil 26-sentabrda Milliy xavfsizlik xizmati tuzildi. 1995-yilda Xavfsizlik kengashi, 1996-yilda Favqulodda vaziyatlar vazirligi paydo bo'ldi. 1999-yilda Toshkentda portlashlar bo'lgach, terrorizmga qarshi kurash to'g'risida qonun qabul qilindi. 2018-yilda xizmat Davlat xavfsizlik xizmati — DXX nomini oldi.",
    ],
}

TOPICS = [
    topic(1, "Mustaqil O'zbekiston Respublikasining tashkil topishi", TEXT[1], [
        tf("Mustaqillik deklaratsiyasi 1990-yil 20-iyunda qabul qilingan.", "T", "Mustaqillikka ilk qadam."),
        tf("Konstitutsiya 1991-yil 31-avgustda qabul qilingan.", "F", "1992-yil 8-dekabrda."),
        tf("Davlat madhiyasi so'zini Abdulla Oripov yozgan.", "T", "Musiqasi Mutal Burhonovniki."),
        tf("Prezident lavozimi 1992-yilda joriy qilingan.", "F", "1990-yil 24-martda."),
        mcq("Davlat bayrog'i haqidagi qonun qachon qabul qilindi?", ["1991-yil 18-noyabr", "1992-yil 2-iyul", "1992-yil 10-dekabr", "1990-yil 20-iyun"], "Ramzlar orasida birinchisi."),
        mcq("Davlat mustaqilligi asoslari haqidagi qonun necha moddadan iborat?", ["17", "64", "128", "8"], "Vaqtincha konstitutsiya rolini o'ynagan."),
        mcq("Mustaqillik kuni qaysi sana?", ["1-sentabr", "31-avgust", "8-dekabr", "20-iyun"], "1991-yildan bayram."),
        mcq("Shavkat Mirziyoyev birinchi marta qachon Prezident etib saylandi?", ["2016-yil 4-dekabr", "2016-yil 2-sentabr", "2015-yil mart", "2021-yil oktabr"], "88,61 foiz ovoz."),
    ], terms=[
        ("Deklaratsiya", "muhim tamoyillar e'lon qilingan hujjat"),
        ("Suverenitet", "davlatning ichki va tashqi ishlarda to'liq mustaqilligi"),
        ("Prezidentlik instituti", "davlat boshlig'i prezident bo'lgan boshqaruv tizimi"),
    ], dates=[
        ("1990-yil 20-iyun", "Mustaqillik deklaratsiyasi"),
        ("1991-yil 31-avgust", "mustaqillik e'lon qilindi"),
        ("1992-yil 8-dekabr", "Konstitutsiya qabul qilindi"),
    ], people=[
        ("Islom Karimov", "O'zbekistonning Birinchi Prezidenti"),
        ("Abdulla Oripov", "madhiya matni muallifi"),
        ("Mutal Burhonov", "madhiya musiqasi muallifi"),
    ]),

    topic(2, "O'zbekistonda davlat boshqaruvi tizimi", TEXT[2], [
        tf("Parlament 2002-yilgi referendumdan keyin ikki palatali bo'lgan.", "T", "Qonunchilik palatasi va Senat."),
        tf("Senat Oliy Majlisning quyi palatasi.", "F", "Yuqori palatasi."),
        tf("Birinchi Bosh vazir Abdulhoshim Mutalov bo'lgan.", "T", "1992–1995-yillar."),
        tf("Vitse-prezident lavozimi hozir ham bor.", "F", "1992-yilda tugatilgan."),
        mcq("Quyi palata qanday ataladi?", ["Qonunchilik palatasi", "Senat", "Vazirlar Mahkamasi", "Oliy Kengash"], "Deputatlarni xalq saylaydi."),
        mcq("2017-yilda qaysi sudlar birlashtirildi?", ["Oliy sud va Oliy xo'jalik sudi", "Konstitutsiyaviy sud va Senat", "Harbiy va tuman sudlari", "Ma'muriy va oilaviy sudlar"], "Yagona oliy sud organi."),
        mcq("Mediatsiya nima?", ["Nizoni kelishib hal qilish", "Og'ir jazo", "Saylov turi", "Soliq"], "Mediator yordam beradi."),
        mcq("Vitse-prezident kim bo'lgan?", ["Shukrullo Mirsaidov", "O'tkir Sultonov", "Abdulla Aripov", "Abdulhoshim Mutalov"], "1990–1992-yillar."),
    ], terms=[
        ("Vazirlar Mahkamasi", "O'zbekiston hukumati"),
        ("Referendum", "umumxalq ovoz berishi"),
        ("Mediatsiya", "nizoni vositachi yordamida kelishib hal qilish"),
    ], dates=[
        ("1992-yil", "Bosh vazir lavozimi joriy qilindi"),
        ("2002-yil", "ikki palatali parlament haqida referendum"),
        ("2017-yil", "Oliy sud islohoti"),
    ], people=[
        ("Shukrullo Mirsaidov", "vitse-prezident"),
        ("Abdulhoshim Mutalov", "birinchi Bosh vazir"),
        ("O'tkir Sultonov", "Bosh vazir, 1995–2003"),
    ]),

    topic(3, "Fuqarolik jamiyatining shakllanishi va rivojlanishi", TEXT[3], [
        tf("Xalq demokratik partiyasi 1991-yilda tuzilgan.", "T", "Birinchi partiya."),
        tf("Ekologik partiya 1992-yilda tashkil topgan.", "F", "2019-yilda."),
        tf("Yangi tahrirdagi Konstitutsiya referendumda qabul qilingan.", "T", "2023-yil 30-aprel."),
        tf("Referendumda nomzodlar orasidan deputat tanlanadi.", "F", "Bu saylovning vazifasi."),
        mcq("O'zLiDeP qachon tuzildi?", ["2003-yil", "1991-yil", "1995-yil", "2019-yil"], "Noyabr oyida."),
        mcq("2008-yilda \"Milliy tiklanish\" bilan qaysi partiya birlashdi?", ["\"Fidokorlar\"", "\"Adolat\"", "Ekologik partiya", "O'zLiDeP"], "G'oyalari o'xshash edi."),
        mcq("1991-yil dekabrdagi referendum nima haqida edi?", ["Davlat mustaqilligi", "Ikki palatali parlament", "Milliy valyuta", "Prezident vakolati"], "Deyarli hamma yoqlagan."),
        mcq("Saylov va referendumlarni qaysi organ o'tkazadi?", ["Markaziy saylov komissiyasi", "Senat", "Oliy sud", "Xavfsizlik kengashi"], "Mustaqil organ."),
    ], terms=[
        ("Ko'ppartiyaviylik", "mamlakatda ikki va undan ortiq partiya faoliyati"),
        ("NNT", "nodavlat notijorat tashkiloti"),
        ("Mahalla", "fuqarolarning o'zini o'zi boshqarish birligi"),
    ], dates=[
        ("1991-yil dekabr", "mustaqillik haqida referendum"),
        ("1995-yil", "\"Adolat\" va \"Milliy tiklanish\" partiyalari"),
        ("2003-yil", "O'zLiDeP"),
        ("2023-yil 30-aprel", "Konstitutsiya bo'yicha referendum"),
    ]),

    topic(4, "O'zbekistonda tub islohotlar: Harakatlar strategiyasidan Taraqqiyot strategiyasi sari", TEXT[4], [
        tf("Harakatlar strategiyasi 2017–2021-yillarga mo'ljallangan.", "T", "Beshta yo'nalishli."),
        tf("Yangi tahrirdagi Konstitutsiya 2022-yilda kuchga kirgan.", "F", "2023-yil 1-mayda."),
        tf("\"O'zbekiston — 2030\" strategiyasi 2023-yilda qabul qilingan.", "T", "Uzoq muddatli hujjat."),
        tf("Konstitutsiyaga ko'ra O'zbekiston diniy davlat.", "F", "Dunyoviy davlat."),
        mcq("2017-yil qanday ataldi?", ["Xalq bilan muloqot va inson manfaatlari yili", "Raqamli iqtisodiyot yili", "Mirzo Ulug'bek yili", "Yoshlar yili"], "Harakatlar strategiyasining birinchi yili."),
        mcq("Konstitutsiyaviy komissiya qachon tuzildi?", ["2022-yil", "2017-yil", "2020-yil", "1992-yil"], "May oyida."),
        mcq("\"O'zbekiston — 2030\" strategiyasida nechta ustuvor yo'nalish bor?", ["5", "3", "10", "17"], "Suv va tabiatni asrash ham bor."),
        mcq("Muddatidan oldingi Prezident saylovi qachon bo'ldi?", ["2023-yil 9-iyul", "2023-yil 30-aprel", "2021-yil 24-oktabr", "2016-yil 4-dekabr"], "Konstitutsiya yangilangandan keyin."),
    ], terms=[
        ("Strategiya", "uzoq muddatli maqsad va vazifalar rejasi"),
        ("Ijtimoiy davlat", "aholiga munosib turmush ta'minlashga intiladigan davlat"),
        ("Dunyoviy davlat", "din davlatdan ajratilgan davlat"),
    ], dates=[
        ("2017-yil", "Harakatlar strategiyasi"),
        ("2023-yil 1-may", "yangi Konstitutsiya kuchga kirdi"),
        ("2023-yil", "\"O'zbekiston — 2030\" strategiyasi"),
    ], people=[("Shavkat Mirziyoyev", "O'zbekiston Prezidenti")]),

    topic(5, "Qurolli Kuchlar va milliy armiya", TEXT[5], [
        tf("14-yanvar — Vatan himoyachilari kuni.", "T", "Har yili nishonlanadi."),
        tf("Qurolli Kuchlarning Oliy Bosh Qo'mondoni Bosh vazir.", "F", "Prezident."),
        tf("Milliy xavfsizlik xizmati 2018-yilda DXX nomini olgan.", "T", "Vazifalari ham kengaygan."),
        tf("Muddatli harbiy xizmat 3 yil davom etadi.", "F", "12 oy, oliy ma'lumotlilarga 9 oy."),
        mcq("Yoshlarni harbiy kasbga qaysi maktab tayyorlaydi?", ["Temurbeklar maktabi", "Prezident maktabi", "Ijod maktabi", "Sport maktabi"], "Harbiy litseylar shunday nomlangan."),
        mcq("Harbiy doktrina birinchi marta qachon qabul qilindi?", ["1995-yil", "1991-yil", "2003-yil", "2018-yil"], "Keyin Mudofaa doktrinasi bo'ldi."),
        mcq("Jasur yoshlarga qaysi mukofot beriladi?", ["\"Mard o'g'lon\"", "\"Nihol\"", "\"Oltin humo\"", "Zulfiya mukofoti"], "Davlat mukofoti."),
        mcq("Favqulodda vaziyatlar vazirligi qachon tuzildi?", ["1996-yil", "1991-yil", "2001-yil", "2017-yil"], "Tabiiy ofatlarda yordam beradi."),
    ], terms=[
        ("Doktrina", "davlat siyosatining asosiy yo'nalishlari belgilangan hujjat"),
        ("Terrorizm", "siyosiy maqsadda zo'ravonlik va qo'rqitish"),
        ("Ekstremizm", "o'ta keskin va zo'ravon qarashlarga tayanish"),
    ], dates=[
        ("1991-yil 26-sentabr", "Milliy xavfsizlik xizmati"),
        ("1995-yil", "Harbiy doktrina"),
        ("2018-yil", "yangi Mudofaa doktrinasi; DXX"),
    ]),
]
