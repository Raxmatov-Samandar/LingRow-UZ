"""9-sinf «Jahon tarixi» (2024) — 10–13-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Ivan IV 1547-yilda taxtga o'tirmagan (1533-yildan knyaz), shu yili podsho tojini kiygan. Pyotr I 1682-yildan podsho.
- Rech Pospolitaya bo'linishlari: 1772, 1793 va 1795 (darslikda "1975" — imlo xatosi). Livoniya Rossiyaga
  1721-yilgi Nishtadt sulhi bilan o'tgan.
- AQSH urushida hal qiluvchi taslim bo'lish — 1781-yil, Yorktaun (darslikda 1782).
- Kortes atsteklar poytaxtini "juda tez" emas, ikki yilda, mahalliy ittifoqchilar yordamida olgan (1521).
- Palmares sanalari taxminiy, 1694–1695-yillarda tor-mor etilgan — "XVII asr" deb berildi.
- Gaitidagi qullar qo'zg'oloni 1791-yilda boshlangan, qullik 1793–1794-yillarda bekor qilingan.
- Afrikadagi qurbonlar soni haqidagi hisob-kitoblar (70 mln) ishonchli emas — tushirildi.
- Motsart operasi Milanda 12 emas, 14 yoshida qo'yilgan.
"""
from helpers import mcq, tf, topic

CHAPTER = "II bob. XVI–XVIII asrlarda Yevropa va Amerika mamlakatlari"

TEXT = {
    10: [
        "## Ivan Grozniy davri",
        "XVI asr boshida rus yerlari Moskva atrofida birlashdi. 1547-yilda Ivan IV birinchi bo'lib podsho tojini kiydi. U boyarlar ta'sirini kamaytirib, dvoryanlarga tayandi, 1549-yilda tabaqalar vakillari yig'ini — Zemstvo soborini chaqirdi. 1565–1572-yillarda podsho yerlarning bir qismini oprichnina deb ajratib, raqiblarini terror bilan yo'q qildi. Shu sababli u \"Grozniy\" — dahshatli deb ataldi.",
        "## Notinchlik va Romanovlar",
        "1598-yilda Ryuriklar sulolasi tugadi. Boris Godunovdan keyin podsholar tez-tez almashdi, Polsha qo'shini Moskvani egalladi. 1612-yilda Kuzma Minin va Dmitriy Pojarskiy boshchiligidagi xalq lashkari shaharni ozod qildi. 1613-yilda Mixail Romanov podsho etib saylandi; uning sulolasi 1917-yilgacha hukm surdi.",
        "## Pyotr I va imperiya",
        "Pyotr I muntazam armiya va flot tuzdi, 1703-yilda Sankt-Peterburgga asos soldi. Shimoliy urushda (1700–1721) Shvetsiyani yengib, Rossiya Boltiqqa chiqdi. 1721-yilda Rossiya imperiya deb e'lon qilindi. XVIII asrda krepostnoy zulm kuchaydi, unga qarshi Yemelyan Pugachyov boshchiligida dehqonlar urushi (1773–1775) bo'lib o'tdi.",
        "## Hududning kengayishi",
        "Rossiya 1552-yilda Qozon, 1556-yilda Astraxon xonligini bosib oldi, Sibirga yurdi. 1654-yildan Ukrainaning chap qirg'og'i Rossiya tasarrufiga o'ta boshladi. 1772, 1793 va 1795-yillarda Rossiya, Prussiya va Avstriya Rech Pospolitayani bo'lib oldi.",
        "## Madaniyat",
        "Peterburgda Fanlar akademiyasi ochildi, 1755-yilda Mixail Lomonosov tashabbusi bilan Moskva universiteti tashkil etildi. Ivan Polzunov bug' mashinasi yaratdi, Ivan Kulibin ko'plab ixtirolar qildi. Biroq aholining ko'pi savodsiz edi va mamlakat iqtisodiyotda G'arbdan orqada edi.",
    ],
    11: [
        "## Ingliz mustamlakalari",
        "1607-yilda Virjiniyada Jeymstaun, 1620-yilda Massachusetsda Plimut manzilgohlari paydo bo'ldi. Bu yerlarga puritanlar, yersiz dehqonlar va surgun qilinganlar ko'chib keldi. Hindular yevropaliklar olib kelgan kasalliklar va urushlardan qirildi. Shimolda fermer xo'jaliklari va manufakturalar, janubda esa afrikalik qullar mehnatiga asoslangan plantatsiyalar rivojlandi. XVIII asr o'rtasida umumiy til, bozor va turmush ko'chmanchilarni amerikaliklar millatiga aylantirdi.",
        "## Mustaqillik uchun urush",
        "Britaniya mustamlakalarga savdo cheklovlari va yangi soliqlar joriy qildi. Norozilik belgisi sifatida 1773-yilda Bostonda ingliz choyi dengizga tashlandi — \"Boston choyxo'rligi\". 1774-yilda Filadelfiyada Birinchi Qit'a kongressi yig'ildi, 1775-yilda urush boshlandi va Jorj Vashington bosh qo'mondon bo'ldi. 1776-yil 4-iyulda Tomas Jefferson yozgan Mustaqillik deklaratsiyasi qabul qilindi: unda odamlarning tengligi, yashash va erkinlik huquqi e'lon qilindi.",
        "## G'alaba",
        "Vashington armiyasi yomon qurollangan edi, lekin 1778-yilda Fransiya amerikaliklar bilan ittifoq tuzib, yordam berdi. 1781-yilda Yorktaunda inglizlarning asosiy qo'shini taslim bo'ldi. 1783-yilgi Parij sulhi bilan Britaniya AQSH mustaqilligini tan oldi. Bu urush ayni paytda burjua inqilobi ham edi.",
        "## Konstitutsiya",
        "1787-yil 17-sentabrda Filadelfiyada AQSH Konstitutsiyasi qabul qilindi. U respublika tuzumini, Kongress, prezident va Oliy sud o'rtasida hokimiyat bo'linishini belgiladi. 1789-yilda Jorj Vashington birinchi prezident etib saylandi. Olim va diplomat Benjamin Franklin yashinqaytargichni ixtiro qilgani bilan ham mashhur.",
    ],
    12: [
        "## Bosib olinishi",
        "1519-yilda Ernan Kortes Meksikaga tushib, atsteklarga dushman qabilalar yordamida 1521-yilda ularning poytaxtini egalladi. Fransisko Pisarro 1530-yillarda Andlardagi inklar davlatini qulatdi. O'tochar qurol, otlar va ayniqsa yevropaliklar olib kelgan chechak kabi kasalliklar bosqinchilarga yo'l ochdi. Braziliya Portugaliyaga, qolgan yerlarning ko'pi Ispaniyaga o'tdi.",
        "## Boshqaruv va xo'jalik",
        "Ispan yerlarini qirol nomidan vitse-qirollar va general-kapitanlar boshqardi. Mustamlakalar faqat oltin, kumush, shakar kabi mahsulot manbai hisoblanardi: metropoliya bilan raqobat qilmasligi uchun uzum yetishtirish, ipakchilik va manufakturalar cheklandi, boshqa davlatlar bilan savdo taqiqlandi.",
        "## Hindular va qullar",
        "Hindular konlar va latifundiyalarda majburiy ishlatildi. Og'ir mehnat va kasalliklardan Markaziy Meksikada aholi XVI asrda o'n marta kamaydi. Ishchi kuchi yetishmagani uchun Afrikadan millionlab qullar olib kelindi; ular shakarqamish va paxta plantatsiyalarida ishladi. Jamiyatda yangi guruhlar paydo bo'ldi: metislar (yevropalik va hindu avlodi), mulatlar (yevropalik va afrikalik), sambolar (hindu va afrikalik), shuningdek Amerikada tug'ilgan yevropaliklar — kreollar.",
        "## Ozodlik harakatlari",
        "1511–1512-yillarda Kubada hindular qo'zg'oloniga Atuey boshchilik qildi. XVII asrda Braziliyada qochoq qullar Palmares degan erkin davlat tuzdi, u qariyb bir asr yashadi. Fransuz inqilobi ta'sirida 1791-yilda San-Domingo (Gaiti) qullari ommaviy qo'zg'olon ko'tardi. Bu Lotin Amerikasidagi mustaqillik kurashining boshlanishi edi.",
    ],
    13: [
        "## Ma'rifatparvarlik g'oyalari",
        "XVIII asr Yevropa tarixiga Ma'rifat asri nomi bilan kirdi. Volter, Sharl Monteskyo, Jan Jak Russo, Deni Didro va Adam Smit inson aqli va bilimga ishondi, absolyutizm va cherkov zulmini tanqid qildi. Ular har bir insonga tabiatan yashash, erkinlik va tenglik huquqi berilgan, hokimiyat esa bo'linishi kerak deb hisobladi. Ko'plari jamiyatni inqilob emas, bilim o'zgartiradi deb ishonardi.",
        "## Fan",
        "Fransiyada 1751–1780-yillarda 35 jildli \"Ensiklopediya\" nashr etildi. Isaak Nyuton va Gotfrid Leybnis matematik tahlilni yaratdi, Leybnis ikkilik sanoq tizimini tasvirladi, Leonard Eyler matematikaning ko'p sohalarini rivojlantirdi. Kimyo mustaqil fanga aylandi. Fan ishlab chiqarishga kirib, texnik ixtirolarni tezlashtirdi.",
        "## Adabiyot",
        "Daniel Defo \"Robinzon Kruzo\"da mehnat va irodani ulug'ladi. Jonatan Svift \"Gulliverning sayohati\"da jamiyat illatlarini hajv qildi. Nemis shoiri Iogann Volfgang Gyote \"Faust\" dramasida haqiqat izlagan inson obrazini yaratdi.",
        "## Tasviriy san'at va musiqa",
        "Fransuz rassomlari Fransua Bushe va Antuan Vatto saroy didiga mos nafis asarlar chizdi. Iogann Sebastyan Baxning musiqasi tirikligida yetarli qadrlanmagan. Zalsburgda tug'ilgan Volfgang Amadey Motsart bolaligidan mashhur bo'ldi, \"Figaroning uylanishi\" operasi va \"Rekviyem\"ni yozdi. Lyudvig van Betxoven eshitish qobiliyatini yo'qotsa ham ijodni to'xtatmadi; \"Qahramonona\" simfoniyasini avval Napoleonga bag'ishlab, u imperator bo'lgach, fikridan qaytdi.",
    ],
}

TOPICS = [
    topic(10, "Rossiya — Buyuk knyazlikdan imperiya sari", TEXT[10], [
        tf("Ivan IV 1547-yilda podsho tojini kiygan.", "T", "Undan oldin hukmdorlar buyuk knyaz deyilgan."),
        tf("Romanovlar sulolasi 1613-yildan boshlangan.", "T", "Mixail Romanov saylangan."),
        tf("Shimoliy urushda Shvetsiya g'alaba qozongan.", "F", "Rossiya g'alaba qozonib, Boltiqqa chiqdi."),
        tf("Oprichnina dehqonlarga yer berish islohoti edi.", "F", "U raqiblarga qarshi terror quroli bo'ldi."),
        mcq("Rossiya qachon imperiya deb e'lon qilindi?", ["1721-yil", "1547-yil", "1613-yil", "1703-yil"], "Nishtadt sulhidan keyin."),
        mcq("1773–1775-yillardagi dehqonlar urushiga kim boshchilik qilgan?", ["Yemelyan Pugachyov", "Kuzma Minin", "Dmitriy Pojarskiy", "Boris Godunov"], "Yekaterina II davrida."),
        mcq("Moskva universiteti kimning tashabbusi bilan ochilgan?", ["Mixail Lomonosov", "Ivan Kulibin", "Pyotr I", "Ivan Polzunov"], "1755-yilda."),
        mcq("Qozon xonligi qachon bosib olindi?", ["1552-yil", "1556-yil", "1654-yil", "1721-yil"], "Astraxon esa 1556-yilda."),
    ], terms=[
        ("Boyar", "yirik merosiy yer egasi, rus zodagoni"),
        ("Oprichnina", "Ivan IV ning alohida yerlari va terror siyosati"),
        ("Zemstvo sobori", "tabaqalar vakillari yig'ini"),
        ("Krepostnoylik", "dehqonning yerga va egasiga biriktirilishi"),
    ], dates=[
        ("1547-yil", "Ivan IV — birinchi podsho"),
        ("1613-yil", "Romanovlar sulolasi"),
        ("1700–1721-yillar", "Shimoliy urush"),
        ("1721-yil", "Rossiya imperiyasi"),
    ], people=[
        ("Ivan IV Grozniy", "birinchi rus podshosi"),
        ("Pyotr I", "birinchi rus imperatori"),
        ("Yekaterina II", "imperatritsa (1762–1796)"),
        ("Mixail Lomonosov", "rus olimi"),
    ]),

    topic(11, "XVII–XVIII asrlarda Shimoliy Amerika: yangi davlatning vujudga kelishi", TEXT[11], [
        tf("Mustaqillik deklaratsiyasi 1776-yil 4-iyulda qabul qilingan.", "T", "AQSH mustaqillik kuni."),
        tf("Fransiya urushda Britaniyaga yordam bergan.", "F", "U amerikaliklarni qo'llagan."),
        tf("Deklaratsiyaning asosiy muallifi Tomas Jefferson.", "T", "U komissiyaga boshchilik qilgan."),
        tf("AQSH Konstitutsiyasi monarxiya o'rnatgan.", "F", "Respublika tuzumi o'rnatilgan."),
        mcq("Angliyaning Amerikadagi birinchi manzilgohi qaysi?", ["Jeymstaun", "Plimut", "Boston", "Filadelfiya"], "1607-yil, Virjiniya."),
        mcq("AQSHning birinchi prezidenti kim?", ["Jorj Vashington", "Tomas Jefferson", "Benjamin Franklin", "Jeyms Medison"], "1789-yilda saylangan."),
        mcq("\"Boston choyxo'rligi\" nima edi?", ["Soliqqa qarshi choyni dengizga tashlash", "Tinchlik muzokarasi", "Qit'a kongressi yig'ini", "Choy savdosi bayrami"], "1773-yilda."),
        mcq("Britaniya AQSH mustaqilligini qachon tan oldi?", ["1783-yil", "1776-yil", "1787-yil", "1789-yil"], "Parij sulhi bilan."),
    ], terms=[
        ("Deklaratsiya", "tantanali rasmiy bayonot"),
        ("Plantatsiya", "qullar ishlagan yirik ekin xo'jaligi"),
        ("Kongress", "AQSH parlamenti"),
    ], dates=[
        ("1607-yil", "Jeymstaun"),
        ("1776-yil 4-iyul", "Mustaqillik deklaratsiyasi"),
        ("1783-yil", "Parij sulhi"),
        ("1787-yil", "AQSH Konstitutsiyasi"),
    ], people=[
        ("Jorj Vashington", "bosh qo'mondon, birinchi prezident"),
        ("Tomas Jefferson", "Deklaratsiya muallifi"),
        ("Benjamin Franklin", "olim, diplomat"),
    ]),

    topic(12, "Lotin Amerikasi mustamlakachilik zulmi ostida", TEXT[12], [
        tf("Atsteklar davlatini Kortes bosib olgan.", "T", "Poytaxt 1521-yilda qulagan."),
        tf("Mustamlakalar istagan davlat bilan erkin savdo qilgan.", "F", "Bu metropoliya tomonidan taqiqlangan."),
        tf("Palmaresni qochoq qullar tuzgan.", "T", "Braziliya hududida, XVII asrda."),
        tf("Braziliya Ispaniya mustamlakasi edi.", "F", "U Portugaliyaga tegishli bo'lgan."),
        mcq("Inklar davlatini kim bosib olgan?", ["Fransisko Pisarro", "Ernan Kortes", "Atuey", "Xristofor Kolumb"], "1530-yillarda."),
        mcq("Yevropalik va hindu nikohidan tug'ilganlar qanday atalgan?", ["Metis", "Mulat", "Sambo", "Kreol"], "Mulat — yevropalik va afrikalik avlodi."),
        mcq("Kubadagi birinchi qo'zg'olonga kim boshchilik qilgan?", ["Atuey", "Pisarro", "Monteskyo", "Kortes"], "1511–1512-yillarda."),
        mcq("1791-yilda qullar qo'zg'oloni qayerda boshlandi?", ["San-Domingo (Gaiti)", "Kuba", "Peru", "Meksika"], "Fransuz inqilobi ta'sirida."),
    ], terms=[
        ("Latifundiya", "yirik yer mulki"),
        ("Vitse-qirol", "mustamlakadagi qirol noibi"),
        ("Metropoliya", "mustamlakalarga ega davlat"),
        ("Kreol", "Amerikada tug'ilgan yevropalik avlodi"),
    ], dates=[
        ("1511–1512-yillar", "Atuey qo'zg'oloni"),
        ("1521-yil", "atsteklar poytaxti olindi"),
        ("1791-yil", "San-Domingoda qullar qo'zg'oloni"),
    ], people=[
        ("Ernan Kortes", "Meksikani bosib olgan konkistador"),
        ("Fransisko Pisarro", "inklar davlatini bosib olgan konkistador"),
        ("Atuey", "Kubadagi hindular yetakchisi"),
    ]),

    topic(13, "Ma'rifat asri: ilm-fan va madaniyat rivoji", TEXT[13], [
        tf("XVIII asr Ma'rifat asri deb ataladi.", "T", "Aql va bilimga ishonch davri."),
        tf("\"Ensiklopediya\" Germaniyada nashr etilgan.", "F", "Fransiyada, 35 jildda."),
        tf("Betxoven kar bo'lib qolgach ham asar yozgan.", "T", "U ijodini to'xtatmagan."),
        tf("\"Robinzon Kruzo\" muallifi Jonatan Svift.", "F", "Uni Daniel Defo yozgan."),
        mcq("\"Faust\" asarining muallifi kim?", ["Gyote", "Volter", "Defo", "Didro"], "Buyuk nemis shoiri."),
        mcq("Ikkilik sanoq tizimini kim tasvirlagan?", ["Gotfrid Leybnis", "Leonard Eyler", "Adam Smit", "Isaak Nyuton"], "0 va 1 raqamlari."),
        mcq("\"Figaroning uylanishi\" operasini kim yozgan?", ["Motsart", "Bax", "Betxoven", "Vatto"], "U Zalsburgda tug'ilgan."),
        mcq("Qaysi biri fransuz ma'rifatparvari?", ["Jan Jak Russo", "Adam Smit", "Iogann Bax", "Jonatan Svift"], "Tenglik g'oyasi tarafdori."),
    ], terms=[
        ("Ma'rifatparvarlik", "bilim orqali jamiyatni o'zgartirish harakati"),
        ("Tabiiy huquq", "insonga tug'ilishdan tegishli huquqlar"),
        ("Ensiklopediya", "barcha sohalar bo'yicha bilimlar to'plami"),
    ], dates=[
        ("1751–1780-yillar", "\"Ensiklopediya\" nashri"),
        ("1755-yil", "Moskva universiteti"),
        ("1756–1791-yillar", "Motsart hayoti"),
    ], people=[
        ("Volter", "fransuz ma'rifatparvari"),
        ("Deni Didro", "\"Ensiklopediya\" tashkilotchisi"),
        ("Daniel Defo", "\"Robinzon Kruzo\" muallifi"),
        ("Iogann Sebastyan Bax", "nemis kompozitori"),
    ]),
]
