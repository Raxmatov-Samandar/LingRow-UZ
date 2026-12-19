"""9-sinf «O'zbekiston tarixi» (2019) — 13–16-§§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- S. Duxovskoy 1898–1900-yillarda general-gubernator bo'lgan; Palen taftishi 1908–1909-yillar.
- 1886-yilgi Nizom 1887-yil 1-yanvardan kuchga kirgan (sana kun bilan berilmadi).
- F. Girs taftishi 1882–1883-yillar deb umumlashtirildi.
- Orenburg–Toshkent temiryo'li 1905-yilda qurib bitkazilib, 1906-yil boshida ochilgan.
- "Paxta neft va oltindan keyingi o'rinda" degan tasdiqlanmagan gap tushirildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "III bo'lim. Rossiya imperiyasining Turkistondagi mustamlakachilik siyosati"

TEXT = {
    13: [
        "## Harbiy-xalq boshqaruvi",
        "Bosib olingan o'lkani ushlab turish uchun imperiya o'ziga mos boshqaruv tartibini sinab-o'zgartirib bordi. 1865-yil 6-avgustdagi Muvaqqat nizom bilan Turkiston viloyatida \"harbiy-xalq boshqaruvi\" joriy qilindi: gubernator qo'lida harbiy va fuqarolik hokimiyati birlashdi, bo'lim boshliqlari bir vaqtda harbiy komendant edi. 1908–1909-yillarda o'lkani taftish qilgan senator K. Palen ham eng kichik lavozimgacha harbiylar qo'lida ekanini yozgan.",
        "## Boshqaruv zinapoyasi",
        "O'lka viloyatlarga bo'linib, ularni harbiy gubernatorlar boshqargan; viloyatlar uyezdlarga, uyezdlar uchastkalar va volostlarga, volostlar qishloq va ovullarga bo'lingan. General-gubernator devoni imperiyadagi biror guberniyada bo'lmagan katta vakolatga ega edi. Mahalliy aholiga faqat eng quyi lavozimlar — volost boshlig'i (mingboshi), qishloq oqsoqoli, ovul boshlig'i, qozi, biy, ariq oqsoqoli, mirob, ellikboshi berilgan va ular saylab qo'yilgan. Dastlab aholining turmushiga keskin aralashish isyonga olib kelishi mumkinligi va o'lkani biladigan odamlar yo'qligi uchun quyi boshqaruv va soliq tizimi saqlandi. 1867-yilgi nizom loyihasiga ko'ra oqsoqollik 100–200 xonadon, volost 1000–2000 o'tovdan iborat bo'lishi kerak edi.",
        "## Shahar dumasi va 1886-yilgi Nizom",
        "1877-yilda Toshkentda Shahar nizomi joriy qilindi: shahar xo'jaligini Duma boshqarardi, ammo 80 ming mahalliy aholiga deputatlarning faqat uchdan biri, ancha kam sonli rus aholisiga esa uchdan ikkisi tegardi. 1886-yilda Aleksandr III \"Turkiston o'lkasini idora qilish to'g'risidagi Nizom\"ni tasdiqladi: Zarafshon okrugi Samarqand viloyatiga aylantirildi, Qurama uyezdi Toshkent uyezdi deb ataldi, general-gubernator kengashi tuzildi. O'lka 1,7 million kv. km maydonga ega bo'lib, mahalliy aholi 1897-yilda 5 millionga yetgan, rus aholisi esa 1897-yilda 197 ming, 1911-yilda 400 mingga ko'paygan. Ko'chirib keltirilganlar mustamlaka siyosatining tayanchi bo'lishi kerak edi.",
    ],
    14: [
        "## Yer — davlat mulki",
        "Agrar o'lkada yer ustidan nazorat imperiya uchun ham iqtisodiy, ham siyosiy ahamiyatga ega edi. 1886-yilgi Nizomning yer tuzilishi bo'limiga ko'ra Turkiston yerlari, o'rmonlari va yer osti boyliklari davlat mulki deb e'lon qilindi, an'anaviy yirik yer egaligi tugatildi. Xususiy yerlar ham davlat solig'iga tortildi.",
        "## Vaqf yerlariga zarba",
        "Yangi vaqf hujjatlari faqat general-gubernator roziligi bilan tasdiqlanadigan, vaqf daromadlarini tekshirish esa viloyat ma'muriyatiga o'tadigan bo'ldi. Ilgari vaqf daromadi bilan maktab, madrasa va masjidlar ta'mirlanib, mudarris va imomlar ta'minlanardi. Nazorat mustamlaka amaldorlariga o'tgach, diniy va ta'lim muassasalarining ahvoli yomonlashdi — bu ulamolarga qarshi qaratilgan chora edi.",
        "## Ko'chirish siyosati",
        "Imperiya Sibir va Kavkazdagidek Turkistonga ham markaziy guberniyalardan dehqonlarni ko'chirdi. Ko'chib kelganlarga pul, uy-joy, yer va kredit berildi, ular 5 yil soliqdan ozod, keyingi 5 yil yarim soliq to'lagan, ular uchun maktab va cherkov qurilgan. 1875-yilda Avliyoota yonida birinchi rus qishlog'i paydo bo'ldi; 1875–1890-yillarda 1300 oila kelib, 19 qishloq tuzildi, faqat 1891–1892-yillarda yana 25 manzilgoh paydo bo'ldi. 1892-yildan o'zboshimcha ko'chib kelganlar ham imtiyoz oladigan bo'ldi. Unumdor yerlarning berilishi mahalliy aholining qattiq noroziligiga sabab bo'ldi.",
        "## Ikki qismli shaharlar",
        "Toshkent, Samarqand, Andijon kabi shaharlar ikkiga bo'lindi: ma'muriyat, harbiylar va ko'chib kelganlar yashaydigan \"yangi shahar\" va mahalliy aholining \"eski shahar\"i. Toshkentda ularning chegarasi Bo'zsuv anhori edi.",
    ],
    15: [
        "## Xonliklardagi sud",
        "Xonliklar davrida da'vogar o'zi ishongan qoziga murojaat qilgan, qozi avval tomonlarni yarashtirishga urinib, so'ng guvohlarni tinglab hukm chiqargan; qarordan norozilar qozikalonga murojaat qilgan. Qozilar bilimdon, adolatli va sovg'a olmasligi kerak bo'lgan kishilar edi.",
        "## Sudni mustamlakaga moslashtirish",
        "Podsho hukumati avval qozikalon lavozimini tugatib, hamma qozilarni tenglashtirdi. O'troq aholi uchun shariatga asoslangan qozi sudlari, ko'chmanchilar uchun odatga asoslangan biy sudlari saqlandi, ammo ularning vakolati faqat kichik ishlar — oilaviy nizolar va mayda janjallar bilan cheklanib, kuchli nazoratga olindi. Qozi 100 rublgacha bo'lgan ishlarni ko'rgan, 1000 rublgacha bo'lgan ishlarni xalq sudyalari qurultoyi hal qilgan. Qozi va biylar uch yilga saylangan, lekin saylov ma'muriyat xohishiga bog'liq bo'lib, poraxo'rlik avj oldi: lavozimni saqlash uchun qozilar amaldorlarga xizmat qiladigan bo'ldi.",
        "## Rus sudlari",
        "Rus aholisi va siyosiy jinoyatlar uchun imperiya qonunlari asosidagi sudlar ishlagan; general-gubernator o'lkaning bosh prokurori va oliy sudyasi ham edi. 1886-yilgi Nizom bilan uyezd sudlari o'rniga mirovoy sudyalar, viloyat sudlari, tergovchi va prokurorlar joriy etildi. 1898-yilda okrug sudlari va faqat Senatga bo'ysunadigan Toshkent sud palatasi tuzildi.",
        "## Politsiya tartiboti",
        "1881-yilgi Nizom general-gubernatorga istalgan joyda \"kuchaytirilgan\" yoki \"favqulodda qo'riqlash\" holatini e'lon qilish huquqini berdi; Turkiston 1892-yildan 1916-yilgacha shu holatda yashadi. Uyezd boshliqlari ispravnik huquqini olib, istalgan odamni yetti kunga qamash yoki jarimaga tortishi mumkin edi, uchastka pristavlari esa soliq yig'ish va aholini kuzatishga mas'ul bo'lgan. 1880-yillar boshida o'lkani tekshirgan F. Girs mahalliy aholini armiyaga chaqirmaslikni tavsiya qildi: hukumat xalq zamonaviy harbiy mahoratni o'rganib, uni o'ziga qarshi ishlatishidan qo'rqardi.",
    ],
    16: [
        "## Temiryo'llar",
        "Temiryo'llar avval harbiy maqsadda qurildi: Kaspiy bo'yidagi Krasnovodskdan Qizilarvat va Ashxobod orqali 1888-yilda Samarqandga poyezd keldi, 1899-yilda yo'l Toshkent orqali Andijongacha yetdi. Endi Kavkazdagi qo'shinlarni Kaspiy orqali olib o'tib, temiryo'lda tez joylashtirish mumkin edi. Paxta va Rossiya kapitalining kirib kelishi bilan yo'llarning iqtisodiy ahamiyati ham oshdi; 1905-yilda Orenburg–Toshkent temiryo'li qurib bitkazildi.",
        "## Iqtisodiyot imperiya xizmatida",
        "O'lkaga Rossiya kapitali, banklar va yangi texnologiyalar kirib keldi, ammo iqtisodiyot bir tomonlama rivojlandi. Asosan paxta tozalash va paxta yog'i zavodlari qurildi, tayyor gazlama esa Rossiyada to'qildi; jun va teri ham xomashyo holida olib ketildi. 1867–1900-yillarda 175 ta korxona ishga tushgan, ularda ko'pincha qo'l mehnati bo'lib, ish kuni 16 soatga yetgan, ishchilar himoyasiz edi. Rossiyaning arzon fabrika mollari mahalliy hunarmandlar bozorini sindirib, ko'pchilikni ishsiz qoldirdi. O'lkadan olingan foyda uni rivojlantirishga emas, imperiya xazinasi va rus sarmoyadorlariga ketdi.",
        "## Paxta yakkahokimligi",
        "Turkiston Rossiya to'qimachilik sanoati uchun asosiy paxta bazasiga aylantirildi. 1884-yildan hosildor amerika paxta navi ekila boshlandi. Yaylov va g'alla maydonlari paxtaga berilgani uchun, ayniqsa Farg'ona vodiysida, g'alla va go'sht chetdan keltirila boshlandi va narxlar keskin oshdi. Farg'ona, Sirdaryo va Samarqand viloyatlari asosiy paxta markazlari edi. Hukumat sug'orishni kengaytirishga urindi — 1911–1913-yillarda Mirzacho'lda yangi magistral kanal qurildi, ammo ko'p rejalar bajarilmay qoldi.",
    ],
}

TOPICS = [
    topic(13, "Turkiston general-gubernatorligining siyosiy-ma'muriy boshqaruv tizimi", TEXT[13], [
        tf("1865-yilgi Muvaqqat nizom harbiy-xalq boshqaruvini joriy qilgan.", "T", "Gubernator qo'lida harbiy va fuqarolik hokimiyati birlashgan."),
        tf("Mahalliy aholiga faqat quyi lavozimlar berilgan.", "T", "Volost boshlig'i, oqsoqol, qozi kabi."),
        tf("Toshkent dumasida deputatlarning ko'pchiligi mahalliy aholidan edi.", "F", "Mahalliy aholiga faqat uchdan bir o'rin berilgan."),
        tf("Viloyatlarni saylangan mahalliy hokimlar boshqargan.", "F", "Harbiy gubernatorlar boshqargan."),
        mcq("1886-yilgi Nizomni qaysi imperator tasdiqlagan?", ["Aleksandr III", "Aleksandr II", "Nikolay II", "Pyotr I"], "U Turkiston boshqaruvini qayta tuzgan."),
        mcq("1886-yilda Zarafshon okrugi nimaga aylantirildi?", ["Samarqand viloyatiga", "Farg'ona viloyatiga", "Sirdaryo viloyatiga", "Buxoro protektoratiga"], "Markazi Samarqand."),
        mcq("Uyezd qanday bo'linmalarga bo'lingan?", ["Uchastka va volostlarga", "Bekliklarga", "Viloyatlarga", "Gubernalarga"], "Volostlar qishloq va ovullarga."),
        mcq("Turkistonni 1908–1909-yillarda taftish qilgan senator kim?", ["K. Palen", "F. Girs", "S. Duxovskoy", "N. Korolkov"], "U harbiylar hukmronligini qayd etgan."),
    ], terms=[
        ("Uyezd", "tumanga teng ma'muriy birlik"),
        ("Volost", "bir necha qishloq yoki ovuldan iborat birlik"),
        ("Duma", "shahar o'zini o'zi boshqarish organi"),
        ("Komendant", "qal'a yoki tumandagi qo'shinlar boshlig'i"),
    ], dates=[
        ("1865-yil 6-avgust", "Muvaqqat nizom"),
        ("1877-yil", "Toshkentda Shahar nizomi"),
        ("1886-yil", "Turkiston o'lkasini idora qilish to'g'risidagi Nizom"),
    ], people=[
        ("K. Palen", "senator-taftishchi"),
    ]),

    topic(14, "Turkiston o'lkasida Rossiya imperiyasining yer-suv siyosati", TEXT[14], [
        tf("1886-yilgi Nizom bilan Turkiston yerlari davlat mulki deb e'lon qilingan.", "T", "O'rmon va yer osti boyliklari ham."),
        tf("Ko'chib kelganlar 5 yil soliqdan ozod qilingan.", "T", "Keyingi 5 yil yarim soliq to'lagan."),
        tf("Vaqf nazorati amaldorlarga o'tgach, madrasalar ahvoli yaxshilangan.", "F", "Ularning ahvoli yomonlashgan."),
        tf("Toshkentda yangi va eski shahar chegarasi Chirchiq daryosi bo'lgan.", "F", "Chegara Bo'zsuv anhori edi."),
        mcq("Birinchi rus dehqonlari manzilgohi qayerda paydo bo'lgan?", ["Avliyoota yonida", "Samarqandda", "Xivada", "Qo'qonda"], "1875-yilda."),
        mcq("Ko'chirish siyosatining asosiy maqsadi nima edi?", ["Mustamlakachilikka tayanch yaratish", "Mahalliy aholiga yer berish", "Vaqfni kengaytirish", "Hunarmandlarni qo'llab-quvvatlash"], "Ruslashtirish ham ko'zlangan."),
        mcq("Vaqf yerlari kimga qarashli edi?", ["Diniy muassasalarga", "Ko'chib kelganlarga", "Harbiylarga", "Savdogarlarga"], "Masjid va madrasalarga."),
        mcq("1875–1890-yillarda nechta rus qishlog'i tuzilgan?", ["19 ta", "175 ta", "25 ta", "2 ta"], "1300 oila ko'chib kelgan."),
    ], terms=[
        ("Ko'chirish siyosati", "imperiya aholisini o'lkaga joylashtirish"),
        ("Vaqf", "diniy muassasalarga atalgan mulk"),
    ], dates=[
        ("1875-yil", "birinchi rus qishlog'i"),
        ("1886-yil", "yerlar davlat mulki deb e'lon qilindi"),
        ("1892-yil", "o'zboshimcha ko'chganlarga ham imtiyozlar"),
    ], people=[]),

    topic(15, "Turkistonda sud tizimi va harbiy politsiya tartibotining o'rnatilishi", TEXT[15], [
        tf("Qozi sudlari shariat asosida ish ko'rgan.", "T", "O'troq aholi uchun."),
        tf("Turkiston 1892–1916-yillarda kuchaytirilgan qo'riqlov holatida bo'lgan.", "T", "1881-yilgi Nizom asosida."),
        tf("Podsho hukumati qozikalon lavozimini kuchaytirgan.", "F", "U bu lavozimni tugatgan."),
        tf("Mahalliy aholi muntazam armiyaga keng chaqirilgan.", "F", "Hukumat bundan qo'rqib, ularni chaqirmagan."),
        mcq("Ko'chmanchi aholi uchun qanday sud saqlangan?", ["Biy sudi", "Qozi sudi", "Okrug sudi", "Senat"], "Urf-odatga asoslangan."),
        mcq("1898-yilda qanday oliy sud organi tuzildi?", ["Toshkent sud palatasi", "Qozikalon mahkamasi", "Biylar qurultoyi", "Buxoro devoni"], "U Senatga bo'ysungan."),
        mcq("Uyezd politsiyasi boshlig'i qanday atalgan?", ["Ispravnik", "Pristav", "Mirob", "Oqsoqol"], "Odamlarni 7 kungacha qamay olgan."),
        mcq("Qozi sudi qancha miqdordagi da'volarni ko'rgan?", ["100 rublgacha", "1000 rublgacha", "10 ming rublgacha", "Cheksiz"], "Kattaroqlarini qurultoy ko'rgan."),
    ], terms=[
        ("Ispravnik", "uyezd politsiyasi boshlig'i"),
        ("Apellatsiya", "sud qaroridan shikoyat qilish"),
        ("Biy sudi", "urf-odatga asoslangan sud"),
        ("Zemstvo", "vakolati cheklangan mahalliy idora"),
    ], dates=[
        ("1881-yil", "qo'riqlash tadbirlari to'g'risidagi Nizom"),
        ("1892–1916-yillar", "kuchaytirilgan qo'riqlov holati"),
        ("1898-yil", "Toshkent sud palatasi"),
    ], people=[
        ("F. Girs", "o'lkani taftish qilgan amaldor"),
    ]),

    topic(16, "XIX asrning ikkinchi yarmi – XX asr boshlarida Turkistonda ijtimoiy-iqtisodiy ahvol", TEXT[16], [
        tf("1888-yilda Samarqandga birinchi poyezd kelgan.", "T", "Krasnovodskdan qurilgan yo'l bilan."),
        tf("1884-yildan Turkistonda amerika paxta navi ekila boshlangan.", "T", "U hosildor edi."),
        tf("Turkistonda paxtadan tayyor gazlama asosan mahalliy fabrikalarda to'qilgan.", "F", "Gazlama Rossiyada to'qilgan, bu yerda faqat tozalangan."),
        tf("Rossiya mollari mahalliy hunarmandchilikni rivojlantirgan.", "F", "Ular hunarmandlar bozorini sindirgan."),
        mcq("1899-yilda temiryo'l qaysi shahargacha yetdi?", ["Andijon", "Xiva", "Termiz", "Nukus"], "Toshkent orqali."),
        mcq("Orenburg–Toshkent temiryo'li qachon qurib bitkazildi?", ["1905-yil", "1888-yil", "1867-yil", "1916-yil"], "1906-yil boshida ochilgan."),
        mcq("Turkistonda qaysi sanoat sohasi ko'proq rivojlandi?", ["Paxta tozalash", "Mashinasozlik", "Kemasozlik", "Avtomobilsozlik"], "Xomashyoga dastlabki ishlov."),
        mcq("Paxtaga ixtisoslashuv qanday oqibatga olib keldi?", ["G'alla tanqisligi va narx oshishi", "G'alla ko'payishi", "Chorva ko'payishi", "Hunarmandchilik yuksalishi"], "G'alla chetdan keltirila boshlandi."),
    ], terms=[
        ("Kapital (sarmoya)", "foyda keltiradigan mablag'"),
        ("Irrigatsiya", "sug'orish tizimi"),
        ("Xomashyo", "qayta ishlanmagan mahsulot"),
    ], dates=[
        ("1884-yil", "amerika paxta navi"),
        ("1888-yil", "Samarqandgacha temiryo'l"),
        ("1899-yil", "Andijongacha temiryo'l"),
        ("1905-yil", "Orenburg–Toshkent temiryo'li"),
    ], people=[]),
]
