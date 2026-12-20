"""11-sinf «O'zbekiston tarixi» (2025, A. Zamonov, O. Abdimo'minov, I. Bobojonov) — 21–22-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Yadro qurolidan xoli hudud 2006-yilda Semeyda imzolangan shartnoma bilan tuzilgan (darslikda faqat BMT rezolyutsiyasi aytilgan).
- TDT: O'zbekiston 2019-yilda a'zo bo'lgan; kuzatuvchilar ro'yxati matnga kiritilmadi.
"""
from helpers import mcq, tf, topic

CHAPTER = "6-bob. Xalqaro va mintaqaviy tashkilotlar bilan hamkorlik"

TEXT = {
    21: [
        "## BMTga a'zolik",
        "Birlashgan Millatlar Tashkiloti 1945-yilda tinchlikni saqlash uchun tuzilgan. O'zbekiston unga 1992-yil 2-martda a'zo bo'ldi. 1993-yilda Toshkentda BMT vakolatxonasi ochildi. Tashkilotning Bosh kotiblari Kofi Annan, Pan Gi Mun va Antoniu Guterrish O'zbekistonga kelgan.",
        "## Yadrosiz hudud",
        "1993-yilda Islom Karimov BMT minbarida Markaziy Osiyoni yadro qurolidan xoli hududga aylantirishni taklif qildi. 2006-yilda mintaqaning besh davlati Semey shahrida shu haqda shartnoma imzoladi. O'zbekiston Afg'onistonda tinchlik o'rnatish uchun ham tashabbus ko'rsatdi. 1997-yilda \"6+2\" muloqot guruhi tuzildi.",
        "## Orol muammosi",
        "Orol dengizining qurishi butun mintaqaga zarar yetkazdi. Tuz va qum ko'tarilib, odamlar sog'lig'i yomonlashdi. O'zbekiston taklifi bilan 2018-yilda BMTning Orolbo'yi uchun maxsus jamg'armasi tashkil etildi.",
        "## Yangi bosqich",
        "2018-yilda BMT O'zbekiston taklif qilgan ma'rifat va diniy bag'rikenglik haqidagi rezolyutsiyani qabul qildi. 2021–2023-yillarda mamlakat birinchi marta BMT Inson huquqlari kengashi a'zosi bo'ldi. O'zbekiston Barqaror rivojlanish maqsadlarini bajarishda qatnashadi.",
        "## YUNESKO",
        "Bu tashkilot ta'lim, fan va madaniyat bilan shug'ullanadi, qarorgohi Parijda. O'zbekiston unga 1993-yilda a'zo bo'ldi. Xiva, Buxoro, Shahrisabz va Samarqand Jahon merosi ro'yxatiga kirgan. \"Shashmaqom\", \"Katta ashula\", \"Lazgi\", palov va Navro'z an'analari nomoddiy meros sifatida tan olingan. Usmon mus'hafi \"Jahon xotirasi\" ro'yxatida turadi.",
    ],
    22: [
        "## Mintaqaviy tashkilotlar",
        "Bir hudud yoki yaqin davlatlarni birlashtirgan uyushma mintaqaviy tashkilot deyiladi. O'zbekiston uchun eng muhimlari — MDH, SHHT va Turkiy davlatlar tashkiloti.",
        "## MDH",
        "1991-yil 8-dekabrda Rossiya, Ukraina va Belarus hamdo'stlik tuzishga kelishdi. 21-dekabrda Olmaotada O'zbekiston va boshqa respublikalar qo'shildi. Shunday qilib Mustaqil Davlatlar Hamdo'stligi shakllandi. Uning Ijroiya qo'mitasi Minskda joylashgan. A'zolar savdo, transport va madaniyatda hamkorlik qiladi. 2020-yilda O'zbekiston birinchi marta MDHga raislik qildi.",
        "## SHHT",
        "1996-yilda Xitoy, Rossiya, Qozog'iston, Qirg'iziston va Tojikiston \"Shanxay beshligi\"ni tuzdi. 2001-yilda O'zbekiston qo'shilgach, Shanxay hamkorlik tashkiloti paydo bo'ldi. Uning qarorgohi Pekinda, aksilterror tuzilmasi Toshkentda. 2017-yilda Hindiston va Pokiston, keyin Eron va Belarus a'zo bo'ldi. Endi tashkilotda o'nta davlat bor.",
        "## Samarqand sammiti",
        "2022-yil sentabrda SHHT rahbarlari Samarqandda uchrashdi. Murakkab xalqaro vaziyatda muloqot va o'zaro ishonchga chaqirildi. Shundan keyin \"Samarqand ruhi\" iborasi paydo bo'ldi.",
        "## Turkiy davlatlar tashkiloti",
        "2009-yilda Turkiy kengash tuzildi, 2021-yilda u Turkiy davlatlar tashkiloti deb nomlandi. Unga Turkiya, Ozarbayjon, Qozog'iston, Qirg'iziston va 2019-yildan O'zbekiston a'zo. 2021-yilda Alisher Navoiy nomidagi xalqaro mukofot ta'sis etildi. Birinchi bo'lib u Chingiz Aytmatovga, vafotidan keyin berildi. 2022-yilda tashkilot sammiti ham Samarqandda o'tdi.",
    ],
}

TOPICS = [
    topic(21, "O'zbekiston va Birlashgan Millatlar Tashkiloti: o'zaro hamkorlikning ustuvor yo'nalishlari", TEXT[21], [
        tf("O'zbekiston BMTga 1992-yil 2-martda a'zo bo'lgan.", "T", "Mustaqil davlat sifatida."),
        tf("YUNESKO qarorgohi Nyu-Yorkda.", "F", "Parijda."),
        tf("Markaziy Osiyo yadro qurolidan xoli hudud.", "T", "2006-yilgi shartnoma."),
        tf("O'zbekiston YUNESKOga a'zo emas.", "F", "1993-yildan a'zo."),
        mcq("Qaysi shahar Jahon merosi ro'yxatida?", ["Xiva", "Jizzax", "Guliston", "Navoiy"], "Ichan qal'a."),
        mcq("O'zbekiston BMT Inson huquqlari kengashiga qaysi yillarga saylandi?", ["2021–2023", "1992–1994", "2006–2008", "2015–2017"], "Birinchi marta."),
        mcq("\"6+2\" guruhi qaysi mamlakat masalasida tuzildi?", ["Afg'oniston", "Iroq", "Koreya", "Suriya"], "1997-yil."),
        mcq("\"Shashmaqom\" nima sifatida tan olingan?", ["Nomoddiy madaniy meros", "Arxeologik yodgorlik", "Qo'riqxona", "Davlat ramzi"], "YUNESKO ro'yxatida."),
    ], terms=[
        ("Rezolyutsiya", "tashkilot majlisida qabul qilingan qaror"),
        ("Jahon merosi", "butun insoniyat uchun qadrli yodgorliklar ro'yxati"),
        ("Bosh Assambleya", "BMTga a'zo barcha davlatlar yig'ilishi"),
    ], dates=[
        ("1992-yil 2-mart", "O'zbekiston BMTga a'zo bo'ldi"),
        ("1993-yil", "YUNESKOga a'zolik"),
        ("2006-yil", "yadrosiz hudud shartnomasi"),
        ("2018-yil", "Orolbo'yi jamg'armasi"),
    ]),

    topic(22, "O'zbekistonning mintaqaviy tashkilotlar doirasida ko'ptomonlama munosabatlari", TEXT[22], [
        tf("O'zbekiston SHHTga 2001-yilda qo'shilgan.", "T", "\"Shanxay beshligi\" SHHTga aylangan."),
        tf("MDH 2009-yilda tuzilgan.", "F", "1991-yil dekabrda."),
        tf("SHHTning aksilterror tuzilmasi Toshkentda.", "T", "Qarorgohi esa Pekinda."),
        tf("Turkiy davlatlar tashkilotiga O'zbekiston 1991-yilda kirgan.", "F", "2019-yilda."),
        mcq("2022-yilgi SHHT sammiti qayerda bo'ldi?", ["Samarqandda", "Ostonada", "Pekinda", "Moskvada"], "\"Samarqand ruhi\" iborasi shundan."),
        mcq("\"Shanxay beshligi\"ga qaysi davlat kirgan?", ["Tojikiston", "Hindiston", "Eron", "O'zbekiston"], "Xitoy, Rossiya, Qozog'iston, Qirg'iziston bilan."),
        mcq("Navoiy nomidagi xalqaro mukofot birinchi bo'lib kimga berildi?", ["Chingiz Aytmatovga", "Aziz Sanjarga", "Kofi Annanga", "Erkin Vohidovga"], "Vafotidan keyin."),
        mcq("MDH Ijroiya qo'mitasi qaysi shaharda?", ["Minsk", "Toshkent", "Kiyev", "Olmaota"], "Belarus poytaxti."),
    ], terms=[
        ("MDH", "Mustaqil Davlatlar Hamdo'stligi"),
        ("SHHT", "Shanxay hamkorlik tashkiloti"),
        ("TDT", "Turkiy davlatlar tashkiloti"),
    ], dates=[
        ("1991-yil 21-dekabr", "O'zbekiston MDHga qo'shildi"),
        ("2001-yil iyun", "SHHT tuzildi"),
        ("2019-yil", "TDTga a'zolik"),
        ("2022-yil", "Samarqand sammitlari"),
    ], people=[("Chingiz Aytmatov", "qirg'iz yozuvchisi")]),
]
