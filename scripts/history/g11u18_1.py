"""11-sinf «O'zbekiston tarixi» (2018, N. Jo'rayev, A. Zamonov) — 1–2-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- 1990–1994-yillardagi Oliy Kengashda 500 deputat bo'lgan (darslikda 150).
- Senatning 100 kishilik tarkibi darslik yozilgan davrga tegishli — matnda shunday ko'rsatildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "1-bob. Mustaqillikning e'lon qilinishi va ijtimoiy-siyosiy islohotlarning boshlanishi"

TEXT = {
    1: [
        "## Mustaqillik Deklaratsiyasi",
        "1990-yil 20-iyunda Oliy Kengashning II sessiyasi Mustaqillik Deklaratsiyasini qabul qildi. Hujjatda har bir millat o'z taqdirini o'zi belgilashi aytilgan edi. Bu to'liq mustaqillik sari birinchi katta qadam bo'ldi.",
        "## 1991-yil avgusti",
        "19–21-avgustda Moskvada davlat to'ntarishiga urinish bo'ldi. Hokimiyatni Favqulodda holat davlat komiteti — GKChP egallamoqchi edi. O'zbekiston rahbariyati komitetning respublika qonunlariga zid hujjatlari bu yerda amal qilmasligini e'lon qildi. 25-avgustda Ichki ishlar vazirligi va Davlat xavfsizligi komiteti respublika ixtiyoriga olindi.",
        "## Mustaqillik e'lon qilinishi",
        "31-avgustda Oliy Kengashning navbatdan tashqari VI sessiyasi ochildi. Islom Karimov davlat mustaqilligini e'lon qildi. Deputatlar 17 moddali mustaqillik asoslari haqidagi qonunni qabul qildi. Davlat O'zbekiston Respublikasi deb ataldi, 1-sentabr Mustaqillik kuni bo'ldi.",
        "## Konstitutsiya",
        "Konstitutsiya loyihasini 64 kishilik komissiya ikki yarim yil tayyorladi. Dastlabki variantda 158, ikkinchisida 149 modda bor edi. Xalq muhokamasida olti mingdan ortiq taklif tushdi. 1992-yil 8-dekabrda 128 moddali Konstitutsiya qabul qilindi. Loyiha xalq muhokamasidan o'tdi.",
        "## Davlat ramzlari",
        "Bayroq 1991-yil 18-noyabrda, gerb 1992-yil 2-iyulda, madhiya 1992-yil 10-dekabrda tasdiqlandi. Madhiya so'zini Abdulla Oripov, musiqasini Mutal Burhonov yozgan. U birinchi marta 1992-yil dekabrda tasdiqlangan.",
    ],
    2: [
        "## Prezidentlik instituti",
        "Prezident lavozimi 1990-yil 24-martda joriy qilindi. 1991-yil 29-dekabrda ikki nomzod ishtirokida birinchi umumxalq saylovi o'tdi. Islom Karimov 86 foiz, \"Erk\" partiyasi vakili Muhammad Solih 12,3 foiz ovoz oldi. 2016-yil 4-dekabrda Shavkat Mirziyoyev 88,61 foiz ovoz bilan Prezident etib saylandi.",
        "## Parlamentning uch davri",
        "1994-yilgacha parlament Oliy Kengash deb atalgan. 1995–2004-yillarda 250 deputatli bir palatali Oliy Majlis ishladi. 2005-yildan parlament ikki palatali: Qonunchilik palatasi va Senat. Darslik yozilgan paytda ularda 150 deputat va 100 senator bor edi.",
        "## Hukumat",
        "1990-yilda Vazirlar Mahkamasi tuzildi va unga Prezidentning o'zi raislik qildi. 1992-yil 4-yanvarda vitse-prezident lavozimi tugatilib, Bosh vazir lavozimi kiritildi. 2003-yildan hukumatni Bosh vazir boshqaradi.",
        "## Sud",
        "2008-yil 1-yanvardan o'lim jazosi bekor qilindi. Qamoqqa olishga ruxsat berish huquqi prokuraturadan sudga o'tdi. 2017-yilda Oliy sud va Oliy xo'jalik sudi bitta organga birlashtirildi.",
        "## Qurolli Kuchlar",
        "1991-yil 6-sentabrda Mudofaa ishlari vazirligi tuzildi. 1992-yil 14-yanvarda hududdagi harbiy qismlar O'zbekiston ixtiyoriga olindi. Shu kun Vatan himoyachilari kuni bo'ldi. 1995-yilda Xavfsizlik kengashi tashkil etildi. Mamlakatda beshta harbiy okrug bor. 2018-yil yanvarda yangi Mudofaa doktrinasi qabul qilindi.",
    ],
}

TOPICS = [
    topic(1, "O'zbekiston Respublikasi mustaqilligining qo'lga kiritilishi", TEXT[1], [
        tf("Mustaqillik Deklaratsiyasi 1990-yil 20-iyunda qabul qilingan.", "T", "Oliy Kengashning II sessiyasida."),
        tf("O'zbekiston rahbariyati GKChP hujjatlarining respublika qonunlariga zidlarini ham bajargan.", "F", "Bunday hujjatlar amal qilmaydi deb e'lon qilingan."),
        tf("Konstitutsiya loyihasi xalq muhokamasiga qo'yilgan.", "T", "Olti mingdan ortiq taklif tushgan."),
        tf("Davlat gerbi davlat bayrog'idan oldin tasdiqlangan.", "F", "Bayroq 1991-yilda, gerb 1992-yilda."),
        mcq("GKChP nima edi?", ["Favqulodda holat davlat komiteti", "Konstitutsiya komissiyasi", "Markaziy saylov komissiyasi", "Harbiy okrug"], "1991-yil avgustda hokimiyatni egallamoqchi bo'lgan."),
        mcq("1992-yilgi Konstitutsiya necha moddadan iborat edi?", ["128", "158", "149", "17"], "Olti bo'lim, 26 bob."),
        mcq("Mustaqillik Oliy Kengashning qaysi sessiyasida e'lon qilindi?", ["Navbatdan tashqari VI sessiya", "II sessiya", "VIII sessiya", "XI sessiya"], "1991-yil 31-avgust."),
        mcq("Davlat madhiyasi musiqasini kim yozgan?", ["Mutal Burhonov", "Abdulla Oripov", "Erkin Vohidov", "Sharof Rashidov"], "So'zi Abdulla Oripovniki."),
    ], terms=[
        ("Sessiya", "vakolatli organning ish olib boradigan davri, yig'ilishi"),
        ("Deputat", "davlat organiga saylangan xalq vakili"),
        ("Deklaratsiya", "muhim tamoyillar e'lon qilingan hujjat"),
    ], dates=[
        ("1990-yil 20-iyun", "Mustaqillik Deklaratsiyasi"),
        ("1991-yil 31-avgust", "davlat mustaqilligi e'lon qilindi"),
        ("1991-yil 18-noyabr", "davlat bayrog'i tasdiqlandi"),
        ("1992-yil 8-dekabr", "Konstitutsiya qabul qilindi"),
    ], people=[
        ("Islom Karimov", "O'zbekistonning Birinchi Prezidenti"),
        ("Abdulla Oripov", "madhiya matni muallifi"),
        ("Mutal Burhonov", "madhiya musiqasi muallifi"),
    ]),

    topic(2, "Milliy davlatchilikning shakllanishi va rivojlanishi", TEXT[2], [
        tf("1991-yilgi Prezident saylovida ikki nomzod qatnashgan.", "T", "Islom Karimov va Muhammad Solih."),
        tf("Oliy Majlis 1995-yildan ikki palatali bo'lgan.", "F", "2005-yildan."),
        tf("O'lim jazosi 2008-yildan bekor qilingan.", "T", "1-yanvardan."),
        tf("Vatan himoyachilari kuni 6-sentabrda nishonlanadi.", "F", "14-yanvarda."),
        mcq("1995–2004-yillarda Oliy Majlisda nechta deputat bor edi?", ["250", "150", "100", "500"], "Bir palatali parlament."),
        mcq("Qaysi yildan hukumatni Bosh vazir boshqaradi?", ["2003-yil", "1990-yil", "1992-yil", "2016-yil"], "Shungacha hukumat raisi Prezident edi."),
        mcq("1992-yil yanvarda qaysi lavozim tugatildi?", ["Vitse-prezident", "Bosh vazir", "Hokim", "Senat raisi"], "O'rniga Bosh vazir lavozimi kiritildi."),
        mcq("Mamlakatda nechta harbiy okrug bor?", ["5", "3", "12", "14"], "Toshkent, Markaziy, Sharqiy va boshqalar."),
    ], terms=[
        ("Referendum", "muhim masala bo'yicha umumxalq ovoz berishi"),
        ("Doktrina", "davlat siyosatining asosiy qarashlari belgilangan hujjat"),
        ("Afv etish", "mahkumni jazodan ozod qilish yoki jazosini yengillashtirish"),
    ], dates=[
        ("1990-yil 24-mart", "prezidentlik instituti joriy qilindi"),
        ("1992-yil 14-yanvar", "harbiy qismlar O'zbekiston ixtiyoriga olindi"),
        ("2005-yil", "ikki palatali parlament ish boshladi"),
        ("2017-yil", "Oliy sud va Oliy xo'jalik sudi birlashtirildi"),
    ], people=[
        ("Shavkat Mirziyoyev", "2016-yildan O'zbekiston Prezidenti"),
        ("Muhammad Solih", "1991-yilgi saylovda \"Erk\" partiyasi nomzodi"),
        ("Shukrullo Mirsaidov", "vitse-prezident, 1990–1992"),
    ]),
]
