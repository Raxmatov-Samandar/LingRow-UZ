"""5-sinf «Tarixdan hikoyalar» — VI bob (23–27-mavzular). Matn o'z so'zlarimiz bilan."""
from helpers import mcq, tf, topic
from t5_4 import TEXT

CHAPTER = "VI bob. Jahon ilm-fanining javohirlari"

TOPICS = [
    topic(23, "Yurtimizda ilm-fan taraqqiyoti", TEXT[23], [
        tf("\"Algebra\" atamasi al-Xorazmiy asari nomidan kelib chiqqan.", "T", "\"Al-jabr\" — Yevropada \"algebra\"."),
        tf("Ahmad al-Farg'oniy Yevropada \"Avitsenna\" nomi bilan mashhur.", "F", "Al-Farg'oniy — \"Alfraganus\"; \"Avitsenna\" — Ibn Sino."),
        tf("Beruniy Atlantika okeani ortida quruqlik borligini taxmin qilgan.", "T", "\"Hindiston\" asarida; XV asr oxirida tasdiqlangan."),
        tf("Ibn Sino Ma'mun akademiyasining birinchi rahbari bo'lgan.", "N", "Akademiyaga kim rahbarlik qilgani matnda aytilmagan; Ibn Sino unda ishlagan olimlardan biri."),
        mcq("Ma'mun akademiyasi qaysi yili tashkil etilgan?", ["1004-yilda", "995-yilda", "1017-yilda", "1394-yilda"], "1004-yilda, Ma'mun II homiyligida."),
        mcq("Ibn Sinoning qaysi asari Yevropada XVII asrgacha darslik bo'lgan?", ["\"Tib qonunlari\"", "\"Hindiston\"", "\"Al-jabr val-muqobala\"", "\"Ulug'bek ziji\""], "\"Tib qonunlari\"."),
        mcq("Ahmad al-Farg'oniy Misrda nimani yaratgan?", ["Nil sathini o'lchaydigan qurilma", "Birinchi globus", "Suv tegirmoni", "Kompas"], "Nil daryosi sathini o'lchovchi qurilma."),
        mcq("Beruniy qaysi shaharda tug'ilgan?", ["Kat", "Quva", "Afshona", "Buxoro"], "Xorazmning Kat shahrida."),
    ], terms=[
        ("Algebra", "matematikaning al-Xorazmiy asari nomidan kelib chiqqan bo'limi"),
        ("Shayx ur-rais", "\"olimlar olimi\" — Ibn Sinoning faxriy nomi"),
        ("Akademiya", "olimlar birlashgan ilmiy markaz"),
    ], dates=[
        ("995–1017-yillar", "Ma'muniylar sulolasi hukmronligi"),
        ("1004-yil", "Ma'mun akademiyasi tashkil etildi"),
        ("2007-yil", "Misrda al-Farg'oniyga haykal o'rnatildi"),
    ], people=[
        ("Muhammad al-Xorazmiy", "matematik, algebra asoschisi"),
        ("Ahmad al-Farg'oniy", "astronom (Alfraganus)"),
        ("Abu Rayhon Beruniy", "qomusiy olim"),
        ("Abu Ali ibn Sino", "tabib va faylasuf (Avitsenna)"),
        ("Ma'mun II ibn Ma'mun", "Xorazmshoh, ilm homiysi"),
    ]),

    topic(24, "Mirzo Ulug'bek va uning akademiyasi", TEXT[24], [
        tf("Ulug'bekning asl ismi Muhammad Tarag'ay bo'lgan.", "T", "Amir Temur unga o'z otasining ismini qo'ygan."),
        tf("\"Ulug'bek ziji\"da 1018 ta shahar haqida ma'lumot berilgan.", "F", "Zijda 1018 ta yulduzning o'rni va holati bayon etilgan."),
        tf("Ulug'bek Movarounnahrda 40 yil hukmronlik qilgan.", "T", "Matnda 40 yil deyilgan."),
        tf("Ulug'bek rasadxonasi uch yilda qurib bitkazilgan.", "N", "Rasadxona qancha vaqtda qurilgani matnda aytilmagan."),
        mcq("Ulug'bekning otasi kim bo'lgan?", ["Shohruh Mirzo", "Umarshayx Mirzo", "Mironshoh", "Husayn Boyqaro"], "Shohruh Mirzo — Amir Temurning to'rtinchi o'g'li."),
        mcq("Ulug'bek tarixga oid qaysi asarni yozgan?", ["\"To'rt ulus tarixi\"", "\"Zafarnoma\"", "\"Boburnoma\"", "\"Tarixiy yilnomalar\""], "\"To'rt ulus tarixi\"."),
        mcq("Ulug'bek qaysi shaharlarda madrasa qurdirgan?", ["Buxoro, Samarqand, G'ijduvon", "Hirot, Marv, Balx", "Toshkent, Termiz, Qarshi", "Xiva, Kat, Urganch"], "Uchta madrasa: Buxoro, Samarqand, G'ijduvon."),
        mcq("BMT qaysi yilni Ulug'bek sharafiga \"Xalqaro astronomiya yili\" deb e'lon qilgan?", ["2009-yil", "1994-yil", "2004-yil", "2019-yil"], "2009-yil."),
    ], terms=[
        ("Rasadxona", "osmon jismlarini kuzatadigan ilmiy muassasa"),
        ("Zij", "yulduzlar o'rni va harakatlari jadvali"),
        ("Munajjim", "yulduzlarni kuzatib bashorat qiluvchi"),
    ], dates=[
        ("1394-yil", "Mirzo Ulug'bek tug'ildi"),
        ("1994-yil", "Ulug'bek tavalludining 600 yilligi nishonlandi"),
        ("2009-yil", "Xalqaro astronomiya yili"),
    ], people=[
        ("Mirzo Ulug'bek", "hukmdor va astronom, Amir Temurning nabirasi"),
        ("Qozizoda Rumiy", "Ulug'bekning ustozi"),
        ("Ali Qushchi", "Samarqand madrasasida dars bergan olim"),
        ("Volter", "fransuz olimi, Ulug'bekni yuksak baholagan"),
    ]),

    topic(25, "Adabiyot va san'at ravnaqi", TEXT[25], [
        tf("Alisher Navoiy Hirot shahrida tug'ilgan.", "T", "1441-yil 9-fevralda Hirotda."),
        tf("Navoiy forsiy she'rlarini \"Navoiy\" taxallusi bilan yozgan.", "F", "Forsiy she'rlar — \"Foniy\", turkiy she'rlar — \"Navoiy\" taxallusida."),
        tf("Behzod Husayn Boyqaroning davlat kutubxonasiga rahbar bo'lgan.", "T", "Kutubxona \"Behzod akademiyasi\"ga aylangan."),
        tf("Navoiy \"Xamsa\"ni 20 yilda yozib tugatgan.", "N", "\"Xamsa\" qancha vaqtda yozilgani matnda aytilmagan."),
        mcq("Navoiy kim bilan birga tarbiyalangan?", ["Husayn Boyqaro", "Mirzo Ulug'bek", "Zahiriddin Bobur", "Kamoliddin Behzod"], "Bo'lajak hukmdor Husayn Boyqaro bilan."),
        mcq("\"Xamsa\" nechta dostondan iborat?", ["Beshta", "Uchta", "Ettita", "O'nta"], "\"Xamsa\" — besh doston."),
        mcq("Behzod tasviriy san'atning qaysi turida ijod qilgan?", ["Miniatyura", "Haykaltaroshlik", "Me'morchilik", "Qoyatosh suratlari"], "Behzod — miniatyurachi rassom."),
        mcq("Navoiy necha yoshida she'rlari bilan tanilgan?", ["15 yoshida", "4 yoshida", "25 yoshida", "40 yoshida"], "15 yoshidayoq."),
    ], terms=[
        ("Taxallus", "shoirning ijodiy nomi"),
        ("Xamsa", "besh dostondan iborat asar"),
        ("Miniatyura", "nafis ishlangan kichik hajmli rasm"),
        ("Hirot", "hozirgi Afg'onistondagi shahar"),
    ], dates=[
        ("1441-yil 9-fevral", "Alisher Navoiy tug'ildi"),
        ("2000-yil", "Behzod tavalludining 545 yilligi nishonlandi"),
    ], people=[
        ("Alisher Navoiy", "shoir, mutafakkir, davlat arbobi"),
        ("Husayn Boyqaro", "Xuroson hukmdori"),
        ("Kamoliddin Behzod", "miniatyurachi rassom"),
    ]),

    topic(26, "Yevropada ilm-fan kashfiyotlari", TEXT[26], [
        tf("Kopernik olamning markazi Quyosh ekanini isbotlagan.", "T", "Yer Quyosh atrofida aylanadi."),
        tf("Ptolemey Yer Quyosh atrofida aylanadi deb hisoblagan.", "F", "Ptolemey Yerni harakatsiz va olam markazi deb bilgan."),
        tf("Jordano Bruno 1600-yilda gulxanda yoqib yuborilgan.", "T", "Cherkov ruhoniylari uni yoqib yuborgan."),
        tf("Galiley teleskopini Gollandiyada sotib olgan.", "N", "Matnda Galiley teleskopni o'zi yaratgani aytilgan; sotib olish haqida gap yo'q."),
        mcq("Kopernik kashfiyoti qaysi kitobda bayon etilgan?", ["\"Osmon jismlarining aylanishi haqida\"", "\"Ulug'bek ziji\"", "\"Tib qonunlari\"", "\"Hindiston\""], "\"Osmon jismlarining aylanishi haqida\"."),
        mcq("Nikolay Kopernik qaysi mamlakatdan bo'lgan?", ["Polsha", "Italiya", "Fransiya", "Angliya"], "Polshalik astronom."),
        mcq("Galiley qaysi yili cherkov ta'qibiga uchragan?", ["1633-yilda", "1600-yilda", "1543-yilda", "1492-yilda"], "1633-yilda."),
        mcq("Bruno fikricha, har bir yulduz nima?", ["Uzoqdagi Quyosh", "Yerning yo'ldoshi", "Osmondagi teshik", "Kichik sayyora"], "Har bir yulduz — Yerdan uzoqdagi Quyosh."),
    ], terms=[
        ("Teleskop", "osmon jismlarini kuzatish asbobi"),
        ("Cherkov", "xristian diniy tashkiloti"),
    ], dates=[
        ("Milodiy II asr", "Ptolemey Yerni olam markazi deb e'lon qildi"),
        ("1600-yil", "Jordano Bruno yoqib yuborildi"),
        ("1633-yil", "Galiley cherkov ta'qibiga uchradi"),
    ], people=[
        ("Nikolay Kopernik", "polshalik astronom"),
        ("Jordano Bruno", "italiyalik olim"),
        ("Galileo Galiley", "italiyalik olim, teleskop bilan kuzatgan"),
        ("Ptolemey", "yunon olimi"),
    ]),

    topic(27, "Turkiston ma'rifatparvarlari", TEXT[27], [
        tf("\"Jadid\" so'zi arabchada \"yangi\" degan ma'noni beradi.", "T", "Jadid — yangilik tarafdori."),
        tf("Eski maktablarda tabiiy fanlar keng o'qitilgan.", "F", "Eski maktablarda asosan diniy bilimlar o'qitilib, tabiiy fanlar deyarli o'tilmagan."),
        tf("Munavvar qori 1901-yilda Toshkentda yangi usul maktabini ochgan.", "T", "Matnda shunday deyilgan."),
        tf("\"Padarkush\" birinchi marta Buxoroda sahnalashtirilgan.", "N", "Asar qayerda birinchi qo'yilgani matnda aytilmagan."),
        mcq("Turkiston jadidchilik harakatining asoschisi kim?", ["Mahmudxo'ja Behbudiy", "Abdulla Avloniy", "Munavvar qori", "Alisher Navoiy"], "Mahmudxo'ja Behbudiy."),
        mcq("Behbudiy qaysi gazetani chiqargan?", ["\"Samarqand\"", "\"Turon\"", "\"Oyina\"", "\"Birinchi muallim\""], "\"Samarqand\" gazetasi (\"Oyina\" — jurnal)."),
        mcq("Abdulla Avloniy tuzgan teatr jamoasi qanday atalgan?", ["\"Turon\"", "\"Padarkush\"", "\"Oyina\"", "\"Samarqand\""], "\"Turon\" teatr jamoasi."),
        mcq("\"Qatag'on qurbonlari xotirasi\" muzeyi qachon barpo etilgan?", ["2002-yilda", "2000-yilda", "1991-yilda", "2020-yilda"], "2002-yilda; \"Shahidlar xotirasi\" majmuasi — 2000-yilda."),
    ], terms=[
        ("Ma'rifat", "zamonaviy ta'lim orqali bilim va ongni oshirish"),
        ("Jadid", "(arabcha \"yangi\") yangilik tarafdori"),
        ("Usuli jadid", "yangi usul maktabi"),
        ("Mustamlaka", "kuchliroq davlat bosib olgan mamlakat"),
        ("Qatag'on", "erkin fikrlovchilarni quvg'in qilish va yo'q qilish"),
    ], dates=[
        ("1875-yil", "Mahmudxo'ja Behbudiy tug'ildi"),
        ("1901-yil", "Munavvar qori Toshkentda yangi usul maktabini ochdi"),
        ("1919-yil", "Behbudiy o'ldirildi"),
        ("2000-yil", "\"Shahidlar xotirasi\" majmuasi barpo etildi"),
    ], people=[
        ("Mahmudxo'ja Behbudiy", "jadidchilik asoschisi"),
        ("Abdulla Avloniy", "ma'rifatparvar, darsliklar muallifi"),
        ("Munavvar qori Abdurashidxonov", "jadidlar yo'lboshchisi"),
    ]),
]
