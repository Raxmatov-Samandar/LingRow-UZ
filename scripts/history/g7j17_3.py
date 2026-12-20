"""7-sinf «Jahon tarixi» (2017) — II bob, 10–14-§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Ispaniyani bosib olgan sarkarda Toriq ibn Ziyod (darslikda «ibn Said»).
- Bobak qo'zg'oloni 816–837-yillarda.
- Globus va usturlob xalifalikda ixtiro qilinmagan, takomillashtirilgan (asli yunonlarda bo'lgan).
- VIII asrdagi «Poytaxt axboroti» Pekinda emas, Tan poytaxti Chanyanda chiqqan.
- Ilk o'rta asrlarda Hindistonda choy yetishtirilgani tasdiqlanmagan — kiritilmadi.
"""
from helpers import mcq, tf, topic

CHAPTER = "II bob. Ilk o'rta asrlarda Osiyo"

TEXT = {
    10: [
        "## Yurt va odamlar",
        "Arabiston yarimorolining katta qismi cho'l. U yerda badaviylar, ya'ni ko'chmanchilar tuya, qo'y va ot boqqan. Janub va g'arbda dehqonlar xurmo va uzum yetishtirgan. Eng unumdor o'lka Yaman edi. Rimliklar uni \"Baxtli Arabiston\" deb atagan.",
        "## Karvon yo'llari",
        "Hindiston va Afrikadan Vizantiyaga boradigan karvonlar Arabiston orqali o'tgan. Yo'l bo'yida shaharlar o'sgan. Eng yirigi Makka edi. Odamlar karvonlarga xizmat qilib, savdo bilan kun kechirgan. VI asr oxirida Eron Yamanni oldi va yo'llar o'zgardi. Savdo pasaydi, xalq qashshoqlashdi. Qabilalar suv va yaylov uchun urushdi.",
        "## Eski e'tiqodlar",
        "Arablarning ko'pi ko'p xudolarga sig'ingan. Ular muqaddas toshlarni ulug'lagan. Har qabilaning o'z sanami bor edi. Makkadagi Ka'bada ham ko'p sanam turgan.",
        "## Muhammad payg'ambar",
        "Muhammad (s.a.v.) 570-yilda Makkada, quraysh qabilasida tug'ilgan. Yoshligida yetim qolib, bobosi va amakisi tarbiyasida o'sgan. Musulmonlar e'tiqodiga ko'ra, 610-yildan unga Allohdan vahiy kela boshlagan. U yagona Allohga ishonishga chaqirdi. Muqaddas kitob Qur'on 114 suradan iborat.",
        "## Arablarning birlashuvi",
        "Makka zodagonlari yangi dinga qarshi chiqdi. 622-yilda Muhammad (s.a.v.) tarafdorlari bilan Madinaga ko'chdi. Bu voqea hijrat deb ataladi. Musulmonlar yil hisobi shundan boshlanadi. 630-yilda Makka jangsiz olindi, Ka'ba sanamlardan tozalandi. Arab qabilalari bitta din va bitta davlat atrofida birlashdi. O'zaro urushlar to'xtadi.",
    ],
    11: [
        "## Dastlabki xalifalar",
        "Muhammad (s.a.v.) vafotidan keyin davlatni xalifalar boshqardi. Xalifa — \"o'rinbosar\" degani. Birinchisi Abu Bakr (632–634) edi. Umar (634–644) davrida Suriya, Falastin va Misr olindi. Usmon davrida Eron to'liq bosib olindi, Qur'on yagona kitob holiga keltirildi. To'rtinchi xalifa Ali edi.",
        "## G'arb va Sharqqa yurish",
        "711-yilda Toriq ibn Ziyod bo'g'ozdan o'tib, Ispaniyani oldi. Bo'g'oz uning nomi bilan Gibraltar deb ataldi. 732-yilda Puate jangida franklar yo'lboshchisi Karl Martell arablarni to'xtatdi. Sharqda O'rta Osiyo va Hindistonning bir qismi egallandi.",
        "## Yer va soliqlar",
        "Yer davlatniki deb hisoblangan, lekin dehqonlar qo'lida qolgan. Ular hosilning bir qismini xiroj qilib bergan. Musulmon bo'lmaganlar jizya to'lagan. Boylar ko'proq, kambag'allar kamroq bergan. Savdo va chorvadan qirqdan bir zakot olingan.",
        "## Qo'zg'olonlar",
        "747-yilda Abu Muslim Marvda qo'zg'olon boshladi. Natijada umaviylar (661–750) o'rniga abbosiylar keldi. Movarounnahrda Muqanna, Ozarbayjonda Bobak qo'zg'oloni bo'ldi. Bobakning odamlari qizil kiyim kiygan. Ular yigirma yildan ortiq kurashgan.",
        "## Parchalanish",
        "Ulkan davlatni bir joydan boshqarish qiyin edi. 756-yilda Ispaniya ajralib chiqdi. IX asrda Misr, Eron va Movarounnahr mustaqil bo'ldi. Abbosiylar qo'lida faqat Iroq atrofi qoldi. 1258-yilda mo'g'ul xoni Xuloku Bag'dodni oldi va xalifalik tugadi.",
    ],
    12: [
        "## Guptalar davlati",
        "IV asrda Chandragupta I Hindistonda Guptalar davlatini tuzdi. Poytaxti Pataliputra edi. Bu davrda mamlakat gullab-yashnadi. Fan, adabiyot va san'at rivojlandi. Lekin VI asrda eftallar hujumi davlatni parchalab yubordi.",
        "## Kastalar",
        "Jamiyat to'rt toifaga bo'lingan. Braxmanlar — kohinlar, kshatriylar — jangchilar, vayshilar — dehqon va savdogarlar, shudralar — xizmatkorlar. Odam qaysi toifada tug'ilsa, o'sha yerda qolgan. Qullar asosan uy ishlarini bajargan.",
        "## Rojalar urushi",
        "VII asrda mamlakatda yetmishga yaqin knyazlik bor edi. Ularning hukmdori roja deyilgan. Rojalar tinimsiz urushgan. Jangchilarga xizmati uchun yer berilgan. Avval bu yer vaqtincha edi, keyin merosiy mulkka aylandi. Dehqonlar soliq to'lagan va majburiy ishlagan.",
        "## Tashqi bosqinlar",
        "Tarqoq Hindistonni bosib olish oson edi. XI asr boshida Mahmud G'aznaviy mamlakat shimoliga 17 marta yurish qildi. U ibodatxonalarning boyligini olib ketdi. Keyin shimol butunlay musulmon hukmdorlar qo'liga o'tdi.",
        "## Xo'jalik va savdo",
        "Dehqonlar kanal qazib, yiliga ikki-uch marta hosil olgan. Ular sholi, paxta, shakarqamish va ziravor ekkan. Hunarmandlar nafis mato, zargarlik buyumlari va fil suyagidan haykalchalar yasagan. Dengiz bo'yidagi Kalikut porti juda mashhur edi. U yerga Xitoy, Afrika va Arabistondan savdogarlar kelgan. Shuning uchun Sharq ertaklarida Hindiston boyliklar yurti deb tasvirlangan.",
    ],
    13: [
        "## Xitoyning birlashishi",
        "III asrda Xan imperiyasi qulab, Xitoy uchga bo'lindi. O'zaro urushlar uzoq davom etdi. 589-yilda Suy sulolasi mamlakatni birlashtirdi. Soliqlar tartibga solindi, pul islohoti o'tkazildi. Xuanxe va Yanszi daryolarini bog'laydigan Buyuk kanal qurildi. U orqali don va mollar tashilgan.",
        "## Tan sulolasi",
        "618-yilda sarkarda Li Yuan taxtni oldi va Tan sulolasiga asos soldi. U 907-yilgacha hukmronlik qildi. Bu Xitoyning eng kuchli davrlaridan biri edi. Hamma yer davlatniki deb e'lon qilindi. Har dehqon oilasi yer olgan, lekin uni sotishi mumkin bo'lmagan. Dehqonlar soliq to'lagan va qurilishlarda ishlagan. Amaldorlarga esa katta va soliqsiz yerlar berilgan.",
        "## Shaharlar",
        "Kanal va dengiz bo'yida shaharlar o'sdi. Eng katta bozor Yanchjouda edi. Hunarmandlar kasb uyushmalariga birlashgan. Chinni buyumlar juda mashhur bo'lgan. Kechasi shahar darvozalari yopilgan, ko'chada yurish taqiqlangan.",
        "## Pul",
        "VII asrda yagona mis tanga joriy qilindi. Uning o'rtasida to'rtburchak teshik bo'lgan. Odamlar tangalarni ipga tizib olib yurgan. Bu savdoni osonlashtirdi.",
        "## Tashqi siyosat",
        "Tan imperatorlari Ipak yo'lini nazorat qilishga intildi. Ular Turk xoqonligi va Koreya bilan urushdi. 751-yilda Talos bo'yida arablardan yengildi. Keyin Sun sulolasi (960–1279) davrida dengiz savdosi kengaydi. Xitoy kemalari Yaponiya va Indoneziyagacha borgan.",
    ],
    14: [
        "## Musulmon olami ilmi",
        "Xalifalikda ko'p xalqlarning bilimi birlashdi. Bag'dodda \"Bayt ul-hikma\" ochildi. Olimlar matematika, astronomiya va tibbiyotni rivojlantirdi. Muhammad Xorazmiy algebraga asos soldi. Ibn Sino va ar-Roziy kitoblaridan Yevropa shifokorlari o'qigan. Hind raqamlari arablar orqali Yevropaga o'tdi. Ibn Battuta kabi sayyohlar uzoq yurtlar haqida yozgan.",
        "## Adabiyot va me'morchilik",
        "Turli xalqlarning ertaklaridan \"Ming bir kecha\" to'plami yaratildi. Granadadagi Al-Hamro saroyi va Kordova masjidi me'morchilik durdonasi. Islomda sanamga sig'inish taqiqlangani uchun binolar asosan naqsh va yozuv bilan bezatilgan. Xattotlik yuksak san'at bo'lgan. Arab alifbosida 28 harf bor, u o'ngdan chapga yoziladi.",
        "## Turmush",
        "Shaharlarda ko'plab hammom qurilgan. Tozalikka katta e'tibor berilgan. Musiqachi Ziryab dasturxonga taom tortish tartibini joriy qilgan: avval sho'rva, keyin go'sht, oxirida shirinlik. Yevropa ham bu odatni qabul qildi.",
        "## Hindiston",
        "Hind olimlari Yerning yumaloqligini va o'z o'qi atrofida aylanishini taxmin qilgan. Tabiblar jarrohlik qilgan. Ajantada qoyaga o'yib ishlangan 29 ta ibodatxona va xona bor. Ular rasm va haykallar bilan bezatilgan.",
        "## Xitoy",
        "Xitoyliklar kitob bosishni va poroxni kashf qildi. Porox avval mushak uchun, keyin urushda ishlatilgan. VIII asrda poytaxtda davlat xabarlari varaqasi chiqqan. Amaldor bo'lish uchun falsafa va adabiyotdan imtihon topshirilgan. Rassomlar ipak va qog'ozga nafis rasmlar chizgan.",
    ],
}

TOPICS = [
    topic(10, "Arabiston ilk o'rta asrlar boshida", TEXT[10], [
        tf("Hijrat 622-yilda bo'lgan.", "T", "Makkadan Madinaga ko'chish."),
        tf("Badaviylar dengizchi xalq edi.", "F", "Ular cho'lda mol boqqan ko'chmanchilar."),
        tf("Makka karvon yo'lidagi yirik shahar edi.", "T", "Aholisi savdo bilan yashagan."),
        tf("Makka 630-yilda qattiq jang bilan olindi.", "F", "U jangsiz olindi."),
        mcq("\"Baxtli Arabiston\" qaysi o'lka?", ["Yaman", "Hijoz", "Suriya", "Misr"], "Yeri unumdor bo'lgan."),
        mcq("Muhammad (s.a.v.) qaysi qabiladan?", ["Quraysh", "Frank", "Barlos", "Yag'mo"], "Makkada yashagan qabila."),
        mcq("VI asr oxirida savdo nega pasaydi?", ["Eron Yamanni olib, yo'llar o'zgardi", "Dengiz quridi", "Tuyalar qirildi", "Makka yondi"], "Aholi qashshoqlashdi."),
        mcq("Qur'onda nechta sura bor?", ["114", "28", "70", "99"], "Musulmonlarning muqaddas kitobi."),
    ], terms=[
        ("Badaviy", "ko'chmanchi arab"),
        ("Hijrat", "Makkadan Madinaga ko'chish"),
        ("Islom", "yagona Allohga ishonishga asoslangan din"),
    ], dates=[
        ("570-yil", "Muhammad (s.a.v.) tavalludi"),
        ("622-yil", "hijrat"),
        ("630-yil", "Makka olindi"),
    ], people=[("Muhammad (s.a.v.)", "islom payg'ambari")]),

    topic(11, "Arab xalifaligi", TEXT[11], [
        tf("Xalifa \"o'rinbosar\" degani.", "T", "Birinchi xalifa Abu Bakr edi."),
        tf("Puate jangida arablar yengdi.", "F", "Karl Martell yengdi."),
        tf("Xalifalik 1258-yilda tugadi.", "T", "Mo'g'ullar Bag'dodni oldi."),
        tf("Abu Muslim umaviylarni himoya qilgan.", "F", "U umaviylarga qarshi qo'zg'olon ko'targan."),
        mcq("Ispaniyani qaysi sarkarda oldi?", ["Toriq ibn Ziyod", "Qutayba", "Xuloku", "Bobak"], "711-yilda."),
        mcq("Jizyani kimlar to'lagan?", ["Musulmon bo'lmaganlar", "Faqat savdogarlar", "Askarlar", "Xalifalar"], "Boylar ko'proq to'lagan."),
        mcq("Bobak qo'zg'oloni qayerda bo'lgan?", ["Ozarbayjonda", "Misrda", "Ispaniyada", "Hindistonda"], "Qatnashchilar qizil kiyim kiygan."),
        mcq("Birinchi bo'lib qaysi yurt ajralib chiqdi?", ["Ispaniya", "Misr", "Eron", "Movarounnahr"], "756-yilda."),
    ], terms=[
        ("Xalifa", "musulmon davlatining rahbari"),
        ("Xiroj", "yer solig'i"),
        ("Jizya", "musulmon bo'lmaganlarning jon solig'i"),
    ], dates=[
        ("711-yil", "Ispaniya egallandi"),
        ("732-yil", "Puate jangi"),
        ("750-yil", "abbosiylar hokimiyatga keldi"),
        ("1258-yil", "xalifalik tugadi"),
    ], people=[
        ("Abu Bakr", "birinchi xalifa"),
        ("Umar", "ikkinchi xalifa"),
        ("Karl Martell", "franklar yo'lboshchisi"),
        ("Bobak", "qo'zg'olon rahbari"),
    ]),

    topic(12, "Hindiston", TEXT[12], [
        tf("Guptalar poytaxti Pataliputra edi.", "T", "Davlatni Chandragupta I tuzgan."),
        tf("Kastani odam xohlagancha almashtirgan.", "F", "U tug'ilishdan belgilangan."),
        tf("Mahmud G'aznaviy Hindistonga 17 marta yurish qildi.", "T", "XI asr boshida."),
        tf("Hindistonda dengiz savdosi bo'lmagan.", "F", "Kalikut kabi portlar mashhur edi."),
        mcq("Kshatriylar kimlar?", ["Jangchilar", "Kohinlar", "Xizmatkorlar", "Dehqonlar"], "To'rt toifadan biri."),
        mcq("Guptalar davlatini kimlar zaiflashtirdi?", ["Eftallar", "Vikinglar", "Franklar", "Xazarlar"], "VI asrda."),
        mcq("Hind knyazi nima deyilgan?", ["Roja", "Graf", "Konung", "Xalifa"], "Ular doim urushgan."),
        mcq("Hind dehqonlari nima ekkan?", ["Sholi va paxta", "Kartoshka va makkajo'xori", "Kakao", "Pomidor"], "Boshqalari Amerikadan keyin kelgan."),
    ], terms=[
        ("Kasta", "tug'ilishdan belgilanadigan jamiyat toifasi"),
        ("Roja", "hind hukmdori"),
        ("Braxman", "kohin, eng yuqori toifa vakili"),
    ], dates=[
        ("IV asr", "Guptalar davlati tuzildi"),
        ("XI asr", "Mahmud G'aznaviy yurishlari"),
    ], people=[("Chandragupta I", "Guptalar sulolasi asoschisi")]),

    topic(13, "Xitoy (IV–X asrlarda)", TEXT[13], [
        tf("Buyuk kanal Xuanxe va Yanszini bog'lagan.", "T", "Suy sulolasi davrida qurilgan."),
        tf("Tan davrida dehqon yerini erkin sotgan.", "F", "Davlat bergan yerni sotish taqiqlangan."),
        tf("Xitoy tangasining o'rtasida teshik bo'lgan.", "T", "Ipga tizib yurilgan."),
        tf("Tan sulolasiga Suy Yan asos solgan.", "F", "Asoschisi Li Yuan."),
        mcq("Xitoyni 589-yilda qaysi sulola birlashtirdi?", ["Suy", "Tan", "Xan", "Sun"], "U 618-yilgacha hukmronlik qildi."),
        mcq("Tan sulolasi qachon hukmronlik qilgan?", ["618–907-yillar", "960–1279-yillar", "220–280-yillar", "1206–1368-yillar"], "Xitoyning gullagan davri."),
        mcq("Eng katta bozor qaysi shaharda edi?", ["Yanchjou", "Makka", "Kalikut", "Bryugge"], "Suv va quruqlik yo'llari kesishgan."),
        mcq("Talosda 751-yilda Xitoyni kim yengdi?", ["Arablar", "Yaponlar", "Hindlar", "Koreyslar"], "O'rta Osiyodagi jang."),
    ], terms=[
        ("Buyuk kanal", "Xitoyning shimoli va janubini bog'lagan suv yo'li"),
        ("Chinni", "oq loydan yasalgan nafis idish"),
    ], dates=[
        ("589–618-yillar", "Suy sulolasi"),
        ("618–907-yillar", "Tan sulolasi"),
        ("960–1279-yillar", "Sun sulolasi"),
    ], people=[("Li Yuan", "Tan sulolasi asoschisi")]),

    topic(14, "Osiyo mamlakatlari madaniyati", TEXT[14], [
        tf("\"Ming bir kecha\" ertaklar to'plami.", "T", "Ko'p xalq ertaklari kirgan."),
        tf("Arab yozuvi chapdan o'ngga yoziladi.", "F", "O'ngdan chapga yoziladi."),
        tf("Poroxni xitoyliklar kashf qilgan.", "T", "Avval mushakda ishlatilgan."),
        tf("Al-Hamro saroyi Hindistonda.", "F", "U Ispaniyaning Granada shahrida."),
        mcq("Ajanta nimasi bilan mashhur?", ["Qoyaga o'yilgan ibodatxonalari bilan", "Bozori bilan", "Kanali bilan", "Minorasi bilan"], "Hindistonda joylashgan."),
        mcq("Algebra asoschisi kim?", ["Xorazmiy", "Ibn Battuta", "Ziryab", "Ar-Roziy"], "IX asr olimi."),
        mcq("Ziryab nimani joriy qildi?", ["Taom tortish tartibini", "Poroxni", "Kitob bosishni", "Jizyani"], "Avval sho'rva, oxirida shirinlik."),
        mcq("Yevropaga hind raqamlari kimlar orqali yetgan?", ["Arablar", "Vikinglar", "Mayyalar", "Yaponlar"], "Shuning uchun \"arab raqamlari\" deyiladi."),
    ], terms=[
        ("Xattotlik", "chiroyli yozuv san'ati"),
        ("Porox", "yonuvchi, portlovchi modda"),
    ], dates=[
        ("IX asr", "\"Bayt ul-hikma\" gullagan davr"),
        ("X asr", "Xitoyda poroxdan foydalanish"),
    ], people=[
        ("Muhammad Xorazmiy", "algebra asoschisi"),
        ("Ar-Roziy", "mashhur tabib"),
        ("Ibn Battuta", "sayyoh"),
        ("Ziryab", "musiqachi"),
    ]),
]
