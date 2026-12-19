"""9-sinf «O'zbekiston tarixi» (2019) — 25–28-§§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Buxorodagi "birinchi yangi usul maktabi 1893-yil" sanasi manbalarda bahsli — "darslikka ko'ra" deb berildi;
  Turkistondagi ilk mahalliy jadid maktabi sifatida 1898-yilgi Qo'qon maktabi keltirildi.
- "Behbudiya kutubxonasi otasi sharafiga atalgan" degan izoh tushirildi (manbalarda aniq emas).
- 1910-yilda Behbudiyning yoshi haqidagi hisob (36) tushirildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "VI bo'lim. Jadidlar harakati va uning Turkiston ijtimoiy-siyosiy va madaniy hayotidagi ahamiyati"

TEXT = {
    25: [
        "## Ma'rifat — ozodlik yo'li",
        "Mustamlaka hukumati mahalliy aholini savodsizlik va qoloqlikda ushlab turishga intilardi. Imperiyaning harbiy ustunligi ochiq kurashga imkon bermagani uchun Vatan qayg'usini tushungan ziyolilar ozodlikka yo'lni xalqni ma'rifatli qilishda ko'rdi: ularning fikricha, ma'rifatsiz mustaqillikka erishib bo'lmasdi. Jamiyatni yangilash va isloh qilishga qaratilgan bu harakat jadidchilik nomini oldi — \"jadid\" arabcha \"yangi\" degani.",
        "## Ismoil G'aspirali",
        "Turkiy xalqlar orasida yoyilgan jadidchilikning asoschisi qrim-tatar ma'rifatparvari Ismoil G'aspirali (1851–1914) hisoblanadi. U 1884-yilda Boqchasaroyda birinchi yangi usul maktabini ochdi: harf-tovush usuli (\"usuli savtiya\", ya'ni \"usuli jadid\") bilan 12 bola 40 kunda savod chiqargan. 1888-yilda uning o'qituvchilar uchun qo'llanmasi chiqib, unda dars jadvali, imtihon va ta'tillargacha yozilgan edi. G'aspiralining \"Tarjimon\" gazetasi jadid g'oyalarini keng yoydi, 1893-yilda u Toshkent, Samarqand va Buxoroga keldi.",
        "## Turkistonda ilk maktablar",
        "Darslikka ko'ra 1893-yilda Buxoroda birinchi yangi usul maktabi ochilgan. 1898-yilda Qo'qonda Salohiddin domla, 1899-yilda Andijonda Shamsiddin domla va Toshkentda Mannon qori jadid maktablarini ochdi. Jadidlar maktablarda diniy bilim bilan birga tillar, hisob, tabiiy fanlar o'qitilishini talab qildi. Ular mustamlaka amaldorlari va yangilikni yoqtirmagan mutaassib ruhoniylar qarshiligiga uchrasa ham, matbuot, noshirlik va teatr orqali ishini davom ettirdi.",
        "## Uch yo'nalish",
        "Jadidchilik avval ma'rifatparvarlik sifatida boshlanib, 1917-yilga kelib siyosiy harakatga aylandi. Hududiga ko'ra u Turkiston, Buxoro va Xiva jadidlariga bo'lingan. Turkistonda ziyolilar asosiy kuch edi. Buxoro jadidlari asosan mayda do'kondor, o'qituvchi, hunarmand va savdogarlardan iborat bo'lib, 1910-yildan siyosiy tashkilot sifatida shakllana boshladi. Xivada o'ng oqimga bosh vazir Islomxo'ja, so'l oqimga qozikalon Bobooxun Salimov boshchilik qildi.",
    ],
    26: [
        "## Asosiy yo'nalishlar",
        "Jadidlar mutaassiblik, loqaydlik va qoloqlikka qarshi kurashni birinchi o'ringa qo'ydi. Ular yangi usul maktablari tarmog'ini kengaytirish, iqtidorli yoshlarni chet elga o'qishga yuborish, ma'rifiy jamiyatlar va teatr truppalari tuzish, gazeta-jurnal chiqarish orqali xalq ongini yuksaltirib, oxir-oqibat Turkistonda milliy davlat qurishni maqsad qilgan.",
        "## Yangi usul maktabi",
        "Bu maktablar bolani tez savodli qilish bilan birga keng dunyoqarash ham berardi. Arifmetika, tarix, geografiya, tabiatshunoslik bilan bir qatorda islom asoslari ham o'qitilgan. Dastlab darsliklar Qozon va Orenburgdan keltirilgan, keyin mahalliy mualliflar o'z darsliklarini yozdi. Toshkent, Samarqand, Buxoro, Andijon, Qo'qon va Xiva harakat markazlariga aylandi. 1911-yilda o'lkada 63 ta yangi usul maktabida 4106 o'quvchi o'qigan, 1910-yilda faqat Toshkentning o'zida 24 maktab bo'lgan, 1917-yilga kelib ular 100 ga yaqinlashgan.",
        "## Jadidlarning g'oyalari",
        "Jadidlar o'lkani o'rta asrchilik va xurofotdan ozod qilish, eski \"usuli qadim\"dan voz kechish, konstitutsion va parlamentli boshqaruvga asoslangan milliy davlat qurish, turkiy tilga davlat tili maqomini berish, milliy pul va milliy qo'shin tuzishni orzu qilgan. Ular islom ilm o'rganishni erkak va ayolga baravar farz qilganini aytib, qizlarni ham o'qitishni yoqlagan. Ma'rifatdan boshlangan bu harakat milliy-ozodlik kurashining g'oyaviy rahnamosiga aylandi.",
    ],
    27: [
        "## Jadidlar avlodi",
        "XX asr boshida jadid ziyolilarining butun bir avlodi yetishib chiqdi: Samarqandda Mahmudxo'ja Behbudiy, Abduqodir Shakuriy, Saidahmad Siddiqiy-Ajziy; Toshkentda Munavvarqori Abdurashidxonov, Abdulla Avloniy, Ubaydullaxo'ja Asadullaxo'jayev; Buxoroda Abdurauf Fitrat, Sadriddin Ayniy, Fayzulla Xo'jayev; Farg'ona vodiysida Hamza, Obidjon Mahmudov, Abdulhamid Cho'lpon, Is'hoqxon Ibrat; Xivada Bobooxun Salimov, Polvonniyoz hoji Yusupov.",
        "## Behbudiy, Munavvarqori, Avloniy",
        "\"Turkiston jadidlarining otasi\" Mahmudxo'ja Behbudiy (1875–1919) Samarqand yaqinidagi Baxshitepada tug'ilgan, Samarqand va Buxoro madrasalarida o'qib, muftiy darajasiga yetgan; u \"Behbudiya kutubxonasi\"ni tashkil qildi. Munavvarqori Abdurashidxonov (1878–1931) yangi maktablar tashabbuskori, gazeta va jurnallar asoschisi va muharriri, jadid teatri targ'ibotchisi bo'lib, \"Adibi avval\", \"Adibi soniy\", \"Yer yuzi\" darsliklarini yozdi. Toshkentlik hunarmand o'g'li Abdulla Avloniy (1878–1934) 1907-yilda \"Shuhrat\" gazetasini chiqardi, o'z maktabi uchun \"Birinchi muallim\", \"Ikkinchi muallim\", \"Turkiy guliston yoxud axloq\" kitoblarini yaratdi.",
        "## Ma'rifatparvarlarning qarashlari",
        "Jadidlar jaholat, mutaassiblik va madaniyatsizlikni xalq kulfatlarining asosiy sababi deb bildi, podsho yakkahokimligiga (absolyutizm) qarshi chiqib, siyosiy erkinlik va inson huquqlarini yoqladi. Ular Navoiy, Bedil, Mashrab merosiga tayangan. Ularning eng katta yutug'i hukmron mafkuradan mustaqil xalq ta'limi tizimi va milliy matbuotning yaratilishi bo'ldi.",
        "## Yoshlarni chet elda o'qitish",
        "Taraqqiyparvar boylar yoshlarni chet elga o'qishga yuborishga yordam berdi, masalan, andijonlik Mirkomil Mirmo'minboyev bunga katta mablag' ajratdi. 1910-yilda Buxoroda tuzilgan \"Tarbiyai atfol\" (\"Bolalar tarbiyasi\") jamiyati 1911-yilda 15, 1912-yilda 30 talabani Turkiyaga o'qishga jo'natdi.",
    ],
    28: [
        "## Jadidlar va islom",
        "Jadidlar islomni shaxs kamoloti va jamiyat taraqqiyotining muhim asosi deb bilgan. Behbudiy (1909), Avloniy (1910) va Fitrat (1915) islom tarixiga oid asarlar yozib, din aqidalarining noto'g'ri talqiniga qarshi chiqdi. Ular Qur'on va hadislarga tayanib, chin musulmon diniy bilim bilan birga matematika, fizika, kimyo, tibbiyot va tarixni ham bilishi kerakligini isbotlashga urindi. Jadidlar dinni o'zgartirmoqchi bo'lmagan: ular islomga sodiq qolib, unga putur yetkazadigan zararli odatlar va ilmni rad etuvchi qarashlarga qarshi chiqqan.",
        "## Iqtisodiy qarashlar",
        "Jadidlarning fikricha, iqtisodiy mustaqilliksiz siyosiy erkinlikka erishib bo'lmasdi. Ular yer, suv va yer osti boyliklarini o'lka xalqlarining umumiy mulki deb e'lon qilish, mahalliy mutaxassislar tayyorlash, zavod-fabrikalar qurib, mahsulotni o'lkaning o'zida ishlab chiqarishni taklif qildi. Yoshlarni Germaniya kabi rivojlangan davlatlarga o'qishga yuborish uchun mablag' yig'ildi. Toshkentlik Ubaydullaxo'ja Asadullaxo'jayev Rossiyada huquq bo'yicha ta'lim olib, birinchi oliy ma'lumotli o'zbek advokati bo'ldi.",
        "## Siyosiy harakatga aylanish",
        "Jadidlar muammolarni tinch yo'l bilan hal qilishga intilgan. 1917-yil fevral voqealaridan keyin ular mahalliy aholi huquqlarini kengaytirish, boshqaruvni isloh qilish, Davlat Dumasida aholi soniga mos o'rin, matbuot erkinligi talablarini qo'ydi. \"Sho'roi Islomiya\", \"Ittifoq\" kabi tashkilotlar tuzildi. 1917-yil mart boshida Toshkentda \"Musulmon markaziy sho'rosi\" tashkil topdi; uning 350 delegatli qurultoyi bo'lajak davlat Turkiston deb atalishi va unga Buxoro, Xiva hamda general-gubernatorlik kirishini ma'qulladi.",
        "## Turkiston muxtoriyati va fojiali taqdir",
        "Bolsheviklar hokimiyatni egallagach, jadidlar markazi Qo'qonda bo'lgan Turkiston muxtoriyatini e'lon qildi. 72 kun yashagan muxtoriyat sovet qo'shinlari tomonidan tor-mor etildi. Jadidlar ta'qib qilinib, ko'pchiligi 1937–1938-yillardagi qatag'on qurboni bo'ldi.",
    ],
}

TOPICS = [
    topic(25, "Jadidchilik harakatining vujudga kelishi", TEXT[25], [
        tf("\"Jadid\" so'zi \"yangi\" degan ma'noni bildiradi.", "T", "Arabcha so'z."),
        tf("Ismoil G'aspirali 1884-yilda Boqchasaroyda birinchi yangi usul maktabini ochgan.", "T", "Qrimda."),
        tf("Jadidlar ozodlikka faqat qurolli kurash orqali erishish mumkin deb hisoblagan.", "F", "Ular asosiy yo'lni ma'rifatda ko'rgan."),
        tf("Xiva jadidlarining so'l oqimiga Islomxo'ja boshchilik qilgan.", "F", "Islomxo'ja o'ng oqim rahbari edi."),
        mcq("Jadidchilikning asoschisi kim?", ["Ismoil G'aspirali", "Mahmudxo'ja Behbudiy", "Abdulla Avloniy", "Fitrat"], "Qrim-tatar ma'rifatparvari."),
        mcq("G'aspiralining jadid g'oyalarini yoygan gazetasi qaysi?", ["Tarjimon", "Shuhrat", "Oyina", "Sadoi Turkiston"], "Qrimda chiqqan."),
        mcq("1898-yilda Qo'qonda jadid maktabini kim ochgan?", ["Salohiddin domla", "Mannon qori", "Shamsiddin domla", "Bobooxun Salimov"], "Turkistondagi ilk jadid maktablaridan biri."),
        mcq("Yangi usul nima deb atalgan?", ["Usuli savtiya", "Usuli qadim", "Usuli hijo", "Usuli tarbiya"], "Harf-tovush usuli."),
    ], terms=[
        ("Jadid", "\"yangi\" — yangilik tarafdori"),
        ("Maorif", "ta'lim-tarbiya tizimi"),
        ("Usuli savtiya", "harf-tovush usuli"),
    ], dates=[
        ("1884-yil", "Boqchasaroyda birinchi jadid maktabi"),
        ("1893-yil", "G'aspiralining Turkistonga safari"),
        ("1898-yil", "Qo'qonda jadid maktabi"),
    ], people=[
        ("Ismoil G'aspirali", "jadidchilik asoschisi"),
        ("Islomxo'ja", "Xiva bosh vaziri"),
        ("Bobooxun Salimov", "Xiva qozikaloni"),
    ]),

    topic(26, "Jadidlarning dasturiy maqsad va vazifalari", TEXT[26], [
        tf("Jadidlar qizlarni ham o'qitishni yoqlagan.", "T", "Islom ilmni har ikki jinsga farz qilgan, deb ta'kidlagan."),
        tf("1911-yilda Turkistonda 63 ta yangi usul maktabi bo'lgan.", "T", "Ularda 4106 o'quvchi o'qigan."),
        tf("Jadidlar \"usuli qadim\"ni saqlab qolishni talab qilgan.", "F", "Ular undan voz kechishni talab qilgan."),
        tf("Yangi usul maktablarida diniy fanlar umuman o'qitilmagan.", "F", "Islom asoslari ham o'qitilgan."),
        mcq("Jadidlarning siyosiy maqsadi nima edi?", ["Milliy davlat qurish", "Imperiyani kengaytirish", "Xonlikni tiklash", "Chet elga ko'chish"], "Konstitutsion boshqaruv bilan."),
        mcq("Dastlab darsliklar qayerdan keltirilgan?", ["Qozon va Orenburgdan", "Parijdan", "Bag'doddan", "Pekindan"], "Keyin mahalliy darsliklar yozildi."),
        mcq("1917-yilga kelib o'lkada nechtaga yaqin yangi usul maktabi bo'lgan?", ["100", "10", "1000", "5"], "1911-yilda 63 ta edi."),
        mcq("Qaysi biri jadidlar talablaridan biri emas?", ["Podsho yakkahokimligini mustahkamlash", "Milliy qo'shin tuzish", "Milliy pul", "Turkiy tilga davlat maqomi"], "Ular absolyutizmga qarshi edi."),
    ], terms=[
        ("Usuli qadim", "eski ta'lim usuli"),
        ("Konstitutsiya", "davlatning asosiy qonuni"),
        ("Mutaassiblik", "yangilikni rad etuvchi qotib qolgan qarash"),
    ], dates=[
        ("1910-yil", "Toshkentda 24 ta jadid maktabi"),
        ("1911-yil", "63 maktab, 4106 o'quvchi"),
    ], people=[]),

    topic(27, "Jadidchilik harakati namoyandalari va ularning faoliyati", TEXT[27], [
        tf("Behbudiy \"Turkiston jadidlarining otasi\" deb tan olingan.", "T", "1875–1919-yillarda yashagan."),
        tf("\"Tarbiyai atfol\" jamiyati talabalarni Turkiyaga o'qishga yuborgan.", "T", "1911-yilda 15, 1912-yilda 30 kishi."),
        tf("Abdulla Avloniy Samarqandda tug'ilgan.", "F", "U Toshkentda tug'ilgan."),
        tf("Jadidlar podsho yakkahokimligini qo'llab-quvvatlagan.", "F", "Ular absolyutizmga qarshi edi."),
        mcq("\"Shuhrat\" gazetasiga kim asos solgan?", ["Abdulla Avloniy", "Behbudiy", "Munavvarqori", "Fitrat"], "1907-yilda."),
        mcq("\"Adibi avval\" darsligi muallifi kim?", ["Munavvarqori Abdurashidxonov", "Abdulla Avloniy", "Hamza", "Cho'lpon"], "\"Adibi soniy\" va \"Yer yuzi\" ham uniki."),
        mcq("\"Tarbiyai atfol\" jamiyati qayerda tuzilgan?", ["Buxoroda", "Toshkentda", "Xivada", "Qo'qonda"], "1910-yilda."),
        mcq("Yoshlarni o'qitishga mablag' ajratgan andijonlik boy kim?", ["Mirkomil Mirmo'minboyev", "Ubaydullaxo'ja", "Is'hoqxon Ibrat", "Obidjon Mahmudov"], "Taraqqiyparvar sarmoyador."),
    ], terms=[
        ("Ma'rifatparvar", "bilim tarqatuvchi, xalqni ma'rifatli qilishga intiluvchi"),
        ("Absolyutizm", "cheklanmagan yakkahokimlik"),
        ("Senzura", "matbuot ustidan hukumat nazorati"),
    ], dates=[
        ("1907-yil", "\"Shuhrat\" gazetasi"),
        ("1910-yil", "\"Tarbiyai atfol\" jamiyati"),
    ], people=[
        ("Mahmudxo'ja Behbudiy", "jadidlar yetakchisi"),
        ("Munavvarqori Abdurashidxonov", "toshkentlik jadid"),
        ("Abdulla Avloniy", "ma'rifatparvar, shoir"),
    ]),

    topic(28, "Jadidchilik harakatining Turkiston ijtimoiy-siyosiy va madaniy hayotiga ta'siri", TEXT[28], [
        tf("Fitrat 1915-yilda islom tarixiga oid asar yozgan.", "T", "Behbudiy va Avloniy ham shunday asar yozgan."),
        tf("Turkiston muxtoriyatining markazi Qo'qon edi.", "T", "U 72 kun yashagan."),
        tf("Jadidlar islom ta'limotini butunlay o'zgartirmoqchi bo'lgan.", "F", "Ular islomga sodiq bo'lib, zararli odatlarga qarshi chiqqan."),
        tf("Jadidlar qonli to'qnashuvlar tarafdori edi.", "F", "Ular tinch yo'lni afzal ko'rgan."),
        mcq("Birinchi oliy ma'lumotli o'zbek advokati kim?", ["Ubaydullaxo'ja Asadullaxo'jayev", "Munavvarqori", "Fayzulla Xo'jayev", "Behbudiy"], "Rossiyada huquqshunoslik o'qigan."),
        mcq("1917-yil martida Toshkentda qanday tashkilot tuzildi?", ["Musulmon markaziy sho'rosi", "Yosh buxoroliklar", "Tarbiyai atfol", "Ittihod va taraqqiy"], "Qurultoyida 350 delegat qatnashgan."),
        mcq("Turkiston muxtoriyati necha kun yashagan?", ["72", "30", "365", "7"], "Sovet qo'shinlari tor-mor etgan."),
        mcq("Jadidlarning ko'pchiligi qachon qatag'on qilingan?", ["1937–1938-yillarda", "1898-yilda", "1916-yilda", "1991-yilda"], "Sovet qatag'oni."),
    ], terms=[
        ("Delegat", "vakil qilib yuborilgan kishi"),
        ("Avtonomiya (muxtoriyat)", "hududning cheklangan o'zini o'zi boshqarishi"),
        ("Federatsiya", "davlatlarning ittifoq bo'lib birlashuvi"),
    ], dates=[
        ("1917-yil mart", "Musulmon markaziy sho'rosi"),
        ("1917-yil noyabr", "Turkiston muxtoriyati e'lon qilindi"),
        ("1937–1938-yillar", "jadidlar qatag'oni"),
    ], people=[
        ("Abdurauf Fitrat", "buxorolik jadid, olim"),
        ("Ubaydullaxo'ja Asadullaxo'jayev", "birinchi o'zbek advokati"),
    ]),
]
