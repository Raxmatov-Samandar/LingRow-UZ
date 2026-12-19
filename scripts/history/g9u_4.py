"""9-sinf «O'zbekiston tarixi» (2019) — 17–20-§§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Dukchi eshon (Muhammad Ali Xalfa) haqida darslikdagi baho beruvchi iboralar ("mutaassib", "fizikaviy hodisalar
  bilan mo'jiza ko'rsatgan") betaraf ifoda bilan almashtirildi: u so'fiy shayx sifatida xalq orasida obro'li edi.
- Andijon qo'zg'oloni 1898-yil 17-maydan 18-mayga o'tar kechasi bo'lgan.
- Jazo raqamlari darslikdagidek berildi, lekin "manbalarga ko'ra" deb belgilandi.
"""
from helpers import mcq, tf, topic

CHAPTER = "IV bo'lim. XIX asr oxirida Turkistondagi milliy-ozodlik harakatlari"

TEXT = {
    17: [
        "## Norozilik sabablari",
        "Imperiya Turkistonni xomashyo bazasiga aylantirib, aholining davlatchilik va ozodlik tuyg'ularini so'ndirishga intildi. Kapitalistik munosabatlar kirib kelsa ham, bu xalqni emas, zavod egalari, savdogar va amaldorlarni boyitdi. Yerlar boylar qo'lida to'planib, kam yerli dehqonlar va chorakorlar ko'paydi. Sudxo'rlik avj oldi: paxta xaridorlari kelasi yil hosilini arzon baholab qarz berardi, qarzdor dehqon nima ekishni o'zi tanlay olmas, oxiri yerini sotishga majbur bo'lardi. Rossiya fabrika mollari ko'plab hunarmandlarni xonavayron qildi. Soliqlarning ko'pligi, urf-odatlarga zid qarorlar va kamsitishlar Turkistonni imperiyaning eng notinch o'lkalaridan biriga aylantirdi.",
        "## Ilk qo'zg'olonlar",
        "Harakatlarning asosiy kuchi dehqonlar va kambag'al hunarmandlar bo'lib, ularga vatanparvar ruhoniylar, ba'zi mulkdor va savdogarlar ham qo'shilgan. 1878-yilda Mingtepada (hozirgi Marhamat tumani) Yetimxon boshchiligida qo'zg'olon ko'tarildi va kuch bilan bostirildi. 1879-yil kuzida Marg'ilon uyezdi aholisi noqonuniy soliqlarga qarshi viloyat boshqarmasi oldiga yig'ildi; tekshiruv komissiyasi bunga paxta ekishning haddan tashqari kengaygani sabab bo'lganini tan oldi. 1880-yilda Xo'jand va O'ratepada qo'shimcha yer solig'iga qarshi Rahmonqulihoji va Mirkarimboy boshchiligida chiqish bo'ldi, 1882-yilda Namangan aholisi uyezd boshlig'ining uyini qurshab oldi.",
        "## Darvishxon va keyingi chiqishlar",
        "1885-yil yozida Andijonda Darvishxon boshchiligida qo'zg'olon boshlandi; endi qo'zg'olonchilar podsho amaldorlari bilan birga ularga xizmat qilgan boylar va volost boshliqlariga ham hujum qildi, harakat viloyat bo'ylab yoyildi. 1896-yilda Namangan uyezdining Oqsuv–Shahrixon volostidagi qishloqlarda mingboshi saylovidagi norozilik qo'zg'olonga aylandi.",
        "## Jazo choralari",
        "Ma'muriyat qo'zg'olonlar takrorlanishidan qo'rqib, ko'chib kelganlar qishloqlarini mahalliy qishloqlar bilan birlashtirgan volostlarga mahalliy bo'lmagan boshliqlarni qo'ya boshladi. General-gubernator mahkamasining maxsus bo'limi \"isyonga moyil\"larni harbiy sudga berib, ochiq qatl qilishni taklif qildi. 1892-yildan ma'murlarga qarshilik qilgan oddiy fuqarolar harbiy-dala sudiga beriladigan bo'ldi.",
    ],
    18: [
        "## Vabo va ma'muriyat xatolari",
        "1892-yil bahorida Afg'onistondan tarqalgan vabo Jizzax uyezdiga, 7-iyunda Toshkentga yetdi. Shahar ma'muriyati 12 ta qabristonni yopib, vabodan o'lganlar uchun shahar chetida maxsus qabristonlar ochishni va'da qildi, lekin faqat bittasini ochdi. Tadbirlar xalqqa tushuntirilmadi, shifokorlar yetishmagani uchun bemorlar kechikib ko'rildi. Ma'murlar suvni, shifokorlar bemorlarni zaharlayapti, degan mish-mishlar tarqaldi. 18-iyunda harbiy holat qoidalari joriy etildi.",
        "## Sabablar",
        "Xalq hurmat qilgan eski shahar oqsoqoli Inog'omxo'ja Umriyoxo'jayev lavozimidan olinib, o'rniga tayinlangan Muhammad Yoqub pora undirish uchun boshqa kasallikdan o'lganlarni ham shahar chetidagi qabristonga ko'mishni buyurdi. Bunga mustamlaka zulmining kuchayishi, mardikor va hunarmandlarning og'ir ahvoli, narxlar va soliqlarning oshishi, amaldorlar poraxo'rligi qo'shildi.",
        "## Qo'zg'olon",
        "Tarixda \"Vabo isyoni\" yoki \"Toshotar voqeasi\" deb nom olgan qo'zg'olon 1892-yil 24-iyunda boshlandi. Asosan mardikor va hunarmandlardan iborat, o'qotar quroli bo'lmagan 400 ga yaqin kishi shahar boshlig'i polkovnik S. Putintsev huzuriga oqsoqolni ularga topshirish talabi bilan bordi. Putintsev muzokara o'rniga kuch ishlatishni buyurgach, olomon uni va mirshablarini kaltakladi, mahkamani ag'dar-to'ntar qildi, oqsoqol uyiga o't qo'ydi. Qo'zg'olonni kazaklar polki va askarlar o'qqa tutib bostirdi.",
        "## Oqibatlar",
        "Qatnashchilar qattiq jazolandi. Peterburg general-gubernatorning iltimosini qondirib, o'lkada \"mirshablik holati\"ga ruxsat berdi. \"Kuchli muhofaza\" e'lon qilingan joylarda general-gubernator majlislarni tarqatish, korxonalar va gazetalarni yopish, istalgan odamni surgun qilish huquqini oldi, \"favqulodda muhofaza\" joylarida esa butun hokimiyat unga yoki u tayinlagan noibga o'tdi.",
    ],
    19: [
        "## Sabablar",
        "1886-yilgi Nizom asosida ko'chib kelganlar uchun mahalliy yerlarning katta qismi tortib olindi. Bu, ayniqsa, yer tanqis va aholi zich Farg'ona vodiysida og'ir botdi: vodiy paxta bazasiga aylantirilib, g'alla va yaylovlar qisqargan, oziq-ovqat qimmatlagan edi; 1891-yilda bu yerga yana ko'p ko'chmanchilar keltirildi. Vaqf yerlarining qisqartirilishi ulamolarni norozi qildi. Soliqlarning og'irligi, amaldorlarning poraxo'rligi, maorif va tibbiyotga mablag' ajratilmasligi ham xalq g'azabini oshirdi.",
        "## Dukchi eshon va qo'zg'olon",
        "Qo'zg'olonga xalq orasida Dukchi eshon nomi bilan tanilgan so'fiy shayx Muhammad Ali Xalfa (1846–1898) rahbarlik qildi; uni ko'pchilik avliyo deb bilardi. 1898-yil 17-mayda u atrofdagi qishloqlarga qo'zg'olon boshlanganini e'lon qildi. O'sha kechasi Tojikqishloqda telegraf simlari kesildi, yo'lda Asaka pristavi o'ldirildi. Qo'zg'olonchilar ikki guruhga bo'linib, biriga Ziyovuddin maxsum boshchilik qildi, yo'lda ularga yangi kishilar va mingboshi G'oyibnazar qo'shildi. Tong oldidan ular Andijondagi harbiy kazarmaga hujum qildi: 22 askar o'ldirildi, ammo zamonaviy qurolga ega harbiylar qarshisida qo'zg'olonchilar chekindi.",
        "## Shafqatsiz bostirish",
        "Yangi shahardagi vahima chog'ida yetib kelgan qo'shin duch kelgan mahalliy aholini o'qqa tutdi, qo'zg'olonga aloqasiz yuzlab odam halok bo'ldi. Nikolay II general-gubernator A. Vrevskiyni chetlatdi, jazo ekspeditsiyasiga qattiqqo'lligi bilan tanilgan N. Korolkov boshchilik qildi. Ikki mingga yaqin kishi hibsga olindi, Dukchi eshon va safdoshlari osib o'ldirildi; manbalarga ko'ra 380 kishiga o'lim hukmi chiqarilgan, keyin harbiy vazir Kuropatkin ko'rsatmasi bilan ko'pchiligi katorga va qamoqqa almashtirildi. Bir yildan keyin, 1899-yil iyunida vodiyda yana qo'zg'olon bo'ldi.",
        "## Mag'lubiyat sabablari",
        "Qo'zg'olon butun o'lkaga yoyilmadi, barcha tabaqalar qatnashmadi. Aniq reja, intizom va bir vaqtda harakat yo'q edi: masalan, Chibil bo'lisi tezda qo'shilish o'rniga o'z joyida kurashib, xato qildi. Qurolsiz va harbiy tayyorgarliksiz muridlar yaxshi qurollangan qo'shinga bas kela olmadi.",
    ],
    20: [
        "## Umumiy sabablar",
        "XIX asrning ikkinchi yarmidagi harakatlar Turkiston ixtiyoriy emas, zo'rlik bilan bosib olinganini yana bir bor ko'rsatdi. O'lka arzon xomashyo manbai, Rossiya mollari uchun bozor va arzon ishchi kuchiga aylantirilgan edi. Qo'zg'olonlarga og'ir soliqlar, mustamlakachilarga xizmat qilgan mahalliy amaldorlar, ko'chib kelganlarga yer berilishi, qimmatchilik, tibbiy xizmat yo'qligi sabab bo'ldi.",
        "## Xususiyatlari",
        "Harakatlarning ko'pi muayyan hududda bo'lsa-da, ularning aks-sadosi butun o'lkaga tarqaldi, bostirilgan qo'zg'olon qatnashchilari boshqa joylarda kurashni davom ettirdi. Ularda o'lkaning deyarli barcha xalqlari va turli tabaqalari — dehqon, hunarmand, ulamo, oqsoqol, mingboshi, qozi, hatto savdogar va mulkdorlar ham qatnashdi. Eng ko'p chiqishlar Farg'ona vodiysida bo'ldi.",
        "## Ahamiyati",
        "Qo'zg'olonlar podsho hukumatiga xalq ozodlik yo'lidan qaytmasligini ko'rsatdi va u ehtiyotkorroq siyosat yuritishga majbur bo'ldi. Po'latxon, Qurbonjon dodxoh, Yetimxon, Darvishxon, Dukchi eshon kabi rahbarlar boshchiligidagi bu harakatlar milliy-ozodlik kurashi sifatida Vatan tarixida munosib o'rin egallaydi: ular yurt ozodligi xalqning ijtimoiy kelib chiqishidan qat'i nazar umumiy maqsadi bo'lganini ko'rsatdi.",
        "## Nega qo'zg'olonlar yengildi",
        "Qo'zg'olonchilar qurolsiz yoki eski qurollar bilan zamonaviy miltiq va to'plarga ega qo'shinga qarshi chiqardi. Ularda yagona rahbarlik, aniq reja va o'lka miqyosidagi birlik yo'q edi, chiqishlar ko'pincha turli vaqtda va bir-biridan alohida bo'lardi. Mustamlaka ma'muriyati esa telegraf va temiryo'l orqali qo'shinni tez yetkazib, harakatlarni birma-bir bostirardi. Shunga qaramay, ozodlik g'oyasi so'nmadi va XX asr boshida jadidlar harakati hamda 1916-yilgi qo'zg'olonda yangi kuch bilan namoyon bo'ldi.",
    ],
}

TOPICS = [
    topic(17, "Turkistonda milliy-ozodlik harakatlarining boshlanishi va uning sabablari", TEXT[17], [
        tf("1878-yilda Mingtepada Yetimxon boshchiligida qo'zg'olon bo'lgan.", "T", "U kuch bilan bostirilgan."),
        tf("Sudxo'rlik dehqonlarning qashshoqlashuviga sabab bo'lgan.", "T", "Qarzdorlar yerini sotishga majbur bo'lgan."),
        tf("Kapitalistik munosabatlar oddiy xalq ahvolini keskin yaxshilagan.", "F", "Ular asosan boylarni boyitgan."),
        tf("1892-yildan qarshilik ko'rsatgan fuqarolar oddiy qozi sudiga berilgan.", "F", "Ular harbiy-dala sudiga berilgan."),
        mcq("1885-yilda Andijonda qo'zg'olonga kim boshchilik qilgan?", ["Darvishxon", "Yetimxon", "Dukchi eshon", "Po'latxon"], "Qo'zg'olon viloyatga yoyilgan."),
        mcq("Harakatlarning asosiy harakatlantiruvchi kuchi kimlar edi?", ["Dehqonlar va kambag'al hunarmandlar", "Rus amaldorlari", "Ko'chib kelganlar", "Xorijiy savdogarlar"], "Ularga ruhoniylar ham qo'shilgan."),
        mcq("1880-yilgi Xo'jand chiqishiga kimlar boshchilik qilgan?", ["Rahmonqulihoji va Mirkarimboy", "Jo'rabek va Bobobek", "Yetimxon va Darvishxon", "Hakimxo'ja va Solihbek"], "Qo'shimcha soliqqa qarshi."),
        mcq("Ilk qo'zg'olonlar ko'proq qaysi hududda bo'lgan?", ["Farg'ona vodiysi", "Xorazm", "Qashqadaryo", "Surxondaryo"], "Paxta ekish keng tarqalgan joy."),
    ], terms=[
        ("Sudxo'r", "foiz evaziga qarz beruvchi"),
        ("Chorakor", "hosilning to'rtdan biri evaziga ishlovchi dehqon"),
        ("Milliy-ozodlik harakati", "mustamlakaga qarshi kurash"),
    ], dates=[
        ("1878-yil", "Mingtepa qo'zg'oloni"),
        ("1882-yil", "Namangan chiqishi"),
        ("1885-yil", "Darvishxon qo'zg'oloni"),
        ("1896-yil", "Oqsuv–Shahrixon chiqishi"),
    ], people=[
        ("Yetimxon", "qo'zg'olon rahbari"),
        ("Darvishxon", "qo'zg'olon rahbari"),
    ]),

    topic(18, "Toshkentda «Vabo isyoni»", TEXT[18], [
        tf("\"Vabo isyoni\" 1892-yilda bo'lgan.", "T", "24-iyunda boshlangan."),
        tf("Qo'zg'olonchilar asosan mardikor va hunarmandlar edi.", "T", "Ularda o'qotar qurol yo'q edi."),
        tf("Ma'muriyat vabodan o'lganlar uchun ko'plab yangi qabristonlar ochgan.", "F", "Faqat bittasi ochilgan."),
        tf("Qo'zg'olondan keyin general-gubernatorning vakolatlari qisqargan.", "F", "Ular kengaytirilgan."),
        mcq("\"Vabo isyoni\" yana qanday nom bilan ataladi?", ["Toshotar voqeasi", "Jizzax qo'zg'oloni", "Mingtepa voqeasi", "Andijon qo'zg'oloni"], "Toshkentda bo'lgan."),
        mcq("Qo'zg'olonchilar qaysi shahar boshlig'iga borgan?", ["S. Putintsev", "N. Korolkov", "K. Kaufman", "A. Vrevskiy"], "U kuch ishlatishni buyurgan."),
        mcq("Xalq hurmat qilgan, lavozimidan olingan oqsoqol kim?", ["Inog'omxo'ja Umriyoxo'jayev", "Muhammad Yoqub", "Hakimxo'ja", "Solihbek"], "Uning o'rniga Muhammad Yoqub qo'yilgan."),
        mcq("Vabo Toshkentga qayerdan tarqalgan?", ["Afg'onistondan", "Xitoydan", "Eronnan", "Rossiyadan"], "Jizzax orqali."),
    ], terms=[
        ("Vabo", "o'lat, xavfli yuqumli kasallik"),
        ("Mirshablik holati", "politsiya tartibi kuchaytirilgan holat"),
    ], dates=[
        ("1892-yil 7-iyun", "vabo Toshkentda qayd etildi"),
        ("1892-yil 24-iyun", "Vabo isyoni"),
    ], people=[
        ("S. Putintsev", "Toshkent shahri boshlig'i"),
        ("Muhammad Yoqub", "eski shahar oqsoqoli"),
    ]),

    topic(19, "Andijon qo'zg'oloni", TEXT[19], [
        tf("Andijon qo'zg'oloniga Dukchi eshon rahbarlik qilgan.", "T", "Asl ismi Muhammad Ali."),
        tf("Qo'zg'olon 1898-yilda bo'lgan.", "T", "17–18-may kechasi."),
        tf("Qo'zg'olon butun Turkistonga yoyilib, g'alaba qozongan.", "F", "U tor hududda bo'lib, bostirilgan."),
        tf("Qo'zg'olondan keyin general-gubernator Vrevskiy mukofotlangan.", "F", "U lavozimidan chetlatilgan."),
        mcq("Jazo ekspeditsiyasiga kim boshchilik qilgan?", ["N. Korolkov", "S. Putintsev", "K. Kaufman", "M. Skobelev"], "Qattiqqo'lligi bilan tanilgan."),
        mcq("Qo'zg'olonchilar Andijonda nimaga hujum qilgan?", ["Harbiy kazarmaga", "Bankka", "Bozorga", "Temiryo'l vokzaliga"], "Tong oldidan."),
        mcq("Taktik xatoga yo'l qo'ygan bo'lis kim?", ["Chibil bo'lisi", "G'oyibnazar", "Ziyovuddin maxsum", "Darvishxon"], "U tezda qo'shilmagan."),
        mcq("Qo'zg'olonning asosiy sabablaridan biri qaysi?", ["Yerlarning tortib olinishi", "Paxta narxining oshishi", "Temiryo'l yo'qligi", "Rus tilini o'rganish"], "Ko'chib kelganlarga berilgan."),
    ], terms=[
        ("Eshon", "obro'li diniy rahnamo"),
        ("Dukchi", "charx duki yasovchi hunarmand"),
        ("Kazarma", "harbiy qism joylashgan bino"),
        ("Katorga", "og'ir mehnat bilan jazo o'tash joyi"),
    ], dates=[
        ("1898-yil 17-may", "Andijon qo'zg'oloni boshlandi"),
        ("1899-yil iyun", "vodiyda yangi qo'zg'olon"),
    ], people=[
        ("Muhammad Ali (Dukchi eshon)", "qo'zg'olon rahbari"),
        ("N. Korolkov", "jazo ekspeditsiyasi boshlig'i"),
    ]),

    topic(20, "Milliy-ozodlik harakatlarining ahamiyati", TEXT[20], [
        tf("Qo'zg'olonlarda turli tabaqa vakillari qatnashgan.", "T", "Dehqondan savdogargacha."),
        tf("Eng ko'p chiqishlar Farg'ona vodiysida bo'lgan.", "T", "Yer tanqis, paxta ko'p joy."),
        tf("Bu harakatlar Turkiston ixtiyoriy qo'shilganini isbotlagan.", "F", "Ular istilo zo'rlik bilan bo'lganini ko'rsatgan."),
        tf("Qo'zg'olonlarda faqat bir xalq vakillari qatnashgan.", "F", "Deyarli barcha xalqlar qatnashgan."),
        mcq("Qaysi biri XIX asr oxiri harakatlari rahbarlaridan biri?", ["Qurbonjon dodxoh", "Kaufman", "Skobelev", "Korolkov"], "Olay malikasi nomi bilan ham tanilgan."),
        mcq("O'lka imperiya uchun nimaga aylantirilgan edi?", ["Xomashyo bazasi va bozorga", "Sanoat markaziga", "Mustaqil davlatga", "Harbiy ittifoqchiga"], "Arzon ishchi kuchi manbai ham."),
        mcq("Qo'zg'olonlarning ahamiyati nimada?", ["Ozodlik uchun kurash davom etishini ko'rsatdi", "Mustamlakachilikni mustahkamladi", "Soliqlarni oshirdi", "Ko'chirishni tezlashtirdi"], "Hukumat ehtiyotkor siyosatga o'tdi."),
        mcq("Harakatlarning tabiati qanday baholanadi?", ["Milliy-ozodlik kurashi", "Saroy to'ntarishi", "Diniy urush", "Chegara mojarosi"], "Asosiy kuch keng xalq ommasi edi."),
    ], terms=[
        ("Mustamlaka", "boshqa davlatga tobe qilingan hudud"),
    ], dates=[
        ("1878–1899-yillar", "Turkistondagi asosiy qo'zg'olonlar"),
    ], people=[
        ("Qurbonjon dodxoh", "Olay hukmdori"),
        ("Po'latxon", "1875–1876-yillar qo'zg'oloni rahbari"),
    ]),
]
