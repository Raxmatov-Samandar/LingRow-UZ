"""11-sinf «O'zbekiston tarixi» (2018) — 8–9-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Darslikda masjidlar soni ikki xil hisobda keltirilgan — matnda aniq son o'rniga «ikki mingdan ortiq» yozildi.
- Aholi tarkibi va diniy tashkilotlar soni 2018-yilgi holat bo'yicha.
"""
from helpers import mcq, tf, topic

CHAPTER = "4-bob. O'zbekistonda etnik va konfessiyalararo munosabatlar"

TEXT = {
    8: [
        "## Ko'pmillatli mamlakat",
        "O'zbekistonda 130 dan ortiq millat va elat vakillari yashaydi. 2018-yilgi ma'lumotga ko'ra, aholining 80 foizi o'zbek, 4,9 foizi tojik, 3,8 foizi rus, 3,6 foizi qozoq edi. Konstitutsiyaga ko'ra, millatidan qat'i nazar, hamma fuqarolar O'zbekiston xalqini tashkil etadi.",
        "## Bag'rikeng diyor",
        "Qatag'on va Ikkinchi jahon urushi yillarida koreys, nemis, qrim-tatar, polyak va boshqa xalqlar shu yerga keldi. O'zbek oilalari ularga boshpana berdi. Shomahmudovlar oilasi turli millatga mansub yetim bolalarni tarbiyalab oldi. Ularga Toshkentda haykal qo'yilgan.",
        "## Milliy-madaniy markazlar",
        "Ilk milliy-madaniy markazlar 1989-yilda tuzildi. 1992-yilda ular o'nta edi, 2018-yilga kelib 138 taga yetdi. Markazlar xalqlarning tili, urf-odati va bayramlarini saqlaydi. 1992-yilda ularning ishini birlashtiradigan Respublika Baynalmilal madaniyat markazi ochildi.",
        "## Tillar",
        "Maktablarda ta'lim yetti tilda beriladi: o'zbek, qoraqalpoq, rus, qozoq, turkman, tojik va qirg'iz. Teleradio dasturlari 12 tilda efirga chiqadi. 21-fevral Xalqaro ona tili kuni, 16-noyabr Xalqaro bag'rikenglik kuni sifatida nishonlanadi.",
        "## Yangi davr",
        "Harakatlar strategiyasining beshinchi yo'nalishi millatlararo totuvlikka ham bag'ishlangan. 2017-yil 19-maydagi farmon bilan Baynalmilal markaz asosida Millatlararo munosabatlar va xorijiy mamlakatlar bilan do'stlik aloqalari qo'mitasi tuzildi. U milliy markazlar va do'stlik jamiyatlariga yordam beradi.",
    ],
    9: [
        "## Din va davlat",
        "O'zbekistonda din davlatdan ajratilgan. Konstitutsiya har kimga istagan dinga e'tiqod qilish yoki hech qaysi dinga e'tiqod qilmaslik huquqini beradi. Sovet davrida respublikada 89 masjid va ikkita madrasa bo'lgan. 2017-yilga kelib masjidlar ikki mingdan oshdi.",
        "## Qonun",
        "Vijdon erkinligi va diniy tashkilotlar haqidagi qonun 1991-yilda chiqdi, 1998-yilda yangilandi. Qonun odamlarni bir dindan boshqasiga majburan o'tkazish va missionerlikni taqiqlaydi. 1992-yilda Vazirlar Mahkamasi qoshida Din ishlari bo'yicha qo'mita tuzildi.",
        "## Turli dinlar",
        "Aholining 88 foizi islom diniga e'tiqod qiladi. Pravoslav, katolik, baptist, yahudiy, buddaviy va boshqa jamoalar ham bor. Jami 16 ta diniy konfessiya qayd etilgan. Qadimda ham bu yurtda zardushtiylik, buddaviylik, yahudiylik va nasroniylik yonma-yon yashagan. Mitropolit Vladimir \"Do'stlik\" ordeni bilan taqdirlangan.",
        "## Diniy ta'lim",
        "1999-yilda Toshkent Islom universiteti ochildi. Imom Buxoriy nomidagi Islom instituti va to'qqizta o'rta maxsus islom bilim yurti ishlaydi. 2007-yilda Toshkent islom madaniyati poytaxti deb e'lon qilindi. 2014-yilda Minor masjidi ochildi.",
        "## 2017-yilgi qadamlar",
        "Samarqandda Imom Buxoriy xalqaro ilmiy-tadqiqot markazi, Toshkentda Islom madaniyati markazi va Islom akademiyasi tashkil etildi. Shavkat Mirziyoyev BMTda \"Ma'rifat va diniy bag'rikenglik\" rezolyutsiyasini qabul qilishni taklif etdi.",
    ],
}

TOPICS = [
    topic(8, "Millatlararo munosabatlar va bag'rikenglik", TEXT[8], [
        tf("O'zbekistonda 130 dan ortiq millat va elat vakillari yashaydi.", "T", "Ularning huquqlari teng."),
        tf("Ilk milliy-madaniy markazlar 2017-yilda tuzilgan.", "F", "1989-yilda."),
        tf("O'zbekistonda ta'lim yetti tilda beriladi.", "T", "O'zbek, qoraqalpoq, rus va boshqalar."),
        tf("Xalqaro bag'rikenglik kuni 21-fevralda nishonlanadi.", "F", "16-noyabrda; 21-fevral — ona tili kuni."),
        mcq("Shomahmudovlar oilasi nimasi bilan mashhur?", ["Urushda yetim bolalarni asrab olgani bilan", "Birinchi teatrni ochgani bilan", "Zavod qurgani bilan", "Madhiya yozgani bilan"], "Toshkentda ularga haykal bor."),
        mcq("2018-yilda nechta milliy-madaniy markaz bor edi?", ["138", "10", "16", "45"], "1992-yilda o'nta edi."),
        mcq("2017-yilda Baynalmilal markaz asosida nima tuzildi?", ["Millatlararo munosabatlar qo'mitasi", "Yoshlar ittifoqi", "Din ishlari qo'mitasi", "Islom akademiyasi"], "19-maydagi farmon."),
        mcq("Aholining necha foizini o'zbeklar tashkil etgan (2018)?", ["80", "50", "95", "65"], "Keyin tojiklar, ruslar, qozoqlar."),
    ], terms=[
        ("Baynalmilal", "millatlararo, xalqaro"),
        ("Bag'rikenglik", "boshqalarning tili, dini va urf-odatini hurmat qilish"),
        ("Milliy-madaniy markaz", "bir millat tili va madaniyatini saqlaydigan jamoat tashkiloti"),
    ], dates=[
        ("1989-yil", "ilk milliy-madaniy markazlar"),
        ("1992-yil", "Baynalmilal madaniyat markazi"),
        ("2017-yil 19-may", "Millatlararo munosabatlar qo'mitasi haqidagi farmon"),
    ], people=[("Shomahmudovlar oilasi", "turli millatga mansub yetimlarni asrab olgan oila")]),

    topic(9, "Konfessiyalararo munosabatlar", TEXT[9], [
        tf("O'zbekistonda din davlatdan ajratilgan.", "T", "Lekin vijdon erkinligi kafolatlangan."),
        tf("Missionerlik qonun bilan qo'llab-quvvatlanadi.", "F", "Qonun uni taqiqlaydi."),
        tf("Toshkent 2007-yilda islom madaniyati poytaxti deb e'lon qilingan.", "T", "AYSESKO tomonidan."),
        tf("Sovet davrida respublikada ikki mingdan ortiq masjid bo'lgan.", "F", "Atigi 89 ta."),
        mcq("O'zbekistonda nechta diniy konfessiya qayd etilgan?", ["16", "5", "130", "88"], "Islom, xristianlik, yahudiylik va boshqalar."),
        mcq("Toshkent Islom universiteti qachon ochildi?", ["1999-yil", "1991-yil", "2007-yil", "2017-yil"], "Dunyoviy fanlar ham o'qitilgan."),
        mcq("Imom Buxoriy xalqaro ilmiy-tadqiqot markazi qaysi shaharda?", ["Samarqand", "Buxoro", "Toshkent", "Termiz"], "2017-yilda tashkil etilgan."),
        mcq("Din ishlari bo'yicha qo'mita qachon tuzildi?", ["1992-yil", "1998-yil", "2005-yil", "2014-yil"], "Vazirlar Mahkamasi qoshida."),
    ], terms=[
        ("Konfessiya", "diniy e'tiqod, mazhab"),
        ("Missionerlik", "boshqa din vakillarini o'z diniga o'tkazishga urinish"),
        ("Seminariya", "xristian ruhoniylarini tayyorlaydigan o'quv yurti"),
        ("Tolerantlik", "boshqacha fikr va e'tiqodga sabr-toqat"),
    ], dates=[
        ("1991-yil", "vijdon erkinligi haqidagi qonun"),
        ("1999-yil", "Toshkent Islom universiteti"),
        ("2017-yil", "Islom madaniyati markazi haqidagi qaror"),
    ]),
]
