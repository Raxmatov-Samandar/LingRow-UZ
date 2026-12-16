"""8-sinf «O'zbekiston tarixi» (2023) — 19, 20-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar: darslikdagi "dunyodagi ikkinchi globus", "50 metrli quyosh soati" kabi tasdiqlanmagan da'volar
kiritilmadi; yil uzunligi raqamlari manbalarda turlicha talqin qilingani uchun umumiy bayon qilindi;
Ali Qushchining Istanbulda rasadxona qurgani tasdiqlanmagan — u yerda dars bergani yozildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "III bo'lim. Amir Temur va temuriylar davri"

TEXT = {
    19: [
        "## Movarounnahr hukmdori",
        "Mirzo Ulug'bek (asl ismi Muhammad Tarag'ay) 1394-yil 22-martda Sultoniya shahrida Shohrux va Gavharshod begim oilasida tug'ilgan. 1409-yilda Shohrux 15 yoshli o'g'lini Movarounnahr va Turkistonga hokim qilib tayinladi; dastlab uning hokimiyati Samarqand, Buxoro va Nasaf bilan cheklangan edi. 1425-yilda u Mo'g'ulistonga yurib, Issiqko'l yaqinida g'alaba qozondi. Shu yurishda har bir jangchiga tunda besh joyda gulxan yoqishni buyurib, qo'shinni ko'p qilib ko'rsatgan — bu usul \"arg'ay o't\" deb ataladi. G'alaba xotirasi Jizzax yaqinidagi Ilono'tdi darasida qoyatoshga bitilgan. Yurishdan keltirilgan nefrit toshdan Amir Temur qabri uchun qabrtosh yasaldi.",
        "## Taxt uchun kurash va fojia",
        "1447-yilda Shohrux vafot etgach, Hirot taxtini nabirasi Alouddavla egalladi va temuriylar orasida yana kurash boshlandi. 1448-yilda Ulug'bek va o'g'li Abdullatif Tarnob yaqinida Alouddavlani yengib, Hirotni oldi. Ulug'bek Amir Temur davridagi tamg'a solig'ini tiklab, yer solig'ini kamaytirgan edi; bu boy mulkdorlarga yoqmadi. Ular Abdullatifni otasiga qarshi gij-gijladi. 1449-yil oktyabrida Damashq qishlog'i yaqinidagi jangda Ulug'bek yengildi, Samarqand darvozalari uning oldida yopildi va u taslim bo'ldi. Abdullatif uni hajga jo'natdi, ammo yo'lda 55 yoshli Ulug'bek fojiali tarzda o'ldirildi. Abdullatifning o'zi olti oydan keyin, 1450-yil mayida o'ldirildi; uning hukmronligi boshlanishi bilan tamg'a solig'i bekor qilingan edi.",
        "## Samarqand — ilm markazi",
        "Ulug'bek Buxoro (1417), Samarqand (1420) va G'ijduvonda (1433) madrasalar qurdirdi. Buxorodagi madrasa peshtoqiga ilm olish har bir musulmon erkak va ayolga farz ekanligi haqidagi hadis yozilgan. Samarqandda Registon maydoni shakllandi, Go'ri Amir va Shohizinda majmualari qurilishi yakunlandi. 100 dan ortiq olim Samarqandga to'plandi: \"zamonasining Aflotuni\" Qozizoda Rumiy, G'iyosiddin Jamshid Koshiy, keyinroq Ali Qushchi. 1420-yil sentyabrida Ulug'bek madrasasida 90 olim va talaba ishtirokida birinchi dars o'tildi. 1428–1429-yillarda Ko'hak tepaligida 31 metr balandlikdagi rasadxona qurildi; uning ichi koinot va yer tasvirlari bilan bezatilgani uchun xalq uni \"Naqshi jahon\" deb atagan. Rasadxonadagi ulkan sekstant Sharqdagi eng katta o'lchov asbobi bo'lgan, qoshida boy kutubxona ishlagan.",
        "## Ilmiy meros",
        "Ulug'bekdan to'rt asar qolgan: astronomiyaga oid \"Ziji jadidi Ko'ragoniy\", \"Bir daraja sinusini aniqlash haqida risola\", \"Risolayi Ulug'bek\" va \"Tarixi arba' ulus\" (To'rt ulus tarixi). \"Zij\"da 1018 yulduzning o'rni aniqlangan va 683 geografik joyning koordinatalari berilgan. Samarqand olimlari yil uzunligini, π sonini va sin 1° ni o'z davri uchun juda yuqori aniqlikda hisoblagan. Ulug'bek o'limidan keyin olimlar turli o'lkalarga tarqaldi: Ali Qushchi Istanbulga borib dars berdi va \"Zij\" Turkiya orqali Yevropaga yetib bordi. 1638-yilda Oksford professori Jon Grivs \"Zij\" nusxasini Angliyaga olib ketdi, 1648–1650-yillarda uning qismlari nashr etildi.",
    ],
    20: [
        "## Nasabi va yo'li",
        "Sulton Husayn Mirzo (1438–1506) Umarshayx Mirzoning evarasi bo'lib, onasi Feruzabegim orqali Mironshohga ham borib taqaladi — Bobur uni \"ikki tomonlama ulug'\" deb ta'riflagan. U yoshligida Abulqosim Bobur saroyida xizmat qildi, keyin Abu Said Mirzo qamog'idan onasi tufayli qutuldi. 1458-yilda 300 kishilik qo'shin bilan Niso va Astrobodni oldi, 1463–1464-yillarda Urganch, Xiva va Hazoraspni egalladi. 1469-yilda Abu Said halok bo'lgach, Hirotni qo'lga kiritib Xuroson hukmdori bo'ldi. U do'sti Alisher Navoiyni Samarqanddan chaqirib, muhrdor qildi; Navoiy unga \"Hiloliya\" qasidasini bag'ishladi. 1470-yilda Yodgor Muhammad Mirzo poytaxtni egallaganda Navoiyning tadbirkorligi bilan u qo'lga olindi.",
        "## Hukmronlikning so'nggi yillari",
        "Sulton Husayn Xorazm, Seyiston, Qandahor, Balx va G'aznagacha bo'lgan yerlarni boshqardi. Biroq umrining oxirida mayxo'rlikka berilib, saroyda fitna kuchaydi: uning mastligidan foydalanib, sevimli nabirasi Mo'min Mirzoni qatl etish haqidagi farmonga muhr bostirishdi. Bu voqea o'g'li Badiuzzamon bilan nizoga sabab bo'lib, davlatni zaiflashtirdi. Sulton Husayn 1506-yil bahorida vafot etdi, 1507-yilda Hirotni shayboniylar egalladi.",
        "## Usmoniylar bilan munosabat",
        "Sulton Husayn Amir Temur an'analarini davom ettirib, Usmoniylar bilan yaqin aloqa o'rnatishga intildi. Istanbuldagi To'pqopi muzeyida uning 1474-yilgi farmoni saqlanadi: unda Usmoniy elchi Pahlavon Muhammadni Xurosondan Istanbulgacha yo'lda qo'riqlash buyurilgan. U ham farmonlarini Temur kabi \"so'zimiz\" iborasi bilan boshlagan.",
        "## Hirot — madaniyat markazi",
        "Sulton Husayn davrida Xurosonda yuzlab karvonsaroy, rabot, ko'prik, madrasa, shifoxona, yetimxona qurildi, kanallar qazildi. Hirot Sharqning ilm, adabiyot, musiqa, xattotlik va miniatyura markaziga aylandi. Sulton Husayn turkiy tilda yozishni rag'batlantirgan, o'zi \"Husayniy\" taxallusi bilan she'rlar yozgan. Undan devon va Navoiyga bag'ishlangan \"Risola\" qolgan; \"Risola\"ni 1945-yilda turk olimi Ismoil Hikmat topgan. Navoiy \"Majolis un-nafois\" tazkirasining sakkizinchi majlisini to'liq Husayniy ijodiga bag'ishlagan.",
    ],
}

TOPICS = [
    topic(19, "Mirzo Ulug'bek", TEXT[19], [
        tf("Ulug'bekning asl ismi Muhammad Tarag'ay bo'lgan.", "T", "Ulug'bek — laqabi."),
        tf("Ulug'bek 1409-yilda Movarounnahr hokimi etib tayinlangan.", "T", "15 yoshida."),
        tf("Ulug'bekni Alouddavla jangda o'ldirgan.", "F", "U o'g'li Abdullatifga taslim bo'lgach, hajga ketayotganda o'ldirilgan."),
        tf("Ulug'bek rasadxonasi Registon maydonida qurilgan.", "F", "U Ko'hak tepaligida, Obirahmat anhori bo'yida qurilgan."),
        mcq("\"Ziji jadidi Ko'ragoniy\"da nechta yulduz jadvali bor?", ["1018", "683", "365", "1449"], "1018 yulduz."),
        mcq("Ulug'bek rasadxonasi qachon qurilgan?", ["1428–1429-yillarda", "1417–1420-yillarda", "1394-yilda", "1447-yilda"], "Ko'hak tepaligida."),
        mcq("Qaysi olim \"zamonasining Aflotuni\" deb atalgan?", ["Qozizoda Rumiy", "Ali Qushchi", "G'iyosiddin Koshiy", "Havofiy"], "Qozizoda Rumiy."),
        mcq("\"Zij\" nusxasini Angliyaga olib ketgan olim kim?", ["Jon Grivs", "Tixo Brage", "Yan Geveliy", "Klavixo"], "Oksford professori Jon Grivs, 1638-yilda."),
    ], terms=[
        ("Zij", "astronomik jadvallar to'plami"),
        ("Rasadxona", "osmon jismlarini kuzatish joyi"),
        ("Sekstant", "burchak o'lchaydigan astronomik asbob"),
        ("Arg'ay o't", "qo'shinni ko'p qilib ko'rsatish uchun gulxan yoqish hiylasi"),
        ("Tamg'a", "savdo va hunarmandchilikdan olinadigan soliq"),
    ], dates=[
        ("1394-yil 22-mart", "Ulug'bek tug'ildi"),
        ("1409-yil", "Movarounnahr hokimi"),
        ("1420-yil", "Samarqanddagi madrasa ochildi"),
        ("1425-yil", "Mo'g'ulistonga yurish"),
        ("1428–1429-yillar", "rasadxona qurildi"),
        ("1449-yil", "Ulug'bek halok bo'ldi"),
    ], people=[
        ("Abdullatif", "Ulug'bekning o'g'li"),
        ("Qozizoda Rumiy", "matematik va astronom"),
        ("G'iyosiddin Jamshid Koshiy", "matematik va astronom"),
        ("Ali Qushchi", "Ulug'bekning shogirdi"),
    ]),

    topic(20, "Sulton Husayn Mirzo", TEXT[20], [
        tf("Sulton Husayn Mirzo 1469-yilda Hirotni egallagan.", "T", "Abu Said halok bo'lgach."),
        tf("Sulton Husayn Mirzo \"Husayniy\" taxallusi bilan she'r yozgan.", "T", "Undan devon va \"Risola\" qolgan."),
        tf("Sulton Husayn Mirzo Alisher Navoiyni qamoqqa tashlagan.", "F", "U Navoiyni muhrdor qilib tayinlagan."),
        tf("Sulton Husayn vafotidan keyin Hirotni Usmoniylar egallagan.", "F", "1507-yilda shayboniylar egallagan."),
        mcq("Navoiy Sulton Husaynning taxtga chiqishi munosabati bilan qaysi qasidani taqdim etgan?", ["\"Hiloliya\"", "\"Xamsa\"", "\"Mahbub ul-qulub\"", "\"Lison ut-tayr\""], "\"Hiloliya\"."),
        mcq("Sulton Husayn qaysi temuriyning evarasi?", ["Umarshayx Mirzo", "Shohrux", "Jahongir", "Ulug'bek"], "Umarshayx Mirzoning evarasi."),
        mcq("Uning 1474-yilgi farmoni qayerda saqlanadi?", ["To'pqopi muzeyida", "Luvrda", "Ermitajda", "Hirot muzeyida"], "Istanbuldagi To'pqopi muzeyida."),
        mcq("Mo'min Mirzo kim edi?", ["Sulton Husaynning nabirasi", "Navoiyning o'g'li", "Usmoniy elchi", "Shayboniy sarkarda"], "Badiuzzamonning o'g'li."),
    ], terms=[
        ("Muhrdor", "hukmdor muhrini saqlovchi amaldor"),
        ("Taxallus", "shoirning adabiy nomi"),
        ("Tazkira", "shoirlar haqidagi asar"),
    ], dates=[
        ("1438-yil", "Sulton Husayn tug'ildi"),
        ("1469-yil", "Hirot taxtiga o'tirdi"),
        ("1474-yil", "elchi haqidagi farmon"),
        ("1506-yil", "Sulton Husayn vafot etdi"),
        ("1507-yil", "Hirotni shayboniylar egalladi"),
    ], people=[
        ("Abu Said Mirzo", "temuriy hukmdor"),
        ("Alisher Navoiy", "shoir, Sulton Husaynning do'sti"),
        ("Badiuzzamon", "Sulton Husaynning o'g'li"),
    ]),
]
