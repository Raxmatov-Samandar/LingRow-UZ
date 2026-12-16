"""8-sinf «O'zbekiston tarixi» (2023) — 7, 8-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Darslikdagi "Jaloliddin Rumiy Sulton Takishning nabirasi, Manguberdi bilan yaqin qarindosh" degan da'vo
ilmiy manbalarda tasdiqlanmagan — matnga kiritilmadi.
"""
from helpers import mcq, tf, topic

CHAPTER = "II bo'lim. Chig'atoy ulusi"

TEXT = {
    7: [
        "## Ulusning ikkiga bo'linishi",
        "Chig'atoy ulusiga shimolda Yettisuvdan janubda Amudaryogacha, g'arbda Xorazm janubidan sharqda Sharqiy Turkistongacha bo'lgan yerlar kirgan. Aholining ko'pchiligi turkiylar bo'lsa-da, umumiy holda mo'g'ullar deb atalgan. Qozonxon hokimiyatni markazlashtirmoqchi bo'lganda turk-mo'g'ul amirlari unga qarshi chiqdi. 1345-yil kuzida amir Qazag'on qo'shin to'plab, birinchi jangda yengildi, ammo qattiq qishda Qozonxon qo'shinining otlari qirilib ketgach, ikkinchi jangda xonni mag'lub etdi. Shu bilan Movarounnahrda chig'atoy xonlarining haqiqiy hukmronligi tugadi: davlatni \"ulus amiri\" boshqarib, chingiziylardan biri faqat nomigagina taxtga o'tqazila boshlandi. Qazag'on boshlagan bu an'ana tarixga \"qo'g'irchoq xon\", \"soxta xon\" tushunchalarini olib kirdi; u avval O'qtoy naslidan Donishmandchani, keyin Chig'atoy naslidan Bayonqulini taxtga ko'tardi. Tarixchi Muiniddin Natanziy Qazag'on davrini adolatli davr sifatida ta'riflagan.",
        "Qazag'on o'limidan keyin uning o'g'li Abdullohning qattiqqo'l siyosati amirlar isyoniga sabab bo'ldi: barlos urug'idan Hoji Barlos boshchiligidagi amirlar uni taxtdan ag'dardi va Movarounnahrda boshboshdoqlik avj oldi. 1348-yilda ulusning sharqiy qismida Tug'luq Temur hukmdor bo'ldi va Chig'atoy ulusi rasman ikkiga bo'lindi. Har ikki qismda ham xonlar amirlarga qaram edi.",
        "## Soliqlar va ijtimoiy hayot",
        "Urushlar va talonchilik xalqni holdan toydirgach, ulug' xoqon Munke soliq va hashar ishlarini tartibga soluvchi yorliq chiqardi: yom (pochta bekati)larda ishlatiladigan otlar soni belgilandi, elchilarga aholidan ortiqcha oziq-ovqat va yem olish taqiqlandi. Soliq tizimini Mahmud Yalavoch ishlab chiqqan: hunarmand va savdogarlar \"tamg'a\", chorvadorlar \"qopchur\", dehqonlar \"kalon\" solig'ini to'lagan; ko'chmanchilar mahsulot shaklida \"shulen\" to'lagan, yana bir soliq yilda bir marta hukmdorni sharaflash uchun yig'ilgan. Xalq ham ulus xonlariga, ham mahalliy hukmdorlarga soliq to'lardi; soliqlar ko'pincha barot (ijara) tarzida oldindan yig'ilib, keyin aholidan ortig'i bilan undirilgan. Bunday og'ir sharoitda vaqf xonaqohlari kambag'al va musofirlarni ovqat bilan ta'minlab, ijtimoiy himoya maskani bo'lgan. Boshqalarning yerida ishlagan dehqonlar \"kadivar\", bog' va polizda ishlaganlar \"bog'bon\" va \"muzori\" deb atalgan.",
        "## Ma'naviy turmush",
        "Mo'g'ullar istilosi ilm-fan va madaniyatga og'ir zarba berdi, ammo XIII asr ikkinchi yarmidan ular asta tiklana boshladi. Kubraviya tariqati keng yoyildi; Munke xonning onasi Buxoroda qurdirgan \"Xoniya\" madrasasiga Sayfiddin Boxarziy mudarris qilib tayinlandi. Muborakshoh, keyin Tarmashirinning islomni qabul qilishi bilan islom mo'g'ul xonlarining diniga aylandi. Boshlang'ich ta'lim masjid maktablarida taxminan besh yil davom etgan: o'g'il bolalarga imomlar, qizlarga otinlar dars bergan. Madrasalarda 10 yoshdan 40 yoshgacha bo'lgan talabalar 7–12 yil o'qigan. Mo'g'ullarda yozuv bo'lmagani uchun Chingizxon uyg'ur yozuvini qabul qilgan; saroyda farmonlarni yozgan uyg'ur kotiblari \"baxshi\" deb atalgan. Keyinchalik uyg'ur yozuvi o'rnini arab yozuvi egalladi. Buxoroda \"Xoniya\" va \"Mas'udiya\", Urganchda Qutlug' Temur qurdirgan madrasalar ishlagan.",
    ],
    8: [
        "## Adabiyot",
        "Chig'atoy ulusi davrida ilm-fan qo'shni o'lkalarga nisbatan sustroq rivojlangan bo'lsa-da, adabiyot, tafsir, hadis va tarixnavislik o'sib bordi. Bu davrda Jaloliddin Rumiy (1207–1272), Sa'diy Sheroziy va Amir Xusrav Dehlaviy (1253–1325) jahon adabiyotida keng tanildi. Asli balxlik Jaloliddin Rumiy arab, fors va turkiy tillarda ijod qilgan, umrining ko'p qismini Rumda (Kichik Osiyoda) o'tkazgani uchun Rumiy nisbasini olgan. U Halab, Damashq va Bag'dod madrasalarida o'qib, tasavvuf shoiri va faylasufi sifatida mashhur bo'ldi va 36 ming baytli \"Masnaviyi ma'naviy\" dostonini yaratdi. Rumiy haqidagi bir hikoyatda u bolaga shirinlik yemaslikni maslahat berishdan oldin o'zi bu odatdan voz kechgani aytiladi — donishmand boshqalarni o'zi bosmagan yo'lga undamaydi.",
        "Sa'diy Sheroziy \"Guliston\" va \"Bo'ston\" asarlari bilan shuhrat qozongan. U 20 yil davomida Kichik Osiyo, Misr, Xuroson, Hindiston bo'ylab sayohat qilgan, asarlarida Vatanga muhabbat, insonparvarlik va hukmdorlarni adolatga chaqirish g'oyalari yetakchi. Ota-bobosi Keshdan mo'g'ul bosqinidan qochib Hindistonga borgan Amir Xusrav Dehli saroyida yashab, \"Xamsa\" va boshqa asarlarni yozgan.",
        "## Tarixnavislik",
        "XIII asr ikkinchi yarmidan tarixnavislik rivojlandi: Juzjoniy, Alouddin Otamalik Juvayniy, Fazlulloh Rashiduddin va Shihobiddin Nasaviy mo'g'ullar istilosi haqida muhim tarixiy asarlar yozdi.",
        "## Pahlavon Mahmud, Rabg'uziy va Naqshband",
        "Faylasuf va ruboiynavis Pahlavon Mahmud (1247–1326) olim, shoir, kuragi yerga tegmagan polvon va po'stindo'z hunarmand bo'lgan. Mukofot va daromadini yetim-yesir va kambag'allarga ulashgani uchun xalq uni saxovatli va adolatli inson sifatida hurmat qilgan, \"Puryovaliy\" — polvonlar boshlig'i deb atagan; maqbarasi Xivada joylashgan. Turkiy tilda ijod qilgan Nosiriddin Rabg'uziy 1309-yilda mo'g'ul beklaridan biri To'qbug'aning iltimosi bilan \"Qisasi Rabg'uziy\" asarini yozdi; 72 qismli bu asarda payg'ambarlar qissalari, rivoyat va hikoyatlar bayon etilgan. Naqshbandiya tariqati asoschisi Bahouddin Naqshband (1318–1389) halol mehnat bilan kun ko'rish g'oyasini targ'ib qilgan. Uning shiori — \"Dil ba yoru dast ba kor\" (\"Ko'ngling Allohda, qo'ling ishda bo'lsin\"). Yoshligida matoga naqsh solish hunari bilan shug'ullangani uchun Naqshband laqabini olgan, hukmdorlardan uzoq yurib, topganini muhtojlarga ulashgan.",
    ],
}

TOPICS = [
    topic(7, "Chig'atoy ulusining ikki qismga bo'linishi va ijtimoiy-iqtisodiy hayot", TEXT[7], [
        tf("Amir Qazag'on chingiziylarni nomigagina taxtga o'tqazish an'anasini boshlagan.", "T", "\"Qo'g'irchoq xon\" tushunchasi shundan kelib chiqqan."),
        tf("Chig'atoy ulusi 1348-yilda Tug'luq Temur hokimiyatga kelgach rasman ikkiga bo'lingan.", "T", "U ulusning sharqiy qismida hukmdor bo'lgan."),
        tf("Chig'atoy ulusida soliq tizimini Kebekxon ishlab chiqqan.", "F", "Uni Mahmud Yalavoch ishlab chiqqan."),
        tf("Mo'g'ullar Chingizxon davridan boshlab arab yozuvidan foydalangan.", "F", "Chingizxon uyg'ur yozuvini qabul qilgan."),
        mcq("Dehqonlar to'laydigan soliq qanday atalgan?", ["Kalon", "Tamg'a", "Qopchur", "Shulen"], "Tamg'a — hunarmand va savdogarlar, qopchur — chorvadorlar solig'i."),
        mcq("Yom nima?", ["Pochta bekati", "Soliq turi", "Madrasa", "Harbiy birlik"], "Choparlar ot almashtiradigan yo'l bekati."),
        mcq("Abdullohni taxtdan ag'dargan amirlarga kim boshchilik qilgan?", ["Hoji Barlos", "Amir Qazag'on", "Tug'luq Temur", "Qozonxon"], "Barlos urug'idan Hoji Barlos."),
        mcq("Saroyda farmon yozgan uyg'ur kotiblari qanday atalgan?", ["Baxshi", "Kadivar", "Muzori", "Yasovul"], "Baxshi."),
    ], terms=[
        ("Ulus amiri", "chig'atoy xonlari o'rniga amalda davlatni boshqargan amir"),
        ("Qo'g'irchoq (soxta) xon", "nomigagina taxtga o'tqazilgan chingiziy"),
        ("Tamg'a, qopchur, kalon, shulen", "Chig'atoy ulusidagi soliqlar"),
        ("Yom", "pochta bekati"),
        ("Kadivar", "boshqalar yerida ishlovchi dehqon"),
        ("Baxshi", "saroydagi uyg'ur kotibi"),
    ], dates=[
        ("1345-yil", "Qazag'on Qozonxonga qarshi chiqdi"),
        ("1348-yil", "Tug'luq Temur sharqda hukmdor bo'ldi"),
    ], people=[
        ("Amir Qazag'on", "ulus amiri, Qozonxonni yenggan"),
        ("Tug'luq Temur", "sharqiy qismning hukmdori"),
        ("Hoji Barlos", "barlos amiri"),
        ("Sayfiddin Boxarziy", "kubraviya shayxi, Xoniya madrasasi mudarrisi"),
    ]),

    topic(8, "XIII asr – XIV asr birinchi yarmida ilm-fan", TEXT[8], [
        tf("\"Masnaviyi ma'naviy\" dostonini Jaloliddin Rumiy yaratgan.", "T", "36 ming baytli doston."),
        tf("\"Guliston\" va \"Bo'ston\" asarlari Amir Xusrav Dehlaviyga tegishli.", "F", "Ular Sa'diy Sheroziyning asarlari."),
        tf("Pahlavon Mahmud po'stindo'z hunarmand ham bo'lgan.", "T", "U shoir, faylasuf va polvon ham edi."),
        tf("Bahouddin Naqshband saroyda bosh vazir bo'lib ishlagan.", "F", "U hukmdorlardan o'zini uzoq tutgan."),
        mcq("\"Qisasi Rabg'uziy\" qaysi yili yozilgan?", ["1309-yil", "1258-yil", "1370-yil", "1220-yil"], "Nosiriddin To'qbug'aning iltimosiga ko'ra."),
        mcq("\"Dil ba yoru dast ba kor\" shiori kimga tegishli?", ["Bahouddin Naqshband", "Najmiddin Kubro", "Pahlavon Mahmud", "Sa'diy Sheroziy"], "Naqshbandiya tariqati asoschisi."),
        mcq("Jaloliddin Rumiy asli qaysi shahardan bo'lgan?", ["Balx", "Buxoro", "Sheroz", "Kesh"], "Asli balxlik, umrining ko'p qismi Rumda o'tgan."),
        mcq("Pahlavon Mahmudning xalq bergan nomi qaysi?", ["Puryovaliy", "Balogardon", "Rumiy", "Dehlaviy"], "Polvonlar boshlig'i."),
    ], terms=[
        ("Tasavvuf", "islomdagi ma'naviy-axloqiy ta'limot"),
        ("Tariqat", "tasavvufdagi yo'nalish, maktab"),
        ("Ruboiy", "to'rt misrali she'r"),
        ("Tarixnavislik", "tarix asarlarini yozish"),
    ], dates=[
        ("1207–1272-yillar", "Jaloliddin Rumiy"),
        ("1247–1326-yillar", "Pahlavon Mahmud"),
        ("1309-yil", "\"Qisasi Rabg'uziy\" yozildi"),
        ("1318–1389-yillar", "Bahouddin Naqshband"),
    ], people=[
        ("Jaloliddin Rumiy", "tasavvuf shoiri, \"Masnaviy\" muallifi"),
        ("Sa'diy Sheroziy", "\"Guliston\" va \"Bo'ston\" muallifi"),
        ("Amir Xusrav Dehlaviy", "Dehlida ijod qilgan shoir"),
        ("Pahlavon Mahmud", "shoir, polvon, hunarmand"),
        ("Nosiriddin Rabg'uziy", "\"Qisasi Rabg'uziy\" muallifi"),
        ("Bahouddin Naqshband", "naqshbandiya tariqati asoschisi"),
    ]),
]
