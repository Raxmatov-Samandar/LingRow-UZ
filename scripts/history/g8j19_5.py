"""8-sinf «Jahon tarixi» (2019) — III bob, 17–19-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Olimning ismi Kotib Chalabiy (darslikda «Koshib»).
- Safaviylar poytaxti Tabrizdan avval Qazvinga, Abbos I davrida Isfahonga ko'chirilgan (darslikda to'g'ridan to'g'ri Tabrizdan).
- Fransuzlar Misrni 1801-yilda tark etgan (darslikda 1800).
- Qul savdosida «60–70 million kishi halok bo'lgan» degan son olimlar orasida bahsli — kiritilmadi.
- Liviyaliklar 1551-yil oldidan Salim I ga murojaat qilgan degan gap xato (Salim I 1520-yilda vafot etgan) — kiritilmadi.
"""
from helpers import mcq, tf, topic

CHAPTER = "III bob. XVI–XVIII asrlarda Osiyo va Afrika mamlakatlari"

TEXT = {
    17: [
        "## Davlat va qo'shin",
        "XVI asrda Usmoniylar imperiyasi viloyatlarga, ular esa sanjoqlarga bo'lingan edi. Viloyatni vali, sanjoqni sanjoqbey boshqarardi. Bosib olingan yerlar davlat mulki hisoblanib, harbiy xizmat evaziga otliq askarlar — sipohiylarga berilardi. Bundan tashqari, doimiy piyoda qo'shin — yanicharlar va kuchli flot bor edi.",
        "## Istilolar",
        "Sulton Salim I 1514-yilda Eron shohi Ismoil Safaviyni yengdi, so'ng Suriya va Falastinni egalladi. 1517-yilda Misr poytaxti Qohira olindi. Imperiya uch qit'aga yoyilib, Yevropa, Osiyo va Afrika orasidagi yirik savdo yo'llarini nazorat qila boshladi.",
        "## Inqiroz",
        "Og'ir soliqlardan ezilgan dehqonlar shahar va tog'larga qochdi. Sulton ularni majburan qaytarish haqida farmon chiqardi, ammo XVI asr o'rtalaridan qishloq xo'jaligi pasaydi, harbiy qudrat ham susaydi. 1684-yilda Yevropa davlatlari Turkiyaga qarshi \"Muqaddas liga\" tuzdi.",
        "## Yevropaga qaramlik",
        "Turkiya Yevropa savdogarlariga imtiyozlar berdi: fransuz mollaridan atigi uch foiz boj olinardi. Bozorlar chet el tovarlariga to'lib, mahalliy hunarmandlar sindi. Angliya va Fransiyaga suyangan imperiya XVIII asrda Rossiya bilan bir necha urushda yengildi.",
        "## Madaniyat",
        "Tarixchi va geograf Kotib Chalabiy, matematik Mustafo Koshipzoda kabi olimlar ijod qildi. Avliyo Chalabiyning \"Sayohatnoma\"si tarix va etnografiya uchun muhim manbadir. XVI asrda me'mor Sinon ulug'vor masjid va binolar qurdi. Istanbuldagi To'pqopi saroyi ko'shklari va miniatura san'ati ham shu davr yutuqlaridan.",
    ],
    18: [
        "## Safaviylar davlati",
        "XV asr oxirida Eron mayda mustaqil hududlarga bo'linib ketgan edi. Ardabil hokimi Ismoil Safaviy 1502-yilda Tabrizni egallab, o'zini shahanshoh deb e'lon qildi. U yer egaligining suyurg'ol shaklini deyarli bekor qilib, xizmat evaziga vaqtincha beriladigan tiyulni joriy etdi.",
        "## Shoh Abbos I",
        "Abbos I (1587–1629) davrida davlat qudratining cho'qqisiga chiqdi. U yirik yer egalarining mustaqilligini tugatdi, muntazam qo'shin tuzdi va poytaxtni Isfahonga ko'chirdi. Soliqlar kamaytirildi, karvonsaroylar, savdo yo'llari va sug'orish inshootlari qurildi.",
        "## Tanazzul va afg'onlar",
        "XVIII asrda davlat yerlari kamayib, xazina bo'shadi. Soliqlar oshirilgach, dehqonlar yerlarini tashlab keta boshladi; 1710-yilda shoh Sulton Husayn buni taqiqladi. 1722-yilda Mir Mahmud boshchiligidagi afg'onlar Eronni egalladi va shohni hokimiyatni topshirishga majbur qildi.",
        "## Nodirshoh va qojarlar",
        "Lashkarboshi Nodir Quli afg'onlarni haydab chiqarib, 1736-yilda o'zini shoh deb e'lon qildi. U katta imperiya tuzdi, biroq 1747-yilda fitna natijasida o'ldirildi. Uzoq kurashlardan so'ng 1796-yilda hokimiyat Og'a Muhammad boshliq qojarlar qo'liga o'tdi. Poytaxt Tehron bo'ldi, sulola 1925-yilgacha hukmronlik qildi.",
        "## Madaniyat",
        "Shoh Ismoilning o'zi Xatoiy taxallusi bilan she'r yozgan. Isfahonda Shoh masjidi, Shayx Lutfulla masjidi va Chehel Sutun saroyi bunyod etildi. Eron miniatura maktabi Hirotdagi Behzod an'analaridan oziqlanib, jahon san'atida yuksak o'rin egalladi.",
    ],
    19: [
        "## Shimoliy Afrika",
        "Sahroyi Kabirdan shimoldagi arab mamlakatlari VII asrdan islom madaniyati ta'sirida rivojlangan. 1517-yilda Usmoniylar Misrni egalladi, ammo mahalliy boshqaruv mamluk amirlari qo'lida qoldi. Mamluklarning o'zaro urushlari va zulmi xalq g'azabini qo'zg'adi; 1795-yilda al-Azhar masjidi shayxlari qohiraliklarning noroziligiga boshchilik qildi.",
        "## Napoleon Misrda",
        "1798-yilda Napoleon boshchiligidagi fransuz qo'shini Qohirani egalladi. Al-Azhar bu safar ham qarshilik markaziga aylandi. Fransuzlar 1801-yilda Misrni tark etdi.",
        "## Jazoir, Liviya, Tunis",
        "XVI asr boshida ispanlar Jazoir va Tripoli qirg'oqlariga bostirib kirdi. Sarkarda Xayriddin Usmoniylar yordami bilan Jazoirni ozod qildi. 1551-yilda Tripoli, 1574-yilda Tunis ham turklar qo'liga o'tdi. Marokash va Sudan mustaqilligini saqlab qoldi, Marokash savdodan katta foyda ko'rdi.",
        "## Qul savdosi",
        "XV asrda portugallar G'arbiy Afrika sohillariga kelib, avval oltin olib ketdi. Amerikadagi plantatsiyalarga ishchi kuchi kerak bo'lgach, qul savdosi avj oldi. XVI asrda uni portugallar, XVII asrda gollandlar, keyin ingliz va fransuzlar boshqardi. Sohil hududlari olib ketiladigan tovarga qarab Oltin qirg'oq, Fil suyagi qirg'og'i, Qul qirg'og'i deb atalgan.",
        "## Oqibatlari",
        "Afrikadan millionlab odam olib ketildi, ko'pchiligi yo'lda halok bo'ldi. Qabilalar orasida nizo va tengsizlik kuchaydi, irqchilik mafkurasi paydo bo'ldi. Bristol, Liverpul, Nant kabi shaharlar esa shu savdo hisobiga boyidi.",
    ],
}

TOPICS = [
    topic(17, "XVI–XVIII asrlarda Usmoniylar imperiyasi", TEXT[17], [
        tf("Usmoniylar 1517-yilda Qohirani egalladi.", "T", "Sulton Salim I davrida."),
        tf("Yanicharlar dengiz floti edi.", "F", "Ular doimiy piyoda qo'shin edi."),
        tf("Fransuz savdogarlari Turkiyada yuqori boj to'lagan.", "F", "Ulardan atigi uch foiz boj olingan."),
        tf("Sinon 300 dan ortiq bino qurgan.", "N", "Matnda binolar soni aytilmagan."),
        mcq("Sanjoqni kim boshqargan?", ["sanjoqbey", "vali", "sipohiy", "vazir"], "Viloyatni esa vali boshqargan."),
        mcq("\"Muqaddas liga\" qachon tuzildi?", ["1684-yilda", "1514-yilda", "1517-yilda", "1774-yilda"], "Yevropa davlatlari Turkiyaga qarshi tuzgan."),
        mcq("\"Sayohatnoma\" muallifi kim?", ["Avliyo Chalabiy", "Kotib Chalabiy", "Sinon", "Salim I"], "Bu tarixiy-etnografik manba."),
        mcq("Salim I 1514-yilda kimni yengdi?", ["Ismoil Safaviyni", "Napoleonni", "Nodirshohni", "Boburni"], "Eron shohi Ismoil I ni."),
    ], terms=[("Sanjoq", "viloyat ichidagi tuman"), ("Sipohiy", "yer evaziga xizmat qiluvchi otliq askar"), ("Yanicharlar", "doimiy piyoda qo'shin")],
        dates=[("1514", "Salim I ning Eron ustidan g'alabasi"), ("1517", "Misr egallandi"), ("1684", "\"Muqaddas liga\"")],
        people=[("Salim I", "Usmoniylar sultoni"), ("Sinon", "buyuk turk me'mori"), ("Avliyo Chalabiy", "sayyoh va yozuvchi")]),
    topic(18, "XVI–XVIII asrlarda Eron", TEXT[18], [
        tf("Safaviylar davlati Abbos I davrida eng yuksak qudratga erishdi.", "T", "1587–1629-yillar."),
        tf("Nodirshoh qojarlar sulolasidan edi.", "F", "U afg'onlarni haydagan lashkarboshi edi."),
        tf("Tiyul yerlari avloddan avlodga meros qilib berilgan.", "F", "Tiyul xizmat evaziga vaqtincha berilgan."),
        tf("Nodirshoh Hindistondan 700 fil olib kelgan.", "N", "Matnda bu haqda ma'lumot yo'q."),
        mcq("Abbos I poytaxtni qayerga ko'chirdi?", ["Isfahonga", "Tehronga", "Tabrizga", "Ardabilga"], "Isfahon poytaxt bo'ldi."),
        mcq("Eronni 1722-yilda kimlar egalladi?", ["afg'onlar", "turklar", "ruslar", "inglizlar"], "Mir Mahmud boshchiligida."),
        mcq("Qojarlar hukmronligi qachon boshlandi?", ["1796-yilda", "1736-yilda", "1747-yilda", "1925-yilda"], "Og'a Muhammad davrida."),
        mcq("Xatoiy taxallusi kimniki?", ["Ismoil I Safaviyniki", "Abbos I niki", "Nodirshohniki", "Behzodniki"], "Shoh Ismoil shoir ham bo'lgan."),
    ], terms=[("Tiyul", "xizmat evaziga vaqtincha beriladigan yer"), ("Shahanshoh", "shohlar shohi")],
        dates=[("1502", "Safaviylar davlati tashkil topdi"), ("1722", "afg'onlar istilosi"), ("1736", "Nodirshoh taxtga o'tirdi"), ("1796", "qojarlar hokimiyati")],
        people=[("Ismoil I Safaviy", "davlat asoschisi va shoir"), ("Abbos I", "islohotchi shoh"), ("Nodirshoh", "Eronni afg'onlardan ozod etgan hukmdor")]),
    topic(19, "XVI–XVIII asrlarda Afrika mamlakatlari", TEXT[19], [
        tf("Napoleon 1798-yilda Misrga bostirib kirdi.", "T", "Fransuzlar Qohirani egalladi."),
        tf("Usmoniylar Misrda mamluk amirlarini boshqaruvdan butunlay chetlatdi.", "F", "Mahalliy boshqaruv mamluklar qo'lida qoldi."),
        tf("Portugallar G'arbiy Afrikadan dastlab asosan qul olib ketgan.", "F", "Avval oltin olib ketishgan."),
        tf("Qul kemalari okeanni ikki oyda kesib o'tardi.", "N", "Matnda safar muddati yo'q."),
        mcq("Misrdagi qarshilik markazi qayer bo'lgan?", ["al-Azhar masjidi", "To'pqopi saroyi", "Tripoli qal'asi", "Nant porti"], "Unga shayxlar boshchilik qilgan."),
        mcq("Qaysi davlat mustaqilligini saqlab qoldi?", ["Marokash", "Tunis", "Misr", "Liviya"], "Marokash va Sudan mustaqil qoldi."),
        mcq("XVI asrda qul savdosini asosan kim olib borgan?", ["portugallar", "gollandlar", "inglizlar", "fransuzlar"], "Keyin gollandlar yetakchi bo'ldi."),
        mcq("Jazoirni ispanlardan kim ozod qildi?", ["Xayriddin", "Salim I", "Napoleon", "Mustafo III"], "Usmoniylar yordami bilan."),
    ], terms=[("Mamluklar", "Misrda hokimiyatni egallagan harbiy qatlam"), ("Irqchilik", "irqlar teng emas degan g'ayriinsoniy qarash")],
        dates=[("1517", "Usmoniylar Misrni egalladi"), ("1574", "Tunis turklar qo'liga o'tdi"), ("1798", "Napoleon Misrda")],
        people=[("Xayriddin", "Jazoirni ozod qilgan sarkarda")]),
]
