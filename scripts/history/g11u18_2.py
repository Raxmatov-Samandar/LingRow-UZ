"""11-sinf «O'zbekiston tarixi» (2018) — 3–4-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Shavkat Mirziyoyev 2016-yil 4-dekabrda saylangan (darslikdagi rasm ostida 14-dekabr; bu lavozimga kirishgan kun).
- Ekologik harakat 2019-yilda Ekologik partiyaga aylangan — darslik chop etilganidan keyingi voqea sifatida qo'shildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "2-bob. O'zbekistonda fuqarolik jamiyatining shakllanishi va rivojlanishi"

TEXT = {
    3: [
        "## Mahalliy hokimiyat",
        "1992-yil 4-yanvarda mahalliy hokimiyatni qayta tashkil etish haqida qonun qabul qilindi. Shu qonun bilan hokim lavozimi joriy qilindi. Mahalliy hokimiyat ikki qismdan iborat: xalq deputatlari Kengashlari vakillik organi, hokim va uning apparati esa ijro organidir. Kengashlarga 21 yoshga to'lgan fuqarolar besh yilga saylanadi.",
        "## Mahalla",
        "Shaharcha, qishloq, ovul va mahallalarda fuqarolar yig'ini ishlaydi. Yig'in raisi oqsoqol deb ataladi. Bu organlar haqida 1999-yilda alohida qonun chiqdi. 2017-yilda mahallada yoshlar masalalari bo'yicha maslahatchi lavozimi paydo bo'ldi.",
        "## Saylov tizimi",
        "Saylovlarni Markaziy saylov komissiyasi o'tkazadi, u 2014-yildan doimiy ishlaydi. Ovoz berish huquqi 18 yoshdan boshlanadi. Prezidentlikka nomzod 35 yoshdan, Oliy Majlis deputatligiga nomzod 25 yoshdan kichik bo'lmasligi kerak. Ovoz berish yashirin, har bir saylovchida bitta ovoz bor.",
        "## Siyosiy partiyalar",
        "Xalq demokratik partiyasi 1991-yil noyabrda tuzildi. 1995-yilda \"Adolat\" va \"Milliy tiklanish\", 2003-yilda O'zLiDeP paydo bo'ldi. \"Vatan taraqqiyoti\" 2000-yilda \"Fidokorlar\" bilan, \"Fidokorlar\" esa 2008-yilda \"Milliy tiklanish\" bilan birlashdi.",
        "## Ekologik harakat",
        "Bu harakat 2008-yil avgustda tuzildi. O'shanda unga Qonunchilik palatasidan 15 o'rin ajratilgan edi. 2019-yilda harakat Ekologik partiyaga aylandi va boshqalar bilan teng raqobatga kirdi.",
    ],
    4: [
        "## Kuchli davlatdan kuchli jamiyatga",
        "2000-yildan keyin davlat ayrim vazifalarini asta-sekin jamiyatga topshirishni maqsad qildi. Bu yo'l \"Kuchli davlatdan — kuchli jamiyat sari\" deb ataldi. 2002-yilda Oliy Majlis sessiyasida islohotlarning yettita ustuvor yo'nalishi belgilandi.",
        "## 2010-yilgi Konsepsiya",
        "2010-yil 12-noyabrda Islom Karimov demokratik islohotlarni chuqurlashtirish va fuqarolik jamiyatini rivojlantirish konsepsiyasini taqdim etdi. U olti qismdan iborat edi. Shundan keyin Bosh vazir nomzodini saylovda eng ko'p o'rin olgan partiya taklif qiladigan bo'ldi.",
        "## Nodavlat tashkilotlar",
        "2018-yilda mamlakatda to'qqiz mingdan ortiq nodavlat notijorat tashkiloti ishlardi. \"Nuroniy\" jamg'armasi, Yoshlar ittifoqi, Savdo-sanoat palatasi shular jumlasidan. Ular davlat bilan aholi o'rtasida ko'prik vazifasini bajaradi.",
        "## Xalq bilan muloqot",
        "2016-yil sentabrda Bosh vazirning virtual qabulxonasi ochildi. Odamlar murojaatini internet orqali yubora boshladi. Shu yil 28-dekabrdagi farmon bilan joylarda Xalq qabulxonalari tashkil etildi. 2017-yil \"Xalq bilan muloqot va inson manfaatlari yili\" deb nomlandi.",
        "## Harakatlar strategiyasi",
        "2017-yil 7-fevralda 2017–2021-yillarga mo'ljallangan Harakatlar strategiyasi tasdiqlandi. Uning beshta yo'nalishi bor: davlat qurilishi, qonun ustuvorligi, iqtisodiyot, ijtimoiy soha, xavfsizlik va tashqi siyosat. Har yili alohida davlat dasturi tuzildi. Ishni Prezident boshchiligidagi Milliy komissiya nazorat qildi.",
    ],
}

TOPICS = [
    topic(3, "Mahalliy hokimiyat, saylov tizimi va partiyalar", TEXT[3], [
        tf("Hokim lavozimi 1992-yilda joriy qilingan.", "T", "4-yanvardagi qonun bilan."),
        tf("Fuqarolar ovoz berish huquqiga 21 yoshdan ega bo'ladi.", "F", "18 yoshdan; 21 yoshdan Kengashga saylanish mumkin."),
        tf("\"Fidokorlar\" partiyasi \"Milliy tiklanish\" bilan birlashgan.", "T", "2008-yilda."),
        tf("Hokim mahalliy vakillik organi hisoblanadi.", "F", "U ijro organi; vakillik organi — Kengash."),
        mcq("Mustaqillik davrida tuzilgan ilk partiya qaysi?", ["Xalq demokratik partiyasi", "\"Adolat\"", "O'zLiDeP", "\"Milliy tiklanish\""], "1991-yil noyabr."),
        mcq("Prezidentlikka nomzod kamida necha yoshda bo'lishi kerak?", ["35", "25", "21", "18"], "Deputatlikka — 25 yosh."),
        mcq("Ekologik harakat qachon tashkil topgan?", ["2008-yil", "1995-yil", "2003-yil", "2017-yil"], "Keyin partiyaga aylandi."),
        mcq("Markaziy saylov komissiyasi qaysi yildan doimiy organ bo'ldi?", ["2014-yil", "1998-yil", "1991-yil", "2005-yil"], "Undan oldin muvaqqat edi."),
    ], terms=[
        ("Partiya", "qarashlari va manfaati bir bo'lgan kishilarning siyosiy tashkiloti"),
        ("Fuqarolar yig'ini", "mahalla va qishloqda o'zini o'zi boshqarish organi"),
        ("Ko'ppartiyaviylik", "jamiyatda ikki yoki undan ortiq partiya faoliyati"),
    ], dates=[
        ("1992-yil 4-yanvar", "hokimlik instituti joriy qilindi"),
        ("1995-yil", "\"Adolat\" va \"Milliy tiklanish\" partiyalari"),
        ("2003-yil noyabr", "O'zLiDeP tuzildi"),
        ("2008-yil avgust", "Ekologik harakat tuzildi"),
    ]),

    topic(4, "Fuqarolik jamiyati rivojlanishining bosqichlari va istiqbollari", TEXT[4], [
        tf("2010-yilgi Konsepsiya olti qismdan iborat edi.", "T", "Davlat boshqaruvi, sud, axborot, saylov va boshqalar."),
        tf("Harakatlar strategiyasi 2010-yilda tasdiqlangan.", "F", "2017-yil 7-fevralda."),
        tf("Bosh vazirning virtual qabulxonasi 2016-yilda ochilgan.", "T", "Sentabr oyida."),
        tf("Harakatlar strategiyasi o'n yilga mo'ljallangan edi.", "F", "Besh yilga: 2017–2021."),
        mcq("2017-yil qanday nomlandi?", ["Xalq bilan muloqot va inson manfaatlari yili", "Keksalarni e'zozlash yili", "Ijtimoiy himoya yili", "Yoshlar yili"], "Xalq qabulxonalari faol ishlagan yil."),
        mcq("2010-yildan keyin Bosh vazir nomzodini kim taklif qiladi?", ["Eng ko'p o'rin olgan partiya", "Senat", "Oliy sud", "Viloyat hokimlari"], "Konstitutsiyaga shunday o'zgartirish kiritildi."),
        mcq("Harakatlar strategiyasida nechta yo'nalish bor?", ["5", "7", "6", "14"], "Beshinchisi — xavfsizlik va tashqi siyosat."),
        mcq("Xalq qabulxonalari nima uchun ochildi?", ["Murojaatlar bilan ishlash uchun", "Soliq yig'ish uchun", "Saylov o'tkazish uchun", "Kredit berish uchun"], "Har bir hududda tashkil etilgan."),
    ], terms=[
        ("Konsepsiya", "biror sohani rivojlantirishga oid qarashlar tizimi"),
        ("Strategiya", "uzoq muddatli maqsad va vazifalar rejasi"),
        ("Virtual qabulxona", "murojaatni internet orqali qabul qiladigan xizmat"),
    ], dates=[
        ("2010-yil 12-noyabr", "demokratik islohotlar konsepsiyasi"),
        ("2016-yil 28-dekabr", "Xalq qabulxonalari haqidagi farmon"),
        ("2017-yil 7-fevral", "Harakatlar strategiyasi tasdiqlandi"),
    ]),
]
