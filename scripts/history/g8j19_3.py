"""8-sinf «Jahon tarixi» (2019) — II bob, 9–12-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Vena qamali (1683) Polsha qiroli Yan Sobeskiy yordami bilan yorib o'tilgan (darslikda aytilmagan, qo'shildi).
- Ingliz qo'shinining asosiy qismi 1781-yilda Yorktaunda taslim bo'lgan (darslikda 1782).
- Antuan Vatto 1721-yilda vafot etgan (darslikda 1781) — yillari kiritilmadi.
- Prussiyaning hududi bo'yicha «Yevropada 3-o'rin» degan da'vo shubhali — kiritilmadi.
"""
from helpers import mcq, tf, topic

CHAPTER = "II bob. XVI–XVIII asrlarda Yevropa va Amerika mamlakatlari"

TEXT = {
    9: [
        "## Tarqoqlik va qoloqlik",
        "XVI asrda Germaniya yagona davlat emas, uch yuzdan ortiq mustaqil knyazlikdan iborat edi. Har birining o'z qonuni, puli va boji bo'lgani savdoga xalaqit berardi. Savdo yo'llari Atlantikaga ko'chgach, nemis shaharlari daromadidan ayrildi, dehqonlar urushi va O'ttiz yillik urush esa mamlakatni vayron qildi.",
        "## Muqaddas Rim imperiyasi",
        "Nemis yerlari rasman \"Muqaddas Rim imperiyasi\" tarkibida edi, uning taxtini gabsburglar egallab turardi. Ammo imperator hokimiyati nomigagina edi: reyxstag qarorlarini knyazlar bajarmasdi. Imperiya 1806-yilgacha saqlandi. Uning zaifligidan foydalangan Fransiya Strasburg shahrini va Reynning chap qirg'og'idagi yerlarni egalladi.",
        "## Avstriyaning kuchayishi",
        "Imperiya ichida ikki davlat — Avstriya va Brandenburg yetakchilikka intildi. 1683-yilda usmoniylar qo'shini Venani qamal qildi, ammo Polsha qiroli Yan Sobeskiy yordamida tor-mor etildi. Shundan keyin Avstriya sharqda yangi yerlarni qo'shib olib, ko'p millatli yirik davlatga aylandi.",
        "## Prussiya qirolligi",
        "Markazi Berlin bo'lgan Brandenburgda gogensollernlar sulolasi hukmron edi. 1701-yilda kurfyurst Fridrix I o'zini qirol deb e'lon qildi, davlat Prussiya qirolligi deb atala boshladi. Uning asosiy tayanchi kuchli va intizomli armiya edi, xazinaning katta qismi shunga sarflanardi.",
        "## Fridrix II davri",
        "1740–1786-yillarda hukmronlik qilgan Fridrix II Prussiyani Yevropaning eng qudratli harbiy davlatlaridan biriga aylantirdi. Uning qo'shini soni bo'yicha qit'ada oldingi o'rinlarda turardi. Nemis yerlarida gegemonlik, ya'ni yetakchilik uchun Prussiya va Avstriya o'rtasida uzoq kurash boshlandi.",
    ],
    10: [
        "## Markazlashgan davlat",
        "XVI asr boshida rus yerlari Moskva atrofida birlashdi. 1547-yilda Ivan IV ruslar tarixida birinchi bo'lib podsho — \"sar\" unvonini oldi. 1549-yilda Zemstvo sobori chaqirildi, yangi qonunlar to'plami — Sudebnik tuzildi. Dehqonning pomeshikdan ko'chib ketishi yiliga bir marta, kuzgi Yuriy kuni atrofidagina ruxsat etildi.",
        "## Oprichnina va istilolar",
        "Ivan IV raqiblarini yo'qotish uchun 1565–1572-yillarda oprichnina — zo'rlik va terror siyosatini yuritdi. Shafqatsizligi uchun unga \"Grozniy\" laqabi berildi. Uning davrida Qozon va Ashtarxon xonliklari bosib olindi, Sibirni egallash boshlandi.",
        "## G'alayonlar davri",
        "1598-yilda podsho Fyodor vafot etib, ryuriklar sulolasi tugadi, taxtga Boris Godunov o'tirdi. Mamlakatda g'alayonlar boshlandi, polyaklar Moskvani egalladi. 1612-yilda Minin va Pojarskiy boshchiligidagi xalq lashkari poytaxtni ozod qildi. 1613-yilda podsholikka Mixail Romanov saylandi; romanovlar 1917-yilgacha hukmronlik qildi.",
        "## Pyotr I davri",
        "XVII asrda manufakturalar ko'payib, umumrossiya bozori shakllandi. Pyotr I davlat va qo'shinni isloh qildi. Shimoliy urush 1721-yilda Nishtadt sulhi bilan tugab, Rossiya Boltiq dengiziga chiqdi. Shu yili Pyotr I imperator deb e'lon qilindi va mutlaq monarxiya to'la o'rnatildi.",
        "## Madaniyat",
        "XVIII asrda dunyoviy maktablar va Peterburgda Fanlar akademiyasi ochildi. 1755-yilda Mixail Lomonosov tashabbusi bilan Moskva universiteti tashkil etildi. Osiyo va Amerika orasidagi Bering bo'g'ozi o'rganildi. Biroq krepostnoylik tufayli Rossiya taraqqiyotda G'arbiy Yevropadan orqada qoldi.",
    ],
    11: [
        "## Ingliz mustamlakalari",
        "1607-yilda inglizlar Virjiniyada Jeymstaun manzilgohiga asos soldi. Bu yerlarga puritanlar, yersiz dehqonlar va surgun qilingan jinoyatchilar ko'chib keldi. Shimolda fermer xo'jaliklari va manufakturalar, janubda esa Afrikadan keltirilgan qullar mehnatiga asoslangan plantatsiyalar paydo bo'ldi. Hindular yerlaridan siqib chiqarildi.",
        "## Amerika millati",
        "XVIII asr o'rtalarida mustamlakalarda yagona bozor, umumiy ingliz tili va o'xshash turmush tarzi shakllandi, aholi o'zini amerikalik deb atay boshladi. Britaniya esa xomashyoni olib ketib, savdoni cheklar va soliqlarni oshirardi. Bu norozilikni kuchaytirdi.",
        "## Mustaqillik urushi",
        "1774-yilda Filadelfiyada Birinchi Qit'a Kongressi yig'ildi. 1775-yilda Ikkinchi Kongress urush boshlashga qaror qilib, Jorj Vashingtonni bosh qo'mondon etib tayinladi. 1776-yil 4-iyulda Tomas Jefferson tayyorlagan Mustaqillik Deklaratsiyasi qabul qilindi; bu kun AQSHda bayram sifatida nishonlanadi.",
        "## G'alaba",
        "Amerikaliklarning qo'shini tajribasiz, qurol-yarog'i kam edi. Fransiya ular bilan ittifoq tuzib, yordam berdi. 1781-yilda ingliz qo'shinining asosiy qismi Yorktaunda taslim bo'ldi. 1783-yilda Parijda sulh imzolanib, Buyuk Britaniya AQSH mustaqilligini tan oldi.",
        "## Konstitutsiya",
        "1787-yil 17-sentabrda Filadelfiyada AQSH Konstitutsiyasi qabul qilindi. U respublika tuzumini o'rnatdi, to'rt yilga saylanadigan prezident lavozimini joriy etdi. 1789-yilda Jorj Vashington birinchi prezident bo'ldi. Savdo va sanoat uchun to'siqlar olib tashlandi, biroq janubda qullik saqlanib qoldi.",
    ],
    12: [
        "## Ma'rifatparvarlar",
        "XVIII asr Yevropa tarixida \"Ma'rifat asri\" deb ataladi. Bu davrda ilm-fan keng jamoatchilikka tarqaldi. Volter, Sharl Monteskyo, Jan Jak Russo, Deni Didro va Adam Smit kabi mutafakkirlar mutlaq hokimiyat va feodal tartiblarni tanqid qildi. Ular jamiyatni inqilob emas, bilim o'zgartiradi deb ishonardi.",
        "## Adabiyot",
        "Ingliz yozuvchisi Daniyel Defo \"Robinzon Kruzo\" romanida mehnatsevar va qat'iyatli insonni ko'rsatdi. Jonatan Svift \"Gulliverning sayohatlari\"da jamiyat kamchiliklarini fosh etdi. Nemis shoiri Iogann Volfgang Gyote qariyb 60 yil davomida \"Faust\" dramasi ustida ishladi.",
        "## Tasviriy san'at",
        "Asrning birinchi yarmida saroy uslubi hukmron edi. Fransuz rassomi Fransua Bushe afsonaviy sahnalarni chizib, zodagonlar saroylarini bezadi. Antuan Vatto esa qahramonlarining nozik kayfiyatini tasvirladi, uning \"Beparvo\" asari mashhur.",
        "## Musiqa",
        "Nemis kompozitori Iogann Sebastyan Bax tirikligida keng tanilmagan, uning asarlari keyinroq qadrlandi. Avstriyalik Volfgang Amadey Motsart to'rt yoshida musiqa yozib, \"Figaroning uylanishi\" operasi va \"Rekviyem\"ni yaratdi. Lyudvig van Betxoven eshitish qobiliyatini yo'qotsa ham ijodini to'xtatmadi, \"Oydin sonata\" va \"Qahramonona\" simfoniyasini bastaladi.",
        "## Ahamiyati",
        "Ozodlik va tenglik g'oyalari Amerikadagi mustaqillik urushi hamda Buyuk fransuz inqilobiga ilhom berdi. Keyinchalik ular demokratik davlatlar qonunlarining asosiga aylandi, Osiyo va Afrika xalqlarining ozodlik kurashiga ham ta'sir ko'rsatdi.",
    ],
}

TOPICS = [
    topic(9, "XVI–XVIII asrlarda Germaniya imperiyasi", TEXT[9], [
        tf("Prussiya 1701-yilda qirollik deb e'lon qilindi.", "T", "Kurfyurst Fridrix I qirol unvonini oldi."),
        tf("Muqaddas Rim imperatori knyazlar ustidan to'la hokim edi.", "F", "Uning hokimiyati nomigagina edi."),
        tf("1683-yilda usmoniylar Venani egallab oldi.", "F", "Ular Vena yonida tor-mor etildi."),
        tf("Fridrix II qo'shinida 200 ming askar bo'lgan.", "N", "Matnda askarlar soni aytilmagan."),
        mcq("Muqaddas Rim imperiyasi qaysi yilgacha saqlandi?", ["1806", "1648", "1701", "1786"], "Imperiya 1806-yilda tugadi."),
        mcq("Brandenburgda qaysi sulola hukmronlik qilgan?", ["gogensollernlar", "gabsburglar", "burbonlar", "tyudorlar"], "Gogensollernlar markazi — Berlin."),
        mcq("Imperiya ichida yetakchilik uchun qaysi davlatlar kurashdi?", ["Avstriya va Prussiya", "Fransiya va Polsha", "Saksoniya va Gollandiya", "Bavariya va Shvetsiya"], "Ikki eng kuchli nemis davlati."),
        mcq("\"Gegemonlik\" so'zining ma'nosi nima?", ["yetakchilik, ustun mavqe", "tarqoqlik", "soliq tizimi", "diniy islohot"], "Gegemonlik — boshqalar ustidan yetakchilik."),
    ], terms=[("Gegemonlik", "yetakchilik, hukmron mavqe"), ("Reyxstag", "imperiya tabaqalari yig'ilishi")],
        dates=[("1683", "usmoniylarning Vena yonidagi mag'lubiyati"), ("1701", "Prussiya qirolligi"), ("1806", "Muqaddas Rim imperiyasi tugadi")],
        people=[("Fridrix II", "Prussiya qiroli (1740–1786)"), ("Yan Sobeskiy", "Venaga yordam bergan Polsha qiroli")]),
    topic(10, "XVI–XVIII asrlarda Rossiya imperiyasi", TEXT[10], [
        tf("Ivan IV 1547-yilda podsho unvonini oldi.", "T", "U birinchi rus \"sar\"i edi."),
        tf("Oprichnina dehqonlarga erkinlik bergan islohot edi.", "F", "Bu raqiblarni terror bilan bostirish siyosati edi."),
        tf("1612-yilda Moskvani shvedlar egallab turgan edi.", "F", "Moskvani polyaklar egallagan edi."),
        tf("Moskva universitetining birinchi yilida 100 talaba o'qigan.", "N", "Matnda talabalar soni yo'q."),
        mcq("Romanovlar sulolasining birinchi podshosi kim?", ["Mixail Romanov", "Boris Godunov", "Pyotr I", "Fyodor"], "U 1613-yilda saylangan."),
        mcq("Rossiya qachon imperiya deb e'lon qilindi?", ["1721-yilda", "1613-yilda", "1700-yilda", "1755-yilda"], "Nishtadt sulhidan keyin."),
        mcq("Moskva universiteti kimning tashabbusi bilan ochilgan?", ["Mixail Lomonosov", "Kuzma Minin", "Ivan IV", "Boris Godunov"], "1755-yilda Lomonosov tashabbusi bilan."),
        mcq("Sudebnik nima?", ["qonunlar to'plami", "qo'shin turi", "soliq", "saroy amaldori"], "Sudebnik — qonunlar to'plami."),
    ], terms=[("Oprichnina", "Ivan IV ning terrorga asoslangan siyosati"), ("Sudebnik", "qonunlar to'plami"), ("Zemstvo sobori", "toifa vakillari yig'ilishi")],
        dates=[("1547", "Ivan IV podsho bo'ldi"), ("1565–1572", "oprichnina"), ("1613", "romanovlar sulolasi boshlandi"), ("1721", "Nishtadt sulhi, Rossiya imperiyasi")],
        people=[("Ivan IV Grozniy", "birinchi rus podshosi"), ("Pyotr I", "birinchi rus imperatori"), ("Mixail Lomonosov", "rus olimi")]),
    topic(11, "XVIII asrda Shimoliy Amerika. Amerika Qo'shma Shtatlarining tashkil topishi", TEXT[11], [
        tf("Jeymstaun 1607-yilda Virjiniyada barpo etildi.", "T", "Bu inglizlarning ilk doimiy manzilgohi."),
        tf("Mustaqillik urushida Fransiya Buyuk Britaniyaga yordam berdi.", "F", "Fransiya amerikaliklar bilan ittifoq tuzdi."),
        tf("1787-yilgi Konstitutsiya butun mamlakatda qullikni bekor qildi.", "F", "Janubda qullik saqlanib qoldi."),
        tf("Mustaqillik Deklaratsiyasini 56 nafar vakil imzolagan.", "N", "Matnda imzolaganlar soni yo'q."),
        mcq("Mustaqillik Deklaratsiyasini asosan kim tayyorladi?", ["Tomas Jefferson", "Jorj Vashington", "Benjamin Franklin", "Jon Adams"], "Komissiyaga Jefferson boshchilik qilgan."),
        mcq("Buyuk Britaniya AQSH mustaqilligini qachon tan oldi?", ["1783-yilda", "1776-yilda", "1787-yilda", "1774-yilda"], "Parij sulhi bilan."),
        mcq("AQSHning birinchi prezidenti kim?", ["Jorj Vashington", "Tomas Jefferson", "Jon Adams", "Jeyms Medison"], "U 1789-yilda saylangan."),
        mcq("AQSH Konstitutsiyasi qachon qabul qilindi?", ["1787-yil 17-sentabrda", "1776-yil 4-iyulda", "1783-yil 3-sentabrda", "1775-yil 10-mayda"], "Filadelfiyada qabul qilingan."),
    ], terms=[("Deklaratsiya", "muhim qoidalar e'lon qilingan hujjat"), ("Federal hukumat", "federativ davlatning markaziy hukumati")],
        dates=[("1607", "Jeymstaun tashkil topdi"), ("1776-yil 4-iyul", "Mustaqillik Deklaratsiyasi"), ("1783", "Parij sulhi"), ("1787", "AQSH Konstitutsiyasi")],
        people=[("Jorj Vashington", "bosh qo'mondon va birinchi prezident"), ("Tomas Jefferson", "Deklaratsiya muallifi")]),
    topic(12, "Ma'rifat asri", TEXT[12], [
        tf("Ma'rifatparvarlar bilim jamiyatni o'zgartiradi deb ishongan.", "T", "Ular inqilobiy usullarga salbiy qaragan."),
        tf("\"Gulliverning sayohatlari\"ni Daniyel Defo yozgan.", "F", "Uni Jonatan Svift yozgan."),
        tf("Betxoven eshitish qobiliyatini yo'qotgach, ijodni tashladi.", "F", "U ijodini davom ettirdi."),
        tf("Motsart umri davomida 22 ta opera yozgan.", "N", "Matnda operalari soni aytilmagan."),
        mcq("\"Faust\" dramasining muallifi kim?", ["Iogann Volfgang Gyote", "Volter", "Deni Didro", "Jonatan Svift"], "Gyote uning ustida qariyb 60 yil ishlagan."),
        mcq("\"Figaroning uylanishi\" operasini kim yaratgan?", ["Motsart", "Bax", "Betxoven", "Vatto"], "Volfgang Amadey Motsart."),
        mcq("Qaysi mutafakkir ma'rifatparvarlar qatoriga kiradi?", ["Sharl Monteskyo", "Martin Lyuter", "Nikolay Kopernik", "Oliver Kromvel"], "Monteskyo — fransuz ma'rifatparvari."),
        mcq("\"Beparvo\" asari qaysi rassomga tegishli?", ["Antuan Vattoga", "Fransua Bushega", "Rembrandtga", "Rafaelga"], "Vatto nozik kayfiyatlar ustasi bo'lgan."),
    ], terms=[("Ma'rifatparvarlik", "bilim tarqatish orqali jamiyatni yaxshilash harakati"), ("Rekviyem", "marhumlar xotirasiga bag'ishlangan musiqa asari")],
        dates=[("XVIII asr", "Ma'rifat asri")],
        people=[("Volter", "fransuz ma'rifatparvari"), ("Daniyel Defo", "\"Robinzon Kruzo\" muallifi"), ("Jonatan Svift", "\"Gulliverning sayohatlari\" muallifi"), ("Lyudvig van Betxoven", "nemis kompozitori")]),
]
