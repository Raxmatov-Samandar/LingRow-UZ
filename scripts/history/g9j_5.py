"""9-sinf «Jahon tarixi» (2024) — 18–20-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Chaldiron Maku yaqinida (darslikda "Manu"). Usmoniylar maydoni Yevropadan katta bo'lmagan — tushirildi.
- Salim III islohotlari "Nizom-i jadid" 1792–1793-yillarda boshlangan; u 1807-yilda ag'darilib, 1808-yilda o'ldirilgan.
- Ismoil Safaviy Tabrizni 1501-yilda olgan (darslikda 1502).
- Nodirshoh shialikni sunniylik bilan almashtirmagan: shialikni "ja'fariy mazhab" sifatida sunniylikka yaqinlashtirishga uringan.
- Zandlar hokimiyati 1750-yillardan, oxirgi zand 1794-yilda yengilgan.
- Tunisda husayniylar 1705-yildan; "Barbarossa" — "Qizil soqol" (darslikda "Sariq soqol").
- Qul savdosi qurbonlari 60–70 mln emas: Atlantika orqali 12 mln dan ortiq odam olib chiqilgan (tarixchilar bahosi).
"""
from helpers import mcq, tf, topic

CHAPTER = "III bob. XVI–XVIII asrlarda Osiyo va Afrika mamlakatlari"

TEXT = {
    18: [
        "## Yuksalish",
        "Usmoniylar davlati viloyatlarga bo'lingan, uning tayanchi qo'shin edi: yer evaziga xizmat qiladigan otliq sipohiylar va doimiy piyoda yanicharlar. 1514-yilda Salim I Chaldiron jangida Eron Safaviylarini yengdi, 1516–1517-yillarda Suriya va Misrni, Makka va Madinani bo'ysundirdi.",
        "## Sulaymon Qonunchi",
        "Sulaymon I (1520–1566) davrida imperiya eng qudratli pallasiga yetdi. Belgrad va Vengriyaning katta qismi egallandi, Shimoliy Afrikaning Marokashgacha bo'lgan qirg'oqlari bo'ysundirildi. 1529-yilda Vena qamal qilindi, ammo olinmadi. 1683-yilda Vena yonidagi ikkinchi mag'lubiyat burilish nuqtasi bo'ldi: shundan keyin imperiya chekina boshladi.",
        "## Xo'jalik va qaramlik",
        "Aholining ko'pi qishloqda yashardi. Shaharlarda mato, gilam, qurol va kulolchilik rivojlandi, lekin ishlab chiqarish qo'l mehnatiga asoslangan edi. Yevropalik savdogarlarga imtiyozlar berildi, past boj tufayli bozor chet el mollari bilan to'ldi va mahalliy hunarmandchilik zarar ko'rdi. XVIII asrda Rossiya bilan bir necha urush talafot keltirdi.",
        "## Salim III islohotlari",
        "1789-yilda taxtga kelgan Salim III \"Yangi tuzum\" — Nizom-i jadid islohotlarini boshladi: yevropacha qo'shin, harbiy bilim yurtlari va yangi flot tuzildi. Yirik yer egalari, ruhoniylar va yanicharlar bunga qarshi chiqdi. 1807-yilda yanicharlar sultonni ag'dardi, islohotlar to'xtadi.",
        "## Madaniyat",
        "XVI asrning buyuk me'mori Sinon Istanbuldagi Sulaymoniya masjidi kabi yuzlab binolar qurdi. Kotib Chalabiy ilmiy asarlar, Avliyo Chalabiy esa mashhur \"Sayohatnoma\"ni yozdi.",
    ],
    19: [
        "## Safaviylar",
        "XV asr oxirida Eron mustaqil hududlarga bo'linib ketgan edi. Ismoil Safaviy 1501-yilda Tabrizni egallab, o'zini shoh deb e'lon qildi. Shialik davlat diniga aylandi. U meros bo'lib o'tadigan suyurg'ol yerlari o'rniga xizmat evaziga vaqtincha beriladigan tiyulni kengaytirdi.",
        "## Shoh Abbos I",
        "Abbos I (1587–1629) davrida davlat eng kuchli bo'ldi. U doimiy qo'shin tuzdi, Usmoniylardan Iroq, Ozarbayjon va Kavkazortini tortib oldi, poytaxtni Isfahonga ko'chirdi. Soliqlar kamaydi, karvonsaroylar va yo'llar qurildi, savdo gullab-yashnadi.",
        "## Inqiroz va Nodirshoh",
        "XVIII asr boshida soliqlar oshib, dehqonlar qashshoqlashdi. 1722-yilda afg'onlar Mir Mahmud boshchiligida Isfahonni egalladi. Ularga qarshi kurashga afshar qabilasidan chiqqan sarkarda Nodir boshchilik qildi. U afg'on va turklarni quvib, 1736-yilda shoh bo'ldi, Hindiston, Xiva va Buxoroga yurishlar qildi. 1747-yilda fitnachilar uni o'ldirgach, ulkan imperiya parchalandi.",
        "## Qojarlar",
        "Zand va qojar qabilalari kurashidan so'ng 1796-yilda qojar Og'a Muhammad shoh bo'ldi, Tehron poytaxtga aylandi. Qojarlar 1925-yilgacha hukm surdi.",
        "## Yevropaliklar va madaniyat",
        "1507-yilda portugallar Hurmuz orolini egalladi. XVII asrda ingliz va golland \"Ost Indiya\" kompaniyalari faktoriyalar ochdi, kumush chetga oqib ketdi, mahalliy hunarmandchilik raqobatdan zarar ko'rdi. Eron Angliya, Fransiya va Rossiya raqobati maydoniga aylandi. Isfahonda Shoh masjidi va Chexel Sutun saroyi qurildi, miniatura san'ati yuksaldi; unga Kamoliddin Behzod maktabi kuchli ta'sir ko'rsatdi.",
    ],
    20: [
        "## Shimoliy Afrika",
        "XVI asrda Shimoliy Afrikaning ko'p qismi Usmoniylarga o'tdi. 1517-yilda Salim I Qohirani egalladi, ammo mamluk zodagonlari yer va ta'sirini saqlab qoldi. 1798-yilda Napoleon qo'shini Misrga bostirib kirdi, Qohiradagi Al-Azhar masjidi qarshilik markaziga aylandi. Jazoirda dengizchi Xayriddin Barbarossa turklar yordamida ispanlarni siqib chiqardi. Tunis 1574-yilda bosib olindi, XVIII asr boshidan uni husayniylar sulolasi boshqardi.",
        "## Marokash va Sudan",
        "Marokash mustaqilligini saqladi. Sulton Ahmad al-Mansur savdo va diplomatiyani rivojlantirdi, Mulay Ismoil 55 yil hukmronlik qilib, mamlakatni kuchaytirdi. Sudanda Sennar va Darfur sultonliklari, shimoli-sharqda esa mustaqil Efiopiya mavjud edi.",
        "## Tropik va Janubiy Afrika",
        "Sahroyi Kabirdan janubda davlatlar bilan bir qatorda qabila tuzumidagi xalqlar yashardi. XV asrdan portugallar g'arbiy qirg'oqqa o'rnashdi. Ular sohil qismlarini olib ketiladigan \"mol\" nomi bilan atashgan: \"Fil suyagi qirg'og'i\", \"Oltin qirg'oq\", \"Qul qirg'og'i\".",
        "## Qul savdosi",
        "Amerikadagi plantatsiyalar ishchi kuchi talab qilgani sayin odam savdosi o'sdi. Unda Portugaliyadan keyin Gollandiya, Angliya va Fransiya ham qatnashdi. Tarixchilar hisobicha, Atlantika okeani orqali 12 milliondan ortiq afrikalik olib ketilgan, millionlab odam yo'lda va urushlarda halok bo'lgan. Qit'a eng yosh va kuchli aholisini yo'qotdi, qabilalar o'rtasidagi urushlar kuchaydi. Savdo maskanlari — faktoriyalar keyinchalik mustamlakachilikning tayanch nuqtalariga aylandi.",
    ],
}

TOPICS = [
    topic(18, "Usmoniylar imperiyasi: yuksalish, inqiroz va islohot", TEXT[18], [
        tf("Misr Salim I davrida bo'ysundirilgan.", "T", "1517-yilda."),
        tf("Usmoniylar 1529-yilda Venani egallagan.", "F", "Qamal muvaffaqiyatsiz tugagan."),
        tf("Salim III islohotlari \"Nizom-i jadid\" deb atalgan.", "T", "\"Yangi tuzum\" degani."),
        tf("Yanicharlar islohotlarni qo'llab-quvvatlagan.", "F", "Ular sultonni ag'dargan."),
        mcq("Imperiya qaysi sulton davrida eng qudratli bo'lgan?", ["Sulaymon I", "Salim III", "Salim I", "Abbos I"], "Qonunchi, 1520–1566."),
        mcq("Chaldiron jangida kimlar yengilgan?", ["Safaviylar", "Mamluklar", "Vengerlar", "Ruslar"], "1514-yilda."),
        mcq("Istanbuldagi Sulaymoniya masjidini kim qurgan?", ["Sinon", "Kotib Chalabiy", "Behzod", "Avliyo Chalabiy"], "XVI asr me'mori."),
        mcq("Yanicharlar kimlar?", ["Doimiy piyoda qo'shin", "Dengiz savdogarlari", "Viloyat hokimlari", "Ruhoniylar"], "Sipohiylar esa otliq edi."),
    ], terms=[
        ("Yanichar", "usmoniylarning doimiy piyoda askari"),
        ("Sanjoq", "viloyat ichidagi okrug"),
        ("Nizom-i jadid", "Salim III ning \"Yangi tuzum\" islohotlari"),
    ], dates=[
        ("1514-yil", "Chaldiron jangi"),
        ("1517-yil", "Qohiraning olinishi"),
        ("1683-yil", "Vena yonidagi mag'lubiyat"),
        ("1789-yil", "Salim III taxtda"),
    ], people=[
        ("Salim I", "Suriya va Misrni bosib olgan sulton"),
        ("Sulaymon I Qonunchi", "imperiya cho'qqisi davri sultoni"),
        ("Sinon", "buyuk me'mor"),
    ]),

    topic(19, "Eron rivojlanish va qaramlik arafasida", TEXT[19], [
        tf("Safaviylar davrida shialik davlat dini bo'lgan.", "T", "Ismoil I joriy etgan."),
        tf("Shoh Abbos I poytaxtni Tehronga ko'chirgan.", "F", "U Isfahonni poytaxt qilgan."),
        tf("Nodirshoh afshar qabilasidan chiqqan.", "T", "1736-yilda shoh bo'lgan."),
        tf("Qojarlar 1747-yilgacha hukm surgan.", "F", "Ular 1796–1925-yillarda hukmron edi."),
        mcq("Safaviylar davlatiga kim asos solgan?", ["Ismoil I", "Abbos I", "Nodirshoh", "Og'a Muhammad"], "Tabrizda shoh deb e'lon qilingan."),
        mcq("1722-yilda Isfahonni kimlar egalladi?", ["Afg'onlar", "Turklar", "Ruslar", "Inglizlar"], "Mir Mahmud boshchiligida."),
        mcq("Qojarlar poytaxti qaysi shahar edi?", ["Tehron", "Isfahon", "Tabriz", "Sheroz"], "Hozir ham poytaxt."),
        mcq("1507-yilda Hurmuzni kimlar egallagan?", ["Portugallar", "Gollandlar", "Fransuzlar", "Inglizlar"], "Fors ko'rfaziga birinchi bo'lib kelishgan."),
    ], terms=[
        ("Suyurg'ol", "meros bo'lib o'tadigan yer in'omi"),
        ("Tiyul", "xizmat evaziga vaqtincha beriladigan yer"),
        ("Faktoriya", "savdogarlarning chet eldagi savdo maskani"),
    ], dates=[
        ("1587–1629-yillar", "Shoh Abbos I hukmronligi"),
        ("1722-yil", "afg'onlar istilosi"),
        ("1736–1747-yillar", "Nodirshoh hukmronligi"),
        ("1796-yil", "qojarlar sulolasi"),
    ], people=[
        ("Ismoil I Safaviy", "Safaviylar davlati asoschisi"),
        ("Shoh Abbos I", "islohotchi va sarkarda hukmdor"),
        ("Nodirshoh", "afshariylar sulolasi asoschisi"),
        ("Kamoliddin Behzod", "Hirot miniatura maktabi ustasi"),
    ]),

    topic(20, "Afrika: mustamlakachilikning boshlanishi", TEXT[20], [
        tf("Marokash XVI–XVIII asrlarda mustaqilligini saqlagan.", "T", "Usmoniylar uni bosib ololmagan."),
        tf("Qul savdosini Afrikada birinchi bo'lib inglizlar boshlagan.", "F", "Yevropaliklardan birinchilari portugallar."),
        tf("Al-Azhar fransuzlarga qarshi kurash markazi bo'lgan.", "T", "Qohirada, 1798-yildan."),
        tf("Qul savdosi Afrika aholisi va xo'jaligiga foyda keltirgan.", "F", "U qit'aga og'ir zarar yetkazgan."),
        mcq("Jazoirni ispanlardan ozod qilishga kim boshchilik qilgan?", ["Xayriddin Barbarossa", "Mulay Ismoil", "Ahmad al-Mansur", "Salim III"], "Turklar yordamida."),
        mcq("Afrikadan qullar asosan qayerga olib ketilgan?", ["Amerikaga", "Avstraliyaga", "Xitoyga", "Rossiyaga"], "Plantatsiyalarda ishlash uchun."),
        mcq("Tunis usmoniylarga qachon o'tdi?", ["1574-yil", "1517-yil", "1798-yil", "1504-yil"], "Ispaniya bilan raqobatdan so'ng."),
        mcq("Mulay Ismoil qaysi davlat hukmdori edi?", ["Marokash", "Misr", "Tunis", "Efiopiya"], "55 yil hukmronlik qilgan."),
    ], terms=[
        ("Mamluklar", "Misrdagi harbiy zodagonlar"),
        ("Korsar", "dengiz qaroqchisi"),
        ("Negus", "Efiopiya hukmdori unvoni"),
    ], dates=[
        ("1517-yil", "Misr usmoniylarga o'tdi"),
        ("1574-yil", "Tunis bosib olindi"),
        ("1798-yil", "Napoleonning Misrga yurishi"),
    ], people=[
        ("Xayriddin Barbarossa", "Jazoir hukmdori, dengizchi"),
        ("Ahmad al-Mansur", "Marokash sultoni"),
        ("Mulay Ismoil", "Marokash sultoni"),
    ]),
]
