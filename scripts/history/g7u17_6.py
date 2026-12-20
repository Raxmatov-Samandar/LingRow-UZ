"""7-sinf «O'zbekiston tarixi» (2017) — IV bob, 26–29-§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Beruniy Yer Quyosh atrofida aylanishini qat'iy isbotlamagan, balki mumkin deb bilgan; «birinchi globus» da'vosi kiritilmadi (globus antik davrda ham bo'lgan).
- Farobiyning 70 tilni bilgani — rivoyat; matnga kiritilmadi.
- Xonbandi muhandislari Paskal qonunini bilgan degan xulosa kiritilmadi: ular suv bosimini amalda hisobga olgan.
"""
from helpers import mcq, tf, topic

CHAPTER = "IV bob. Ajdodlarimizning ilmiy merosi"

TEXT = {
    26: [
        "## Donishmandlik uyi",
        "IX asrda Bag'dodda \"Bayt ul-hikma\" — \"Donishmandlik uyi\" ishlagan. Unda kutubxona va rasadxona bo'lgan. Olimlar yunon va hind kitoblarini arab tiliga tarjima qilgan. Bu yerda yurtimizdan borgan olimlar ham ishlagan. Arab tili o'sha davrda fan tili edi.",
        "## Xorazmiy va Farg'oniy",
        "Muhammad al-Xorazmiy (783–850) matematik, astronom va geograf edi. \"Algebra\" so'zi uning \"Al-jabr\" kitobidan kelib chiqqan. \"Algoritm\" so'zi esa uning ismidan olingan. U o'nlik sanoq tizimini dunyoga yoydi. Quvalik Ahmad al-Farg'oniy yulduzlarni o'rgangan. 861-yilda u Nil suvini o'lchaydigan inshootni tiklagan. Yevropada uni Alfraganus deyishgan.",
        "## Ma'mun akademiyasi",
        "1004-yilda Gurganchda olimlar markazi tuzildi. Uni keyin Ma'mun akademiyasi deb atashdi. U yerda Beruniy va Ibn Sino ishlagan. 1017-yilda Mahmud G'aznaviy Xorazmni olgach, markaz tugadi.",
        "## Farobiy va Ibn Sino",
        "Abu Nasr Farobiy (873–950) buyuk faylasuf edi. Uni \"Ikkinchi muallim\" deb atashgan, birinchisi Aristotel hisoblangan. U \"Fozil odamlar shahri\" asarida adolatli jamiyat haqida yozgan. Abu Ali ibn Sino (980–1037) Buxoro yaqinidagi Afshonada tug'ilgan. Uning \"Tib qonunlari\" kitobidan Yevropa shifokorlari ham asrlar davomida o'qigan. G'arbda u Avitsenna deb tanilgan.",
        "## Beruniy",
        "Abu Rayhon Beruniy (973–1048) Katda tug'ilgan. U 160 dan ortiq asar yozgan. U Yerning dumaloqligini asoslagan va aylanasini o'lchashning yangi usulini topgan. Okean ortida noma'lum quruqlik borligini taxmin qilgan. \"Hindiston\" kitobida bu xalqning dini, ilmi va odatlarini xolis yozgan.",
    ],
    27: [
        "## Turkiy adabiyot",
        "XI–XII asrlarda turkiy tilda yirik asarlar yozildi. Ular og'zaki ijod, dostonlar va maqollarga tayangan. Bu asarlar eski o'zbek adabiy tilining shakllanishida muhim bosqich bo'ldi.",
        "## Mahmud Zamaxshariy",
        "U 1075-yilda Xorazmning Zamaxshar qishlog'ida tug'ilgan. Ko'p shaharlarda o'qigan va 50 dan ortiq asar yozgan. Arab tili grammatikasiga oid \"Al-Mufassal\" kitobi mashhur. Qur'on tafsiri \"Al-Kashshof\" hozir ham o'rganiladi. Makkada uzoq yashagani uchun uni \"Jorulloh\" — \"Allohning qo'shnisi\" deb atashgan. U \"Arab va g'ayri arablar ustozi\" degan nom ham olgan.",
        "## Yusuf Xos Hojib",
        "Yusuf Bolasog'unda tug'ilgan. 1069–1070-yillarda \"Qutadg'u bilig\" dostonini yozdi. Nomining ma'nosi — \"Saodatga eltuvchi bilim\". Unda adolatli hukmdor, odob va ilm haqida gap boradi. Asar qoraxoniy hukmdorga yoqdi va u Yusufga \"Xos hojib\" lavozimini berdi.",
        "## Mahmud Koshg'ariy",
        "Mahmud Koshg'ariy o'n besh yil turkiy xalqlar orasida yurdi. U so'zlar, maqollar, qo'shiqlar va urf-odatlarni yig'di. 1072-yilda \"Devonu lug'otit turk\" asarini tugatdi. Bu turkiy so'zlarning arabcha izohli lug'atidir. Kitobda dunyo xaritasi ham bor. U turkiy xalqlar tilini o'rgangan birinchi olim hisoblanadi.",
        "## Ahmad Yugnakiy",
        "XII asrda yashagan Ahmad Yugnakiydan bizga bitta asar qolgan. U \"Hibat ul-haqoyiq\" — \"Haqiqatlar tuhfasi\" deb ataladi. Shoir odamlarni ilm olishga, saxiy va kamtar bo'lishga chaqiradi. U o'zini shoirdan ko'ra odob o'rgatuvchi muallim deb bilgan.",
    ],
    28: [
        "## Hadis ilmi",
        "Hadis — Muhammad payg'ambarning so'zlari va ishlari haqidagi rivoyat. Imom al-Buxoriy (810–870) minglab hadislarni tekshirib, eng ishonchlilarini tanlagan. Uning \"Al-jome' as-sahih\" to'plamiga 7275 ta hadis kirgan. Uning shogirdi Abu Iso at-Termiziy ham mashhur muhaddis bo'lgan.",
        "## Moturidiy va Marg'inoniy",
        "Abu Mansur al-Moturidiy (870–944) Samarqandda yashagan. U islom e'tiqodini tushuntiruvchi kalom ilmini rivojlantirgan. Burhoniddin al-Marg'inoniy (1117-yilda tug'ilgan) huquqshunos edi. Uning \"Hidoya\" asari asrlar davomida qozilar uchun qo'llanma bo'lgan. Buxoro \"Qubbat ul-islom\" — \"Islom gumbazi\" degan nom olgan.",
        "## Tasavvuf nima?",
        "Tasavvuf odamni poklik, halollik va kamtarlikka chorlovchi ta'limotdir. Unga ergashganlar so'fiylar deyilgan. Tasavvuf yo'li tariqat deb ataladi. Yurtimizda uchta katta tariqat shakllangan.",
        "## Yassaviya va Kubroviya",
        "Ahmad Yassaviy XII asrda Yassaviya tariqatiga asos soldi. Uning \"Hikmat\"lari oddiy turkiy tilda yozilgan. Bu yo'lda dunyo rohatidan voz kechish talab qilingan. Najmiddin Kubro esa Xorazmda Kubroviyani yaratdi. U tarkidunyochilikni rad etgan. Vatan va xalq bilan birga bo'lishni muhim deb bilgan.",
        "## Naqshbandiya",
        "Bahouddin Naqshband 1318-yilda Buxoro yaqinida tug'ilgan. U matoga gul bosuvchi hunarmand bo'lgan. Uning mashhur shiori bor: \"Ko'ngil Allohda, qo'l mehnatda bo'lsin\". Bu tariqat halol mehnat qilishga, muhtojlarga yordam berishga chaqiradi. Keyinchalik Navoiy va Jomiy ham uning g'oyalariga ergashgan.",
    ],
    29: [
        "## Binolar",
        "IX–XII asrlarda shaharlarda ko'p masjid, madrasa, minora va karvonsaroy qurildi. Buxorodagi Ismoil Somoniy maqbarasi pishiq g'ishtdan ishlangan. Minorai Kalon, Vobkent va Jarqo'rg'on minoralari ham shu davrga tegishli. G'ishtlarni turlicha terib, chiroyli naqsh hosil qilingan.",
        "## Suv inshootlari",
        "Ustalar ko'prik, sardoba va yerosti kanallari — korizlar qurgan. Sardoba — usti yopiq suv ombori. X asrda Nurota tog'larida Xonbandi to'g'oni qurildi. U katta suv omborini hosil qilgan. To'g'on granit va suvga chidamli qorishmadan tiklangan. Ustalar suv bosimi va zilzila kuchini ham hisobga olgan.",
        "## Uylar",
        "Oddiy uylar paxsa va xom g'ishtdan qurilgan. X asrdan sinchli binolar ko'paygan. Sinch — yog'ochdan yasalgan karkas. Uning orasi g'isht bilan to'ldirilgan. Bunday uylar zilzilaga chidamli bo'lgan. Bu usul hozir ham qo'llanadi.",
        "## Naqqoshlik va xattotlik",
        "Peshtoq, eshik va devorlar o'yma naqsh va yozuvlar bilan bezatilgan. O'sha davrda kitob bosish yo'q edi, hamma kitob qo'lda ko'chirilgan. Shuning uchun chiroyli yozuv san'ati — xattotlik juda qadrlangan. Xattotlar qo'lyozmalarni ham, binolarni ham bezagan.",
        "## Musiqa",
        "Bayram va to'ylar musiqasiz o'tmagan. Sozandalar ud, tanbur, qo'biz, rubob, nay, surnay va karnay chalgan. Shu davrda yaratilgan \"Rost\", \"Navo\" va \"Buzruk\" kabi kuylar keyin shashmaqomga asos bo'lgan. Shashmaqom — o'zbek va tojik xalqlarining mumtoz kuy va ashulalar to'plami. Musiqa she'riyat bilan birga rivojlangan.",
    ],
}

TOPICS = [
    topic(26, "Movarounnahr va Xorazmning madaniy hayoti", TEXT[26], [
        tf("\"Algoritm\" so'zi Xorazmiy ismidan kelib chiqqan.", "T", "Lotincha tarjimalar orqali tarqalgan."),
        tf("Ibn Sino Farg'onada tug'ilgan.", "F", "U Buxoro yaqinidagi Afshonada tug'ilgan."),
        tf("Farobiyni \"Ikkinchi muallim\" deb atashgan.", "T", "Birinchisi — Aristotel."),
        tf("\"Hindiston\" asarini Farg'oniy yozgan.", "F", "Uni Beruniy yozgan."),
        mcq("\"Bayt ul-hikma\" qayerda bo'lgan?", ["Bag'dodda", "Gurganchda", "G'aznada", "Buxoroda"], "IX asrda."),
        mcq("\"Tib qonunlari\" muallifi kim?", ["Ibn Sino", "Beruniy", "Xorazmiy", "Farobiy"], "Yevropada ham o'qitilgan."),
        mcq("Farg'oniy Misrda nimani tikladi?", ["Nil suvini o'lchash inshootini", "Piramidani", "Mayoqni", "Kutubxonani"], "861-yilda."),
        mcq("Ma'mun akademiyasi nega tugadi?", ["Mahmud G'aznaviy Xorazmni oldi", "Olimlar janjallashdi", "Suv bosdi", "Arablar yopdi"], "Olimlar G'aznaga olib ketildi."),
    ], terms=[
        ("Bayt ul-hikma", "Bag'doddagi \"Donishmandlik uyi\""),
        ("Zij", "astronomik jadval"),
        ("Ma'mun akademiyasi", "1004-yilda Gurganchda tuzilgan ilm markazi"),
    ], dates=[
        ("1004-yil", "Ma'mun akademiyasi tuzildi"),
        ("1017-yil", "akademiya faoliyati to'xtadi"),
    ], people=[
        ("Al-Xorazmiy", "algebra asoschisi (783–850)"),
        ("Al-Farg'oniy", "astronom (797–865)"),
        ("Farobiy", "faylasuf (873–950)"),
        ("Ibn Sino", "tabib va olim (980–1037)"),
        ("Beruniy", "qomusiy olim (973–1048)"),
    ]),

    topic(27, "Adabiyot", TEXT[27], [
        tf("\"Qutadg'u bilig\" — \"Saodatga eltuvchi bilim\".", "T", "Yusuf Xos Hojib dostoni."),
        tf("Zamaxshariy faqat turkiy she'r yozgan.", "F", "U arab tili va tafsir olimi."),
        tf("Koshg'ariy kitobida dunyo xaritasi bor.", "T", "Lug'atga ilova qilingan."),
        tf("Yugnakiydan o'nta doston qolgan.", "F", "Faqat \"Hibat ul-haqoyiq\" qolgan."),
        mcq("\"Devonu lug'otit turk\" qanday asar?", ["Turkiy so'zlarning izohli lug'ati", "Jang tarixi", "Tibbiyot kitobi", "Soliq ro'yxati"], "So'zlar arab tilida izohlangan."),
        mcq("\"Jorulloh\" kimning nomi?", ["Zamaxshariyning", "Yugnakiyning", "Koshg'ariyning", "Yusufning"], "U Makkada uzoq yashagan."),
        mcq("Yusuf qayerda tug'ilgan?", ["Bolasog'unda", "Bag'dodda", "Termizda", "G'aznada"], "Qoraxoniylar shahrida."),
        mcq("Koshg'ariy ma'lumotni qanday yig'di?", ["Xalq orasida 15 yil yurib", "Faqat kutubxonada", "Elchilardan so'rab", "Tushida ko'rib"], "Til va odatlarni joyida o'rgangan."),
    ], terms=[
        ("Doston", "katta she'riy asar"),
        ("Tafsir", "Qur'on ma'nolarining sharhi"),
        ("Devon", "she'r yoki so'zlar to'plami"),
    ], dates=[
        ("1069–1070-yillar", "\"Qutadg'u bilig\""),
        ("1072-yil", "\"Devonu lug'otit turk\""),
    ], people=[
        ("Mahmud Zamaxshariy", "tilshunos va mufassir"),
        ("Yusuf Xos Hojib", "\"Qutadg'u bilig\" muallifi"),
        ("Mahmud Koshg'ariy", "birinchi turkolog olim"),
        ("Ahmad Yugnakiy", "\"Hibat ul-haqoyiq\" muallifi"),
    ]),

    topic(28, "Diniy bilimlarning rivojlanishi", TEXT[28], [
        tf("Imom al-Buxoriy mashhur muhaddis.", "T", "U hadis to'plagan."),
        tf("Kubroviya tarkidunyochilikni talab qilgan.", "F", "U tarkidunyochilikni rad etgan."),
        tf("\"Hidoya\" muallifi al-Marg'inoniy.", "T", "Bu huquqshunoslik asari."),
        tf("Naqshbandiya mehnat qilmaslikka chaqiradi.", "F", "Aksincha, halol mehnatga chaqiradi."),
        mcq("Yassaviya tariqatiga kim asos solgan?", ["Ahmad Yassaviy", "Najmiddin Kubro", "Al-Moturidiy", "At-Termiziy"], "XII asrda."),
        mcq("\"Ko'ngil Allohda, qo'l mehnatda\" kimning shiori?", ["Bahouddin Naqshbandning", "Ahmad Yassaviyning", "Al-Buxoriyning", "Beruniyning"], "Naqshbandiya mohiyati."),
        mcq("Fiqh nima?", ["Islom huquqshunosligi", "Musiqa ilmi", "Tibbiyot", "Yulduzlar ilmi"], "Marg'inoniy shu sohada ishlagan."),
        mcq("Moturidiy qaysi shaharda yashagan?", ["Samarqandda", "Urganchda", "Bag'dodda", "Makkada"], "U kalom olimi."),
    ], terms=[
        ("Hadis", "payg'ambar so'zlari va ishlari haqidagi rivoyat"),
        ("Muhaddis", "hadis olimi"),
        ("Tasavvuf", "poklik va kamolotga chorlovchi ta'limot"),
        ("Tariqat", "tasavvuf yo'li"),
    ], dates=[
        ("810–870-yillar", "Imom al-Buxoriy hayoti"),
        ("1318-yil", "Bahouddin Naqshband tavalludi"),
    ], people=[
        ("Imom al-Buxoriy", "buyuk muhaddis"),
        ("Al-Moturidiy", "kalom olimi"),
        ("Al-Marg'inoniy", "huquqshunos"),
        ("Ahmad Yassaviy", "Yassaviya asoschisi"),
        ("Bahouddin Naqshband", "Naqshbandiya asoschisi"),
    ]),

    topic(29, "Me'morchilik, san'at va musiqa", TEXT[29], [
        tf("Ismoil Somoniy maqbarasi Buxoroda.", "T", "Pishiq g'ishtdan qurilgan."),
        tf("Xonbandi — musiqa asbobi.", "F", "U Nurotadagi to'g'on."),
        tf("O'sha davrda kitoblar qo'lda ko'chirilgan.", "T", "Bosmaxona yo'q edi."),
        tf("Sinchli uylar zilzilaga chidamsiz bo'lgan.", "F", "Yog'och karkas ularni chidamli qilgan."),
        mcq("Sardoba nima?", ["Usti yopiq suv ombori", "Minora", "Cholg'u", "Bozor"], "Cho'l yo'llarida foydali bo'lgan."),
        mcq("Shashmaqom nima?", ["Mumtoz kuy va ashulalar to'plami", "Bino turi", "Xat uslubi", "Shahar nomi"], "\"Shash\" — olti degani."),
        mcq("Xattotlik nima?", ["Chiroyli yozuv san'ati", "Tosh yo'nish", "Uy qurish", "Raqs"], "Qo'lyozmalar uchun muhim edi."),
        mcq("Qaysi minora Surxondaryoda?", ["Jarqo'rg'on", "Minorai Kalon", "Vobkent", "Xonbandi"], "XII asr yodgorligi."),
    ], terms=[
        ("Sardoba", "usti yopiq suv ombori"),
        ("Koriz", "yerosti suv kanali"),
        ("Sinch", "imoratning yog'och karkasi"),
        ("Xattotlik", "chiroyli yozuv san'ati"),
    ], dates=[
        ("X asr", "Xonbandi to'g'oni"),
        ("XII asr", "Minorai Kalon, Vobkent va Jarqo'rg'on minoralari"),
    ]),
]
