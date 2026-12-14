"""7-sinf «O'zbekiston tarixi» (2022) — 47–50-mavzular (Xorazmiy, Farg'oniy). Matn o'z so'zlarimiz bilan."""
from helpers import mcq, tf, topic

CHAPTER = "Ma'naviyat va ilm-fan"

TEXT = {
    47: [
        "## Algebra asoschisi",
        "Buyuk matematik, astronom va geograf Abu Ja'far Muhammad ibn Muso al-Xorazmiy (783–850) Xivada tug'ilgan. U algebra fanining asoschisi sifatida mashhur: \"algebra\" so'zi uning \"Al-jabr val-muqobala\" risolasi nomidan olingan, olimning \"al-Xorazmiy\" nomi esa fanda \"algoritm\" shaklida abadiy o'rnashib qolgan. Xorazmiy algebrada uch xil miqdor bilan ishlagan: ildiz (jizr) yoki narsa (shay), kvadrat (mol) va oddiy son (dirham); tenglamalar shu miqdorlar orasidagi munosabatlardir.",
        "## Asarlari",
        "Xorazmiyning 20 dan ortiq asaridan 10 tasi bizgacha yetib kelgan. Ular orasida \"Al-jabr val-muqobala\", \"Hind hisobi haqida kitob\", \"Qo'shish va ayirish haqida kitob\", geografiyaga oid \"Kitob surat al-arz\", \"Zij\", usturlob yasash va u bilan ishlashga oid kitoblar, \"Kitob at-tarix\" bor. Olim \"Al-jabr val-muqobala\"ni meros taqsimlash, vasiyat, savdo, adliya ishlari, yer o'lchash va kanal o'tkazishda odamlarga zarur bo'lgani uchun yozganini aytgan. Asar algebra asoslari va uni amalda qo'llashga bag'ishlangan mukammal darslik bo'lgan: unda Bobildan ma'lum bo'lgan birinchi va ikkinchi darajali tenglamalarni yechish qoidalari va ularning isbotlari berilgan.",
        "## O'nlik sanoq va nol",
        "Xorazmiyning arifmetikaga oid risolasi hind raqamlariga asoslangan bo'lib, hozirgi o'nlik sanoq tizimi va amallarning Yevropaga tarqalishiga sabab bo'lgan. U hind olimlarining 1 dan 9 gacha sanoq tizimini o'rganib, nolni son sifatida e'tirof etgan va arab sanoq tizimiga asos solgan. Bu o'z davri matematikasi uchun inqilob bo'lib, murakkab masalalarni yechishga imkon berdi. Yevropalik olimlar asrlar davomida hisob-kitoblari ostiga \"dixit Algoritmi\" — \"Al-Xorazmiy shunday deydi\" deb yozishni sharaf bilgan.",
        "## Geografiya va e'tirof",
        "Xorazmiy xalifa Ma'mun (813–833) uchun jahon xaritasini yaratishga yordam bergan, Yer aylanasini o'lchash loyihasida qatnashib, Suriyadagi Sinjor tekisligida meridian darajasini o'lchagan. Darslikka ko'ra, u G'arbda ko'pchilik Yerni tekis deb yurgan paytda sayyoramiz yumaloq ekanini isbotlagan. 1976-yilda Oydagi kraterlardan biriga Xorazmiy nomi berilgan. Amerikalik tarixchi J. Sarton uni o'z davrining eng buyuk matematigi deb ta'riflagan.",
    ],
    49: [
        "## Hayoti",
        "Abul Abbos Ahmad ibn Muhammad ibn Kasir al-Farg'oniy (797–865) Farg'ona vodiysining Qubo (Quva) qishlog'ida tug'ilgan; uning hayoti haqida ma'lumot juda kam saqlangan. U avval Bag'doddagi rasadxonada ishlagan, so'ng Damashqdagi rasadxonada osmon jismlari harakatini aniqlash va yangi \"Zij\" tuzish ishlariga rahbarlik qilgan. Farg'oniy Ptolemeyning \"Yulduzlar jadvali\"dagi ma'lumotlarni tekshirish va asosiy joylarning geografik koordinatalarini qayta aniqlash ishlarida faol qatnashgan, ayrim astronomik asboblarni ixtiro qilgan va arab tilidagi astronomiya, matematika, geografiya atamalarini tartibga solgan.",
        "## \"Alfraganus\"",
        "Farg'oniyning \"Samoviy harakatlar va umumiy ilmi nujum\" asari \"Astronomiya asoslari haqidagi kitob\" nomi bilan mashhur. U XII asrda ikki marta lotin tiliga, XIII asrda boshqa Yevropa tillariga tarjima qilingach, olim dunyoga \"Alfraganus\" nomi bilan tanildi; bu asar Ispaniya orqali Yevropada astronomiya rivojini boshlab berdi. \"Usturlob yasash haqida kitob\", \"Al-Farg'oniy jadvallari\", \"Yetti iqlimni hisoblash haqida\" kabi asarlari turli mamlakatlar kutubxonalarida saqlanadi. XV asrda Regiomontan Avstriya va Italiya universitetlarida astronomiya ma'ruzalarini Farg'oniy asarlari asosida o'qigan, uning nomini Dante va Shiller tilga olgan. Yan Geveliy 1647-yilgi \"Selenografiya\" kitobida Oydagi kraterlardan biriga Farg'oniy nomini bergan.",
        "## \"Miqyosi Nil\"",
        "861-yilda Farg'oniy Qohira yaqinidagi Ravzo (Roud) orolida Nil suvi sathini o'lchaydigan \"nilometr\" — \"Miqyosi Nil\" inshootini qurgan. Misrda dehqonchilik qilish mumkin bo'lgan yer mamlakatning atigi olti foizini tashkil etgan va bu yerlar Nil suviga bog'liq edi; suv ko'tarilsa daryo bo'yidagi ekinlar suv ostida qolgan, pasaysa uzoqdagi yerlar qurg'oqchilikka uchragan, ammo soliq bir xil undirilgan. Farg'oniy suv sathi va yerning daryodan uzoqligiga qarab soliq jadvalini tuzib, adolatli soliq tizimiga asos solgan. Inshoot o'rtasida suv sathi chiziqlari tortilgan marmar ustun bor va u hozirgacha ishchi holatda saqlanadi.",
        "## Xotira",
        "1998-yilda allomaning 1200 yillik tavalludi keng nishonlandi, 2007-yilda esa Qohirada, \"Miqyosi Nil\" yonida unga haykal o'rnatildi.",
    ],
}

TOPICS = [
    topic(47, "Muhammad ibn Muso al-Xorazmiy", TEXT[47], [
        tf("\"Algebra\" so'zi Xorazmiy risolasining nomidan olingan.", "T", "\"Al-jabr val-muqobala\"dan."),
        tf("Xorazmiyning barcha asarlari bizgacha yetib kelgan.", "F", "20 dan ortiq asaridan 10 tasi yetib kelgan."),
        tf("Xorazmiy nolni son sifatida e'tirof etgan.", "T", "Shunday."),
        tf("Xorazmiy 30 yil Bag'dodda yashagan.", "N", "Bag'dodda necha yil yashagani aytilmagan."),
        mcq("Xorazmiy nomi fanda qaysi atama shaklida qolgan?", ["Algoritm", "Algebra", "Almanax", "Alfraganus"], "\"Algoritm\"."),
        mcq("Oydagi krater qachon Xorazmiy nomi bilan atalgan?", ["1976-yilda", "1647-yilda", "1998-yilda", "2007-yilda"], "1976-yilda."),
        mcq("Xorazmiy meridian darajasini qayerda o'lchagan?", ["Sinjor tekisligida", "Nil bo'yida", "Gurganchda", "Samarqandda"], "Suriyadagi Sinjor tekisligida."),
        mcq("Xorazmiy algebrasida kvadrat qanday atalgan?", ["Mol", "Jizr", "Shay", "Dirham"], "Mol."),
    ], terms=[
        ("Algebra", "\"Al-jabr\" so'zidan kelib chiqqan fan"),
        ("Algoritm", "Xorazmiy nomidan olingan atama"),
        ("Jizr (shay)", "ildiz, noma'lum miqdor"),
        ("Usturlob", "astronomik o'lchov asbobi"),
    ], dates=[
        ("783–850", "Muhammad al-Xorazmiy"),
        ("1976-yil", "Oydagi krater Xorazmiy nomi bilan ataldi"),
    ], people=[
        ("Muhammad al-Xorazmiy", "algebra asoschisi"),
        ("J. Sarton", "amerikalik fan tarixchisi"),
    ]),

    topic(49, "Ahmad Farg'oniy", TEXT[49], [
        tf("Ahmad Farg'oniy Quva qishlog'ida tug'ilgan.", "T", "Qubo (Quva) qishlog'ida."),
        tf("Farg'oniy Yevropada \"Algoritmi\" nomi bilan tanilgan.", "F", "U \"Alfraganus\" nomi bilan tanilgan."),
        tf("\"Miqyosi Nil\" hozirgacha ishchi holatda saqlanadi.", "T", "Shunday."),
        tf("Farg'oniyning 50 ta asari bor.", "N", "Asarlari umumiy soni aytilmagan."),
        mcq("Farg'oniy \"Miqyosi Nil\"ni qachon qurgan?", ["861-yilda", "797-yilda", "1004-yilda", "1647-yilda"], "861-yilda."),
        mcq("Farg'oniy asari qaysi asrda ikki marta lotin tiliga tarjima qilingan?", ["XII asrda", "IX asrda", "XV asrda", "XVIII asrda"], "XII asrda."),
        mcq("XV asrda Farg'oniy asarlari asosida ma'ruza o'qigan olim kim?", ["Regiomontan", "Yan Geveliy", "Dante", "Shiller"], "Regiomontan."),
        mcq("Qohirada Farg'oniy haykali qachon o'rnatilgan?", ["2007-yilda", "1998-yilda", "2006-yilda", "1976-yilda"], "2007-yilda."),
    ], terms=[
        ("Nilometr (Miqyosi Nil)", "Nil suvi sathini o'lchovchi inshoot"),
        ("Zij", "astronomik jadvallar to'plami"),
        ("Alfraganus", "Farg'oniyning Yevropadagi nomi"),
    ], dates=[
        ("797–865", "Ahmad Farg'oniy"),
        ("861-yil", "\"Miqyosi Nil\" qurildi"),
        ("1998-yil", "1200 yillik tavallud nishonlandi"),
        ("2007-yil", "Qohirada haykal o'rnatildi"),
    ], people=[
        ("Ahmad Farg'oniy", "astronom, \"Alfraganus\""),
        ("Regiomontan", "Yevropa Uyg'onish davri olimi"),
        ("Yan Geveliy", "astronom, \"Selenografiya\" muallifi"),
    ]),
]
