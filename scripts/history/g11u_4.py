"""11-sinf «O'zbekiston tarixi» (2025, A. Zamonov, O. Abdimo'minov, I. Bobojonov) — 14–16-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan."""
from helpers import mcq, tf, topic

CHAPTER = "4-bob. Ma'naviy va madaniy taraqqiyot"

TEXT = {
    14: [
        "## Merosga yangi munosabat",
        "Sovet davrida ko'p tarixiy shaxslar qoralangan yoki unutilgan edi. Mustaqillikdan keyin ularning nomi qayta tiklandi. 1994-yilda Respublika Ma'naviyat va ma'rifat markazi tuzildi. U targ'ibot ishlarini olib boradi va \"Tafakkur\" jurnalini chiqaradi. 2011-yilda Toshkentda Alisher Navoiy nomidagi Milliy kutubxonaning yangi binosi ochildi.",
        "## Navoiy va Ulug'bek",
        "1991-yilda Alisher Navoiyning 550 yilligi nishonlandi, Toshkentda uning haykali o'rnatildi. 1994-yil \"Mirzo Ulug'bek yili\" deb e'lon qilindi. Olimning 600 yilligi YUNESKO qarorgohida ham nishonlandi.",
        "## Amir Temur",
        "Sovet tarixchilari Amir Temurni faqat bosqinchi sifatida ko'rsatardi. 1993-yilda Toshkent markazida uning haykali qo'yildi. 1996-yilda 660 yillik yubileyi o'tkazildi, \"Temur tuzuklari\" nashr etildi va Temuriylar tarixi davlat muzeyi ochildi.",
        "## Xotira va qatag'on qurbonlari",
        "1999-yildan 9-may Xotira va qadrlash kuni sifatida nishonlanadi. 31-avgust — Qatag'on qurbonlarini yod etish kuni. Toshkentda \"Shahidlar xotirasi\" majmuasi va qatag'on qurbonlari muzeyi bor. 2020-yilda Ikkinchi jahon urushi qatnashchilariga bag'ishlangan \"G'alaba bog'i\" ochildi.",
        "## Jadidlar merosi",
        "Jadidlar XX asr boshida yangi maktab, teatr va gazetalar ochgan ma'rifatparvarlar edi. Ularning ko'pi qatag'on qilingan. Abdulla Qodiriy va Cho'lpon \"Mustaqillik\" ordeni bilan taqdirlandi. 2020-yilda Behbudiy, Avloniy va Munavvar qori ham o'limidan keyin ordenga sazovor bo'ldi. 2024-yildan \"Jadid\" gazetasi chiqadi.",
    ],
    15: [
        "## Navro'zning qaytishi",
        "Navro'z \"yangi kun\" degani. Uning tarixi uch ming yildan oshadi. Sovet davrida u diniy bayram deb taqiqlangan, ammo xalq uni yashirincha nishonlagan. 1990-yilda Navro'z umumxalq bayrami, 21-mart dam olish kuni bo'ldi. 2009-yilda YUNESKO uni nomoddiy madaniy meros ro'yxatiga kiritdi. 2010-yilda BMT 21-martni Xalqaro Navro'z kuni deb e'lon qildi.",
        "## Boshqa milliy qadriyatlar",
        "Hashar, mahalla, keksalarga hurmat va mehmondo'stlik an'analari qadrlandi. Navro'zda sumalak pishiriladi, ko'chat ekiladi, bemorlar holidan xabar olinadi.",
        "## Diniy qadriyatlar",
        "Sovet davrida hajga yiliga sanoqli odam borardi. 1990-yildan bu imkoniyat kengaydi. 1999-yilda Toshkent islom universiteti ochildi. Toshkentdagi Hazrati Imom majmuasi 2007-yilda ta'mirlandi. U yerda xalifa Usmon davriga nisbat beriladigan qadimiy Qur'on saqlangan. Marg'inoniy, Moturidiy va boshqa allomalarning yubileylari o'tkazildi.",
        "## Madaniyat poytaxtlari",
        "Islom dunyosining madaniyat tashkiloti Toshkentni 2007-yilda, Buxoroni 2020-yilda Islom madaniyati poytaxti deb e'lon qildi. 2024-yilda Xiva islom dunyosining turizm poytaxti bo'ldi.",
        "## Islom sivilizatsiyasi markazi",
        "Toshkentda qurilgan bu markazning gumbazi 65 metr balandlikda. Qurilish haqidagi qaror 2017-yilda qabul qilingan, poydevor 2018-yilda qo'yilgan. U yerda muzey, kutubxona va ilmiy markaz joylashgan. Ko'rgazmalar Birinchi va Ikkinchi Renessans davri, XX asr va bugungi O'zbekiston haqida hikoya qiladi. Qadimiy qo'lyozmalar shu yerda tiklanadi va o'rganiladi.",
    ],
    16: [
        "## Teatr va kino",
        "Mustaqillik yillarida viloyatlarda yangi teatrlar ochildi. 2001-yilda Hamza nomidagi teatrga Milliy teatr maqomi berildi. 2015-yilda Navoiy nomidagi opera va balet teatri ta'mirdan chiqdi. 2018-yilda \"Turon\" harbiy teatri tuzildi. 2021-yilda Toshkent xalqaro kinofestivali \"Ipak yo'li durdonasi\" nomi bilan qayta tiklandi.",
        "## Musiqa va raqs",
        "Maqom va baxshichilik san'ati qo'llab-quvvatlandi. Samarqandda \"Sharq taronalari\" xalqaro festivali o'tkaziladi. 1996-yildan \"O'zbekiston — Vatanim manim\" qo'shiq tanlovi bo'lgan. 2002-yilda O'zbekiston davlat konservatoriyasi uchun yangi bino qurildi. 2020-yilda Davlat xoreografiya akademiyasi tashkil etildi. Munojot Yo'lchiyeva mumtoz qo'shiqlarni dunyoga tanitdi.",
        "## Tasviriy san'at",
        "1997-yilda Badiiy akademiya tuzildi. Akmal Nur, Javlon Umarbekov kabi rassomlar, Ilhom Jabborov kabi haykaltaroshlar tarix va xalq hayotini tasvirladi. Hunarmandlar \"Hunarmand\" uyushmasiga birlashdi.",
        "## Adabiyot",
        "Nasrda O'tkir Hoshimov, Said Ahmad, Tohir Malik, she'riyatda Abdulla Oripov, Erkin Vohidov, Halima Xudoyberdiyeva va Muhammad Yusuf mashhur bo'ldi. Pirimqul Qodirov va Odil Yoqubov tarixiy romanlar yozgan. 2020-yilda Toshkentda atoqli shoir va yozuvchilarning haykallari qo'yilgan Adiblar xiyoboni ochildi.",
        "## Muzeylar",
        "1996-yilda Temuriylar tarixi va Olimpiya shon-shuhrati muzeylari, 2002-yilda Qatag'on qurbonlari xotirasi va Termiz arxeologiya muzeylari ochildi. 2020-yilda \"Shon-sharaf\" muzeyi ish boshladi. 2025-yilda O'zbekiston Milliy muzeyi qurilishi boshlandi. 18-may — Xalqaro muzeylar kuni.",
    ],
}

TOPICS = [
    topic(14, "Ma'naviy va tarixiy merosga munosabat. Buyuk ajdodlar xotirasining tiklanishi", TEXT[14], [
        tf("1996-yilda Amir Temurning 660 yilligi nishonlangan.", "T", "Muzey ham ochilgan."),
        tf("Sovet davrida Amir Temur milliy qahramon deb ulug'langan.", "F", "Faqat bosqinchi sifatida ko'rsatilgan."),
        tf("9-may — Xotira va qadrlash kuni.", "T", "1999-yildan."),
        tf("\"Jadid\" gazetasi 1991-yildan chiqadi.", "F", "2024-yildan."),
        mcq("1994-yil kimning yili deb e'lon qilindi?", ["Mirzo Ulug'bek", "Amir Temur", "Alisher Navoiy", "Bobur"], "600 yilligi munosabati bilan."),
        mcq("Qatag'on qurbonlarini yod etish kuni qachon?", ["31-avgust", "9-may", "21-mart", "8-dekabr"], "Toshkentda muzey ham bor."),
        mcq("\"G'alaba bog'i\" nimaga bag'ishlangan?", ["Ikkinchi jahon urushi qatnashchilariga", "Sportchilarga", "Kosmonavtlarga", "Temuriylarga"], "2020-yilda ochilgan."),
        mcq("Qaysi ijodkor \"Mustaqillik\" ordeni bilan taqdirlangan?", ["Cho'lpon", "Firdavsiy", "Bedil", "Aytmatov"], "Abdulla Qodiriy bilan birga."),
    ], terms=[
        ("Jadidlar", "XX asr boshidagi ma'rifatparvarlar harakati vakillari"),
        ("Qatag'on", "begunoh odamlarni ommaviy jazolash"),
        ("Yubiley", "muhim sananing tantanali nishonlanishi"),
    ], dates=[
        ("1991-yil", "Navoiyning 550 yilligi"),
        ("1996-yil", "Amir Temurning 660 yilligi"),
        ("2020-yil 9-may", "\"G'alaba bog'i\""),
    ], people=[
        ("Alisher Navoiy", "buyuk shoir va davlat arbobi"),
        ("Mahmudxo'ja Behbudiy", "jadidlar yetakchisi"),
        ("Abdulla Qodiriy", "o'zbek romanchiligi asoschisi"),
    ]),

    topic(15, "Milliy va diniy qadriyatlarning qayta tiklanishi", TEXT[15], [
        tf("Navro'z sovet davrida taqiqlangan.", "T", "Diniy bayram deb hisoblangan."),
        tf("Navro'z 1999-yilda umumxalq bayrami bo'lgan.", "F", "1990-yilda."),
        tf("Buxoro 2020-yilda Islom madaniyati poytaxti bo'lgan.", "T", "Toshkent 2007-yilda."),
        tf("Islom sivilizatsiyasi markazi Samarqandda joylashgan.", "F", "Toshkentda."),
        mcq("YUNESKO Navro'zni nomoddiy merosga qachon kiritdi?", ["2009-yil", "1990-yil", "2020-yil", "1999-yil"], "BMT 2010-yilda Xalqaro Navro'z kunini belgilagan."),
        mcq("Hazrati Imom majmuasida nima saqlangan?", ["Qadimiy Qur'on", "Oltin taxt", "Ulug'bek asboblari", "Davlat bayrog'i"], "Usmon mus'hafi."),
        mcq("2024-yilda islom dunyosining turizm poytaxti qaysi shahar bo'ldi?", ["Xiva", "Nukus", "Andijon", "Navoiy"], "Islom hamkorlik tashkiloti e'lon qilgan."),
        mcq("\"Navro'z\" so'zi nimani bildiradi?", ["Yangi kun", "Katta toy", "Uzun tun", "Sariq gul"], "Bahor bayrami."),
    ], terms=[
        ("Qadriyat", "xalq uchun muhim va aziz narsa yoki an'ana"),
        ("Nomoddiy madaniy meros", "bayram, san'at va hunar kabi an'analar"),
        ("Mus'haf", "Qur'onning qo'lyozma nusxasi"),
    ], dates=[
        ("1990-yil", "Navro'z umumxalq bayrami bo'ldi"),
        ("1999-yil", "Toshkent islom universiteti"),
        ("2009-yil", "Navro'z YUNESKO ro'yxatida"),
    ]),

    topic(16, "Madaniyat va san'at taraqqiyoti", TEXT[16], [
        tf("\"Turon\" — harbiy teatr.", "T", "2018-yilda tuzilgan."),
        tf("Badiiy akademiya 2020-yilda ochilgan.", "F", "1997-yilda."),
        tf("Adiblar xiyobonida yozuvchi va shoirlar haykallari bor.", "T", "Toshkentda."),
        tf("Munojot Yo'lchiyeva mashhur rassom.", "F", "Mumtoz qo'shiqlar ijrochisi."),
        mcq("Samarqandda qaysi musiqa festivali o'tadi?", ["\"Sharq taronalari\"", "\"Ipak yo'li durdonasi\"", "\"Umid nihollari\"", "\"Atlas bayrami\""], "Xalqaro festival."),
        mcq("\"Ipak yo'li durdonasi\" nima?", ["Kinofestival", "Teatr", "Muzey", "Gazeta"], "2021-yilda qayta tiklangan."),
        mcq("Tarixiy romanlar yozgan adib kim?", ["Pirimqul Qodirov", "Ilhom Jabborov", "Akmal Nur", "Bahodir Yo'ldoshev"], "\"Yulduzli tunlar\" muallifi."),
        mcq("Milliy teatr maqomi 2001-yilda qaysi teatrga berildi?", ["Hamza nomidagi", "Navoiy nomidagi", "\"Ilhom\"", "\"Turon\""], "Drama teatri."),
    ], terms=[
        ("Maqom", "Sharq mumtoz musiqa san'ati"),
        ("Baxshi", "doston kuylovchi xalq san'atkori"),
        ("Konservatoriya", "oliy musiqa o'quv yurti"),
    ], dates=[
        ("1997-yil", "Badiiy akademiya"),
        ("2001-yil", "Milliy teatr maqomi"),
        ("2020-yil", "Adiblar xiyoboni; \"Shon-sharaf\" muzeyi"),
    ], people=[
        ("O'tkir Hoshimov", "yozuvchi"),
        ("Erkin Vohidov", "O'zbekiston xalq shoiri"),
        ("Munojot Yo'lchiyeva", "mumtoz qo'shiqlar ijrochisi"),
    ]),
]
