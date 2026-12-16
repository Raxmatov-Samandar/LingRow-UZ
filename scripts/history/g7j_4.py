"""7-sinf «Jahon tarixi» (2022) — 8, 9-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan."""
from helpers import mcq, tf, topic

CHAPTER = "II bob. V–XIII asrlarda Osiyo va Amerika"

TEXT = {
    8: [
        "## Arabiston va uning aholisi",
        "Arab qabilalari Arabiston yarimoroli va unga tutash hududlarda yashagan. Ular somiy (semit) tilli xalqlardan bo'lib, bu til oilasiga yahudiylar, ossuriylar, finikiyaliklar va oromiylar ham kiradi; bu xalqlar qadimda Akkad, Bobil, Isroil podsholiklarini tuzgan. Ko'chmanchi arablar — badaviylar (sahroyilar) tuyachilik, qo'ychilik va yilqichilik bilan shug'ullanib, yaylovdan yaylovga ko'chib yurgan. Ular tuya suti va go'shtini iste'mol qilgan, junidan mato va chodir uchun kigiz tayyorlagan, tuyada yurib jang qilgan. Bir o'rkachli tuya bir necha kun suvsiz yura olgan va bir necha yuz kilo yuk ko'targan. Teridan tayyorlangan suv idishi — meshni ham badaviylar ixtiro qilgan deb hisoblanadi.",
        "## Savdo yo'llari va shaharlar",
        "Yarimorolning janubi va g'arbidagi o'troq aholi soy va quduqlar bo'yida xurmo bog'lari va uzumzorlar barpo etgan. Vizantiyadan Sharqiy Afrika va Hindistonga boradigan karvon yo'llari shu yerlardan o'tgan, yo'llar bo'yida shaharlar paydo bo'lgan. Ulardan biri — Makka ko'chmanchilar va mahalliy aholining savdo markazi edi. Eng rivojlangan viloyatlar Yaman va Xijoz bo'lgan; Yaman \"baxtli\" ma'nosini anglatgan va unumdor yerlari, xurmozorlari bilan mashhur edi. Hindistondan Vizantiyaga ziravor, ipak va marvarid tashiladigan yo'l bo'yida Xijoz va Yaman sohillarida shaharlar o'sgan.",
        "## Islomdan oldingi e'tiqodlar",
        "Arablarning ko'pchiligi ko'p xudolikka e'tiqod qilgan: quyosh, oy va yulduzlarga sig'ingan, har qabila o'z ilohlarini e'zozlagan. Makkadagi Ka'ba umumiy ziyoratgoh bo'lib, unda qabilalarning but va sanamlari saqlangan. VI–VII asrlarda aholi ko'payib, suv va yaylov uchun kurash kuchaydi, harbiy o'ljalar sardorlarni boyitib, urug'chilik tuzumining inqirozini tezlashtirdi.",
        "## Payg'ambar Muhammad (s.a.v.)",
        "Islom tarixchilariga ko'ra, Muhammad (s.a.v.) 570-yilda Makkada quraysh qabilasining hoshimiylar urug'iga mansub oilada tug'ilgan. Otalari Abdulloh u tug'ilmasdan vafot etgan, olti oyligidan banu sa'dlik Halima tarbiyasida to'rt yil ko'chmanchilar orasida yashagan. Olti yoshida onalari Omina, keyin bobosi Abdulmuttalib vafot etib, uni amakisi Abu Tolib tarbiyalagan. 12 yoshidan chorva boqqan, so'ng savdo ishlari bilan Suriyaga, Xalab va Damashqqa borgan. Islom manbalariga ko'ra, 610-yildan unga vahiy kela boshlagan; qirq yoshida payg'ambarlikni e'lon qilib, yigirma uch yil odamlarni islomga da'vat qilgan. Qur'on (\"qiroat\", \"o'qish\") yigirma uch yil davomida nozil bo'lgan va 114 suradan iborat.",
        "## Hijrat",
        "Makka savdogarlari, ayniqsa quraysh zodagonlari yangi ta'limotga qarshi chiqdi, chunki ko'p xudolikdan voz kechish ularga moddiy zarar keltirishidan qo'rqishgan. 622-yilda Muhammad (s.a.v.) va sahobalari Yasrib shahriga ko'chib o'tdi va unga Madina (\"payg'ambar shahri\") nomi berildi. Bu ko'chish — hijrat musulmon yil hisobining boshlanishi deb qabul qilingan. Makkadan ko'chib kelganlar muhojirlar, Madinada islomni qabul qilganlar ansorlar deb atalgan. Madinada ilk masjid qurildi, sudxo'rlik, ichkilik va qimor taqiqlandi. 630-yilda Makka jangsiz egallanib, Ka'badan butlar chiqarib tashlandi va u musulmonlarning asosiy ziyoratgohiga aylandi. Muhammad (s.a.v.) 632-yilda Madinada vafot etgan. VII asrda Arabiston qabilalari islom asosida yagona davlatga birlashdi.",
        "## Islomning besh arkoni va mazhablar",
        "Islom (\"itoat etish\", \"o'zini Alloh irodasiga topshirish\") buddaviylik va xristianlikdan keyingi jahon dinlaridan biridir. Uning besh ustuni bor: iymon (Allohning birligi va Muhammad (s.a.v.) payg'ambarligiga ishonish), kuniga besh vaqt namoz, Ramazon oyida ro'za, moli nisobga yetgan kishining zakot berishi va imkoni bo'lsa haj. Ro'zadan keyin Ramazon hayiti, undan yetmish kun o'tib Qurbon hayiti nishonlanadi. Islomda ikki asosiy yo'nalish bor — sunniylik va shialik (Ali tarafdorlari); uchinchi yo'nalish — xorijiylar keyinchalik yo'qolib ketgan. Sunniylikda to'rt teng fiqhiy mazhab — Hanafiy, Shofe'iy, Molikiy, Hanbaliy, ikki aqidaviy ta'limot — Ash'ariy va Moturidiy mavjud. O'rta Osiyoda, xususan O'zbekistonda hanafiylik mazhabi keng tarqalgan.",
    ],
    9: [
        "## Choryorlar davri",
        "Muhammad (s.a.v.) vafotidan so'ng hokimiyat uning eng yaqin sahobalariga o'tdi. Davlat rahbari xalifa (\"o'rinbosar\"), davlat esa Xalifalik deb atala boshladi. Dastlabki to'rt xalifa xulafoi roshidin — \"to'g'ri yo'ldan boruvchi xalifalar\" yoki choryorlar (forscha \"to'rt do'st\") deb ataladi. Abu Bakr (632–634) davrida Arabiston aholisi islomni to'liq qabul qildi, qo'zg'olonlar bostirildi, Iroq va Suriyani fath etish boshlandi; Maslahat kengashi tuzilib, viloyatlarga voliylar tayinlandi.",
        "Umar ibn Xattob (634–644) davrida Vizantiya qo'shinlari yengilib, Suriya, Falastin, Misr, Eronning katta qismi va Shimoliy Afrika sohillari egallandi. Soliq tizimi ishlab chiqildi, devon ro'yxatidagi xizmatchilarga maosh to'lash joriy etildi, 637-yilda hijriy yil hisobi kiritildi. Adolati uchun uni \"Umari odil\" deyishgan. Usmon (644–656) davrida Sosoniylar Eroni fathi tugab, arablar Amudaryo bo'ylariga chiqdi; uning buyrug'i bilan Qur'on matni bir kitobga jamlanib, turli o'lkalarga tarqatildi — shulardan biri hozir O'zbekiston musulmonlari idorasida saqlanmoqda. Ali ibn Abu Tolib (656–661) hokimiyatini hamma tan olmadi: tarafdorlari shialar, raqiblari xorijiylar deb atala boshladi va Ali xorijiylar tomonidan o'ldirildi.",
        "## Umaviylar",
        "661-yilda hokimiyatni Umaviylar sulolasi asoschisi Muoviya I egalladi. Umaviylar (661–750) poytaxtni Damashqqa ko'chirdi, Suriya markaziy viloyatga aylandi. Xalifalik merosiy bo'ldi, davlat xazinasi va arxivi tuzildi, arab tili davlat tili deb e'lon qilindi. 711–714-yillarda Jabal at-Tariq boshchiligidagi qo'shin Pireney yarimorolidagi Vestgot qirolligini bo'ysundirdi; arablarning shimolga siljishi 732-yilgi Puate jangida to'xtatildi. Sharqda Tabariston, Jurjon, Movarounnahr va Hind daryosigacha bo'lgan yerlar egallandi. Ammo tez-tez bo'lgan xalq qo'zg'olonlari Umaviylarni zaiflashtirdi.",
        "## Abbosiylar",
        "VIII asr o'rtasida hokimiyat Payg'ambarning amakisi Abbos avlodlari — Abbosiylar (750–1258) qo'liga o'tdi. Ular poytaxtni Bag'dodga (\"Xudoning in'omi\") ko'chirdi. Sulolaning eng mashhur xalifasi Horun ar-Rashid (786–809) edi. Musulmon bo'lmaganlar davlat xizmatiga olinmagan va ko'proq soliq to'lagan, shuning uchun ko'pchilik islomni qabul qilib, arab tilini o'rgandi va aholining asosiy qismi musulmonga aylandi. Xalifalik hududlarida turli xalqlar yutuqlari jamlanib, ilm-fan, adabiyot va san'at yuksak rivojlandi.",
        "## Xalifalikning inqirozi",
        "Qo'zg'olonlar va hokimiyat uchun kurash siyosiy inqirozni boshlab berdi. 756-yilda Ispaniyada birinchi mustaqil amirlik ajralib chiqdi (keyinchalik Qurdoba amirligi). IX asrdan Misr, Eron, Movarounnahr va Xuroson mustaqil bo'lib, Abbosiylarda faqat Yaqin Sharq va Arabiston qoldi. 1055-yilda saljuqiy turklar Bag'dodni egallab, xalifani dunyoviy ishlardan chetlatdi. 1258-yilda mo'g'ul xoni Xuloku Bag'dodni olgach, Arab xalifaligi barham topdi.",
    ],
}

TOPICS = [
    topic(8, "Yangi din beshigi", TEXT[8], [
        tf("Arablar somiy (semit) tilli xalqlarga mansub.", "T", "Bu oilaga yahudiylar, ossuriylar, finikiyaliklar ham kiradi."),
        tf("Hijrat musulmon yil hisobining boshlanishi deb qabul qilingan.", "T", "622-yil."),
        tf("Qur'on 104 suradan iborat.", "F", "Qur'on 114 suradan iborat."),
        tf("Makkada islomgacha davlat universiteti bo'lgan.", "N", "Matnda bunday ma'lumot yo'q."),
        mcq("Yasrib shahriga qanday yangi nom berildi?", ["Madina", "Makka", "Kufa", "Basra"], "Madina — \"payg'ambar shahri\"."),
        mcq("Makka qaysi yili jangsiz egallandi?", ["630-yil", "622-yil", "610-yil", "632-yil"], "630-yilda."),
        mcq("Madinada islomni qabul qilganlar qanday atalgan?", ["Ansorlar", "Muhojirlar", "Badaviylar", "Xorijiylar"], "Ko'chib kelganlar esa muhojirlar."),
        mcq("O'zbekistonda qaysi mazhab keng tarqalgan?", ["Hanafiy", "Shofe'iy", "Molikiy", "Hanbaliy"], "Hanafiylik mazhabi."),
    ], terms=[
        ("Badaviylar", "ko'chmanchi arablar (sahroyilar)"),
        ("Hijrat", "622-yilgi Makkadan Madinaga ko'chish"),
        ("Muhojirlar", "Makkadan Madinaga ko'chib kelganlar"),
        ("Ansorlar", "Madinada islomni qabul qilgan tarafdorlar"),
        ("Mazhab", "diniy masalalardagi yo'nalish, yo'l"),
    ], dates=[
        ("570-yil", "Muhammad (s.a.v.) tug'ilgan"),
        ("610-yil", "vahiy kela boshlagan"),
        ("622-yil", "Hijrat"),
        ("630-yil", "Makka jangsiz egallandi"),
        ("632-yil", "Muhammad (s.a.v.) vafoti"),
    ], people=[
        ("Abu Tolib", "Muhammad (s.a.v.) ning amakisi, tarbiyachisi"),
        ("Halima", "Muhammad (s.a.v.) ni go'dakligida tarbiyalagan banu sa'dlik ayol"),
    ]),

    topic(9, "Arab xalifaligi: islom dunyosining barpo etilishi", TEXT[9], [
        tf("Hijriy yil hisobi Umar ibn Xattob davrida joriy etilgan.", "T", "637-yilda."),
        tf("Umaviylar poytaxtni Bag'dodga ko'chirgan.", "F", "Umaviylar poytaxti Damashq; Bag'dodga Abbosiylar ko'chirgan."),
        tf("Usmon davrida Qur'on matni bir kitobga jamlangan.", "T", "Va turli o'lkalarga tarqatilgan."),
        tf("Horun ar-Rashid Hindistonni to'liq bosib olgan.", "N", "Matnda bunday ma'lumot yo'q."),
        mcq("Birinchi xalifa kim bo'lgan?", ["Abu Bakr", "Umar ibn Xattob", "Usmon", "Ali ibn Abu Tolib"], "Abu Bakr (632–634)."),
        mcq("Umaviylar sulolasining asoschisi kim?", ["Muoviya I", "Abbos", "Horun ar-Rashid", "Jabal at-Tariq"], "661-yilda hokimiyatni egallagan."),
        mcq("Arab xalifaligi qaysi yili barham topdi?", ["1258-yil", "1055-yil", "750-yil", "756-yil"], "Xuloku Bag'dodni egallagach."),
        mcq("Abbosiylar sulolasining eng mashhur xalifasi kim?", ["Horun ar-Rashid", "Muoviya I", "Umar", "Usmon"], "Horun ar-Rashid (786–809)."),
    ], terms=[
        ("Xalifa", "\"o'rinbosar\" — musulmon davlati rahbari"),
        ("Choryorlar", "dastlabki to'rt xalifa (\"to'rt do'st\")"),
        ("Voliy", "viloyat hokimi"),
        ("Devon", "davlat xizmatchilari ro'yxati, idora"),
    ], dates=[
        ("632–661-yillar", "Xulafoi roshidin davri"),
        ("637-yil", "hijriy taqvim joriy etildi"),
        ("661–750-yillar", "Umaviylar"),
        ("711–714-yillar", "Pireney yarimoroli fath etildi"),
        ("750–1258-yillar", "Abbosiylar"),
        ("1258-yil", "Xuloku Bag'dodni egalladi — xalifalik tugadi"),
    ], people=[
        ("Abu Bakr", "birinchi xalifa (632–634)"),
        ("Umar ibn Xattob", "\"Umari odil\", ikkinchi xalifa (634–644)"),
        ("Usmon", "Qur'onni jamlatgan xalifa (644–656)"),
        ("Ali ibn Abu Tolib", "to'rtinchi xalifa (656–661)"),
        ("Muoviya I", "Umaviylar sulolasi asoschisi"),
        ("Horun ar-Rashid", "Abbosiylar xalifasi (786–809)"),
    ]),
]
