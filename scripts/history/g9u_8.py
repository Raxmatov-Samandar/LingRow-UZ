"""9-sinf «O'zbekiston tarixi» (2019) — 33–37-§§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Amir Olimxon 1920-yil sentabrda to'g'ridan-to'g'ri Afg'onistonga o'tmagan: avval Sharqiy Buxoroga chekingan,
  Afg'onistonga 1921-yilda o'tgan.
- BXSR e'lon qilingan kun manbalarda 6 va 8-oktabr deb beriladi (qurultoy 6-oktabrda ochilgan) — "oktabr" deb yozildi.
- Kaspiyorti temiryo'li 1880-yilda boshlanib, 1888-yilda Samarqandga yetgan — "1885-yilda qurilishi" emas,
  "1880-yillarda" deb berildi.
- Vose qo'zg'oloni ayrim tadqiqotlarda 1888-yil deb sanaladi; darslikdagi 1885-yil qoldirildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "VIII bo'lim. XIX asr oxiri – XX asr boshlarida Buxoro amirligi va Xiva xonligi"

TEXT = {
    33: [
        "## Protektorat ostidagi amirlik",
        "1868-yilgi shartnomadan keyin Buxoro amirligi Rossiya protektoratiga aylandi: tashqi siyosatda mustaqilligini yo'qotdi, lekin amir o'z fuqarolari ustidan cheklanmagan hokimiyatini saqlab qoldi. Uni nazorat qilish uchun 1885-yilgi farmon asosida Rossiya imperatorining siyosiy agentligi (1886–1917) tuzildi. Amirlikda 2 millionga yaqin aholi yashar, ular dehqonchilik, chorvachilik va hunarmandchilik bilan shug'ullanardi.",
        "## Boshqaruv",
        "Davlat ishlarini qo'shbegi yuritar, soliq yig'imini nazorat qilar va har kuni amirga hisobot berardi. Undan keyin xazina va zakotga mas'ul devonbegi turardi. Bosh qozi diniy-sud ishlarini boshqarar, rais esa axloq, bozor tarozilari va o'lchovlarni tekshirardi. Amirlik bekliklarga bo'lingan bo'lib, beklarni amirning o'zi tayinlardi. Qo'shinga to'pchiboshi rahbarlik qilardi, ammo u yomon qurollangan va o'qitilmagan edi.",
        "## Soliqlar va qo'zg'olonlar",
        "Aholining 90 foizga yaqini dehqonlar edi. Xiroj ayrim viloyatlarda hosilning 40–50 foiziga yetar, bundan tashqari bog' va polizdan tanobona, amaldorlar foydasiga kafsan va boshqa yig'imlar olinardi. 1885-yilda Baljuvonda soliqchilar o'tgan kamhosil yillar uchun ham xiroj talab qilgach, Vose boshchiligida dehqonlar qo'zg'oldi. Ular amir Muzaffar qo'shinidan yengildi, Vose qatl etildi. 1888-yilda Ko'lobda, 1889-yilda Kalifda ham qo'zg'olonlar bo'ldi.",
        "## Hunarmandchilik va savdo",
        "Buxoro gilamlari, zardo'zlik va zargarlik buyumlari chet elda ham xaridorgir edi. Amirlik Rossiya, Afg'oniston, Hindiston va Eron bilan savdo qilar, Rossiya–Afg'oniston tranzit yo'llari ham shu yerdan o'tardi. 1887-yilda amirlik orqali temiryo'l o'tkazilib, Yangi Buxoro (Kogon) stansiyasi qurila boshlandi, Rossiya davlat bankining bo'limi va paxta tozalash zavodlari ochildi.",
    ],
    34: [
        "## Yosh buxoroliklar",
        "XX asr boshida Buxoroda islohot tarafdorlari va har qanday yangilikka qarshi mutaassiblar to'qnashdi. Yosh buxoroliklar 1910-yildan siyosiy harakat sifatida faoliyat ko'rsatdi. Abdulvohid Burhonov, Abdurauf Fitrat, Sadriddin Ayniy, Fayzulla Xo'jayev, Usmon Xo'ja va boshqalar yangi usul maktablarini ochdi, darsliklar yozdi, \"Buxoroi sharif\" va \"Turon\" gazetalarini chiqardi.",
        "## Amir Olimxon islohotlari",
        "1910-yilda taxtga o'tirgan Sayid Olimxon yoshligida Peterburgda uch yil o'qigan edi. 1917-yil Fevral inqilobidan keyin u tartibsizlikdan qo'rqib, islohot farmonini e'lon qildi: soliqlarni tartibga solish, amaldorlarga qat'iy maosh, davlat xazinasi va budjeti, bosmaxona ochish, mahbuslarni ozod qilish va'da qilindi. Jadidlar esa ikkiga bo'lindi: Behbudiy kabilar bosiqlik bilan farmonni qo'llashni, Fayzulla Xo'jayev va Fitrat kabi radikallar chuqurroq islohot talab qilib namoyishga chiqishni istadi.",
        "## 1917-yil 8-aprel namoyishi",
        "Namoyishchilar \"Hurriyat, Adolat, Musavvat!\" shiorlari bilan Ark tomon yurdi. Amir sarbozlari ularni tarqatdi, islohotga qarshi minglab mullalar Ark oldini egalladi. O'ttizdan ortiq kishi hibsga olindi, qolganlar Turkistonga qochdi.",
        "## Amirlikning tugatilishi",
        "1920-yil yanvarda Toshkentda Fayzulla Xo'jayev rahbarligida inqilobchi yosh buxoroliklarning Turkiston markaziy byurosi tuzildi va bolsheviklar bilan birga to'ntarish tayyorladi. 29-avgustda Chorjo'yda qo'zg'olon uyushtirilib, Muvaqqat inqilobiy qo'mita Sovet Rossiyasidan yordam so'radi. Qizil armiya aviatsiya va artilleriya bilan hujum qilib, 2-sentabrda Buxoroni egalladi. Amir avval Sharqiy Buxoroga chekindi, 1921-yilda Afg'onistonga o'tdi. 1920-yil oktabrda Buxoro Xalq Sovet Respublikasi e'lon qilindi, birinchi hukumatga Fayzulla Xo'jayev rahbar bo'ldi.",
    ],
    35: [
        "## Davlat tuzumi",
        "1873-yilgi Gandimiyon shartnomasidan keyin Xiva ham Rossiya protektoratiga aylandi. Xon ichki va tashqi siyosatdagi o'zgarishlarni Turkiston general-gubernatori bilan kelishishi shart edi. Uni yetti kishilik devon nazorat qilar, undan to'rt nafari Rossiya vakili edi. Amudaryoning o'ng qirg'og'ida Amudaryo bo'limi tuzilgan bo'lib, uning boshlig'i xon harakatlarini kuzatardi. Xonlikni qo'ng'irotlar sulolasi boshqarardi. Oliy amaldorlar — mehtar va devonbegi, 1,5 ming kishilik qo'shin boshlig'i esa yasovulboshi edi. Hudud 18 beklik va 2 noiblikdan iborat edi.",
        "## Yer va soliqlar",
        "Yerlarning asosiy qismi xon, amaldorlar va masjid-madrasalarga tegishli edi: sug'oriladigan yerning 40 foizga yaqini diniy muassasalar mulki hisoblanardi. Aholining 90 foizini tashkil etgan dehqonlar esa shunday yerning atigi 5 foiziga egalik qilardi. Ko'pchilik hosilning yarmi evaziga yarimchi bo'lib ishlardi. 25 ga yaqin soliq va majburiyat bor edi: solg'ut (yer solig'i), zakot, cho'p puli, o'tov solig'i. Eng og'iri har yilgi kanal tozalash va to'g'on tuzatish ishlari bo'lib, dehqonlar unga o'z quroli va oziq-ovqati bilan chiqardi.",
        "## Sanoat va savdo",
        "Rossiya bilan savdo paxtachilikni kuchaytirdi. 1909-yilda xonlikda 81 ta sanoat korxonasi ishlardi, 1910–1915-yillarda kerosin va neft bilan ishlaydigan yana 40 ta korxona qurildi. Yangi Urganchda 11 ta, Gurlanda 9 ta paxta tozalash zavodi bor edi. 1909-yilda Rossiya–Osiyo banki va Madiyorov–Baqqolov kapitali birlashib \"A-Meta\" sindikatini tuzdi: u har yili 3 ming tonnaga yaqin paxta eksport qilardi.",
        "## Hunarmandchilik inqirozi",
        "Xiva, Yangi Urganch va Hazoraspda metall, Xonqa va Xo'jaylida ko'nchilik rivojlangan edi. 1880-yillarda qurilgan Kaspiyorti temiryo'li va 1887-yilda tuzilgan Amudaryo flotiliyasi arzon rus tovarlarini tezroq olib keldi. Ko'p soliq to'laydigan mahalliy hunarmandlar ular bilan raqobat qila olmay, ayrim tarmoqlar tushkunlikka uchradi.",
    ],
    37: [
        "## Xalq harakatlari",
        "XIX asrning 80-yillarida Pitnak, Hazorasp, Yangi Urganch va Ko'hna Urganchda dehqonlar soliqqa qarshi uyushib chiqa boshladi. 1902-yilda Matyoqub pishiq boshchiligida Xonqa, Hazorasp va Bog'ot dehqonlari qo'zg'oldi. Har safar xon Rossiya qo'shinini yordamga chaqirdi va qo'zg'olon rahbarlari qatl etildi. 1910–1911-yillardagi qurg'oqchilik va ocharchilik noroziligini kuchaytirdi. 1912-yilda qo'zg'olonchilar o'qotar qurol ishlatib, Alieli va Toshhovuz o'rtasida xonning 1000 kishilik saralangan qo'shinini yengdi.",
        "## Yosh xivaliklar",
        "Shu sharoitda Xivada jadidchilik asosida yosh xivaliklar harakati paydo bo'ldi. Unda ziyolilar bilan birga savdogar, hunarmand va dehqonlar ham qatnashdi. Rahbarlari Polvonniyoz hoji Yusupov, Bobooxun Salimov va boshqalar edi. Muhammad Rahimxon II vafotidan so'ng taxtga Asfandiyorxon (1910–1918) chiqdi va islohotlar loyihasi qabul qilindi. Biroq 1913-yilda islohotchi bosh vazir Islomxo'ja o'ldirildi, yerlarni qayta o'lchash esa Mang'it va Xo'jaylida yangi qo'zg'olonlarga sabab bo'ldi.",
        "## 1917-yil manifesti",
        "Podsho ag'darilgach, yosh xivaliklar 5-aprelda xonga islohot manifestini imzolatdi. Unda xon hokimiyati saqlanib, Majlis va Nozirlar kengashi bilan cheklanishi, ya'ni konstitutsiyaviy monarxiya nazarda tutilgan edi. 26-aprelda Majlisning birinchi yig'ilishi ochildi. Ikki oy o'tar-o'tmas konservativ kuchlar to'ntarish qilib, Majlisni tarqatib yubordi.",
        "## Xonlikning tugatilishi",
        "1918-yil yanvarda turkman sardori Junaidxon Xivani egallab, amalda yakka hokim bo'lib oldi. Asfandiyorxon o'sha yili kuzda o'ldirilib, o'rniga Said Abdulla taxtga o'tqazildi. 1920-yil 2-fevralda Qizil armiya yordamida hokimiyat ag'darildi, 27-aprelda qurultoy Xorazm Xalq Sovet Respublikasi tuzilganini e'lon qildi.",
    ],
}

TOPICS = [
    topic(33, "Buxoro amirligining davlat tuzumi va ijtimoiy-iqtisodiy hayoti", TEXT[33], [
        tf("Buxoro amirligi 1868-yilgi shartnomadan keyin Rossiya protektoratiga aylangan.", "T", "Amir ichki hokimiyatini saqlab qolgan."),
        tf("Beklarni amirning o'zi tayinlagan.", "T", "Lavozimidan ham o'zi bo'shatgan."),
        tf("Vose qo'zg'oloni g'alaba bilan tugagan.", "F", "Qo'zg'olon bostirilib, Vose qatl etilgan."),
        tf("Amir qo'shini zamonaviy qurollangan va yaxshi o'qitilgan edi.", "F", "Qo'shin qoloq va o'qitilmagan edi."),
        mcq("Amirlikda davlat ishlarini yuritgan oliy amaldor kim edi?", ["Qo'shbegi", "Rais", "Yasovulboshi", "To'pchiboshi"], "U har kuni amirga hisobot bergan."),
        mcq("Vose qo'zg'oloni qaysi beklikda ko'tarilgan?", ["Baljuvon", "Kalif", "Chorjo'y", "Karki"], "Sabab — eski yillar uchun ham xiroj talab qilinishi."),
        mcq("Tanobona nimadan olingan?", ["Bog' va polizlardan", "Chorvadan", "Hunarmandlardan", "Savdo karvonlaridan"], "Yer o'lchovi — tanob nomidan."),
        mcq("Buxoro amirligi orqali temiryo'l qachon o'tkazildi?", ["1887-yil", "1868-yil", "1910-yil", "1920-yil"], "Yangi Buxoro (Kogon) stansiyasi paydo bo'ldi."),
    ], terms=[
        ("Protektorat", "tashqi siyosati kuchliroq davlat nazoratidagi davlat"),
        ("Qo'shbegi", "amirlikdagi bosh vazir"),
        ("Devonbegi", "xazina va zakotga mas'ul amaldor"),
        ("Tanobona", "bog' va polizdan olinadigan soliq"),
    ], dates=[
        ("1868-yil", "Buxoro–Rossiya shartnomasi"),
        ("1885-yil", "Vose qo'zg'oloni"),
        ("1886-yil", "siyosiy agentlik ish boshladi"),
        ("1887-yil", "amirlik orqali temiryo'l"),
    ], people=[
        ("Vose", "Baljuvondagi dehqonlar qo'zg'oloni rahbari"),
        ("Amir Muzaffar", "Buxoro amiri (1860–1885)"),
    ]),

    topic(34, "Yosh buxoroliklar faoliyati va Buxoro amirligining tugatilishi", TEXT[34], [
        tf("Amir Olimxon yoshligida Peterburgda o'qigan.", "T", "Uch yil harbiy ish va boshqaruvni o'rgangan."),
        tf("1917-yil 8-apreldagi namoyish amir sarbozlari tomonidan tarqatilgan.", "T", "O'ttizdan ortiq kishi hibsga olingan."),
        tf("Yosh buxoroliklar yangi usul maktablariga qarshi edi.", "F", "Ular bunday maktablarni o'zlari ochgan."),
        tf("Amir Olimxon 1920-yilda Qizil armiyani yengib, taxtini saqlab qoldi.", "F", "Buxoro 2-sentabrda egallangan."),
        mcq("Yosh buxoroliklar qaysi gazetani chiqargan?", ["\"Buxoroi sharif\"", "\"Taraqqiy\"", "\"Shuhrat\"", "\"Sadoi Farg'ona\""], "\"Turon\" ham ularniki."),
        mcq("1920-yil 29-avgustda qo'zg'olon qayerda uyushtirildi?", ["Chorjo'yda", "Termizda", "Samarqandda", "Xivada"], "Shu yerda Muvaqqat inqilobiy qo'mita tuzildi."),
        mcq("Buxoro Xalq Sovet Respublikasining birinchi hukumatiga kim rahbar bo'ldi?", ["Fayzulla Xo'jayev", "Abdurauf Fitrat", "Mahmudxo'ja Behbudiy", "Sadriddin Ayniy"], "Xalq Nozirlar Kengashi raisi."),
        mcq("Qizil armiya Buxoroni qachon egalladi?", ["1920-yil 2-sentabr", "1917-yil 8-aprel", "1918-yil yanvar", "1920-yil 27-aprel"], "Hujumda aviatsiya ham ishlatilgan."),
    ], terms=[
        ("Mutaassib", "aqidaga ko'r-ko'rona berilgan kishi"),
        ("Radikal", "keskin choralar tarafdori"),
        ("Muvaqqat", "vaqtincha, ma'lum muddatga tuzilgan"),
        ("Musavvat", "tenglik"),
    ], dates=[
        ("1910-yil", "Sayid Olimxon taxtga chiqdi"),
        ("1917-yil 8-aprel", "Buxorodagi namoyish"),
        ("1920-yil 2-sentabr", "Buxoroning egallanishi"),
        ("1920-yil oktabr", "BXSR e'lon qilindi"),
    ], people=[
        ("Sayid Olimxon", "oxirgi Buxoro amiri (1910–1920)"),
        ("Fayzulla Xo'jayev", "yosh buxoroliklar yetakchisi, BXSR hukumati rahbari"),
        ("Abdurauf Fitrat", "adib, yosh buxoroliklar yetakchilaridan biri"),
    ]),

    topic(35, "XIX asr oxiri – XX asr boshlarida Xiva xonligining davlat tuzumi va ijtimoiy-iqtisodiy ahvoli", TEXT[35], [
        tf("Xiva xonligini qo'ng'irotlar sulolasi boshqargan.", "T", "Qo'ng'irot zodagonlari xonning tayanchi edi."),
        tf("Xonni nazorat qilgan devon yetti kishidan iborat bo'lgan.", "T", "To'rt nafari Rossiya vakili."),
        tf("Xivada sug'oriladigan yerlarning ko'p qismi dehqonlarga tegishli edi.", "F", "Dehqonlarda atigi 5 foizi bo'lgan."),
        tf("Arzon rus tovarlari mahalliy hunarmandchilikni rivojlantirdi.", "F", "Ayrim tarmoqlar tushkunlikka uchradi."),
        mcq("Xiva xonligida yer solig'i qanday atalgan?", ["Solg'ut", "Tanobona", "Cho'p puli", "Kafsan"], "Cho'p puli — o'tloq uchun olingan."),
        mcq("1909-yilda tuzilgan paxta sindikatining nomi nima?", ["\"A-Meta\"", "\"Turon\"", "\"Taraqqiy\"", "\"Padarkush\""], "Rossiya–Osiyo banki va Madiyorov–Baqqolov kapitali."),
        mcq("Xon qo'shinini kim boshqargan?", ["Yasovulboshi", "Mehtar", "Bosh qozi", "Qo'shbegi"], "Qo'shin 1,5 ming kishi edi."),
        mcq("1909-yilda xonlikda nechta sanoat korxonasi bo'lgan?", ["81", "11", "25", "160"], "1910–1915-yillarda yana 40 ta qurilgan."),
    ], terms=[
        ("Mehtar", "Xiva xonligidagi bosh vazir"),
        ("Solg'ut", "yer solig'i"),
        ("Yarimchi", "hosilning yarmi evaziga ishlovchi dehqon"),
        ("Sindikat", "mahsulotini birga sotuvchi korxonalar birlashmasi"),
    ], dates=[
        ("1873-yil", "Gandimiyon shartnomasi"),
        ("1887-yil", "Amudaryo flotiliyasi"),
        ("1909-yil", "\"A-Meta\" sindikati, 81 ta korxona"),
    ]),

    topic(37, "Xiva xonligining tugatilishi", TEXT[37], [
        tf("1902-yilgi qo'zg'olonga Matyoqub pishiq rahbarlik qilgan.", "T", "Xonqa, Hazorasp va Bog'ot dehqonlari."),
        tf("Yosh xivaliklar harakatida dehqon va hunarmandlar ham qatnashgan.", "T", "Bu uning o'ziga xos jihati edi."),
        tf("1917-yil manifesti xon hokimiyatini butunlay bekor qilgan.", "F", "Konstitutsiyaviy monarxiya nazarda tutilgan."),
        tf("Islomxo'ja islohotlarga qarshi bo'lgan konservativ amaldor edi.", "F", "U islohotchi bosh vazir edi."),
        mcq("1918-yil yanvarda Xivani kim egalladi?", ["Junaidxon", "Said Abdulla", "Fayzulla Xo'jayev", "Matyoqub pishiq"], "Turkman sardori, amalda yakka hokim bo'lgan."),
        mcq("Xorazm Xalq Sovet Respublikasi qachon e'lon qilindi?", ["1920-yil 27-aprel", "1920-yil 2-sentabr", "1917-yil 5-aprel", "1918-yil oktabr"], "Birinchi Butun Xiva qurultoyida."),
        mcq("Yosh xivaliklar manifesti qaysi boshqaruvni taklif qilgan?", ["Konstitutsiyaviy monarxiya", "Respublika", "Mutlaq monarxiya", "Harbiy boshqaruv"], "Xon Majlis va Nozirlar kengashi bilan cheklanardi."),
        mcq("Asfandiyorxondan keyin taxtga kim o'tqazildi?", ["Said Abdulla", "Islomxo'ja", "Polvonniyoz hoji", "Bobooxun Salimov"], "Haqiqiy hokimiyat Junaidxon qo'lida edi."),
    ], terms=[
        ("Manifest", "hukumatning xalqqa yozma murojaati"),
        ("Konservativ", "eski tuzum tarafdori"),
        ("Konstitutsiyaviy monarxiya", "hukmdor hokimiyati qonun va parlament bilan cheklangan tuzum"),
    ], dates=[
        ("1902-yil", "Matyoqub pishiq qo'zg'oloni"),
        ("1917-yil 5-aprel", "islohot manifesti"),
        ("1918-yil yanvar", "Junaidxon Xivani egalladi"),
        ("1920-yil 27-aprel", "XXSR e'lon qilindi"),
    ], people=[
        ("Asfandiyorxon", "Xiva xoni (1910–1918)"),
        ("Islomxo'ja", "islohotchi bosh vazir, 1913-yilda o'ldirilgan"),
        ("Junaidxon", "turkman sardori, 1918-yildan amaldagi hokim"),
        ("Polvonniyoz hoji Yusupov", "yosh xivaliklar yetakchisi"),
    ]),
]
