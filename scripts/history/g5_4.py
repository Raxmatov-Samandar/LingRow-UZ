"""5-sinf «Tarixdan hikoyalar» — VI bob (23–27-mavzular). Matn o'z so'zlarimiz bilan."""
from helpers import mcq, tf, topic

CHAPTER = "VI bob. Jahon ilm-fanining javohirlari"

TOPICS = [
    topic(23, "Yurtimizda ilm-fan taraqqiyoti", [
        "Ilm-fan rivoji avvalo tinchlikka va hukmdorning ilmga munosabatiga bog'liq bo'lgan: hukmdor olimlarga homiylik qilgan joyda katta kashfiyotlar qilingan. Yurtimiz tarixida IX–XII va XIV–XV asrlar ilm-fan yuksalishi bilan alohida iz qoldirgan.",
        "## Al-Xorazmiy va al-Farg'oniy",
        "Muhammad ibn Muso al-Xorazmiy Xorazmda tug'ilgan (darslikda — Xiva). Uning \"Al-jabr val-muqobala\" asari nomidan Yevropada \"algebra\" atamasi paydo bo'lib, matematikaning shu bo'limiga asos solingan. U hindlarning 0 dan 9 gacha bo'lgan o'nlik sanoq tizimini fanga kiritgan, qo'shish, ayirish, ko'paytirish va bo'lish qoidalarini ishlab chiqqan. Ahmad al-Farg'oniy Farg'onaning Quva shahrida tug'ilgan va astronomiyaga katta hissa qo'shgan. Uning astronomiya asoslari haqidagi kitobi XII asrda lotin tiliga tarjima qilinib, uni Yevropada \"Alfraganus\" nomi bilan mashhur qildi. Misrda Nil daryosi sathini o'lchaydigan qurilma yaratgan; 2007-yilda misrliklar unga haykal o'rnatgan.",
        "## Beruniy va Ibn Sino",
        "Abu Rayhon Beruniy Xorazmning Kat shahrida tug'ilgan; astronomiya, matematika, fizika, geografiya va tarixni mukammal egallagan. \"Hindiston\" asarida u Atlantika okeani ortida katta quruqlik borligini taxmin qilgan — bu XV asr oxirida tasdiqlangan. \"Shayx ur-rais\" (olimlar olimi) deb ulug'langan Abu Ali ibn Sino Buxoro yaqinidagi Afshona qishlog'ida tug'ilgan. Uning \"Tib qonunlari\" asari XII asrda lotin tiliga tarjima qilinib, Yevropa universitetlarida XVII asrgacha darslik bo'lgan; Yevropada u \"Avitsenna\" nomi bilan tanilgan, Brusselda unga haykal o'rnatilgan.",
        "## Ma'mun akademiyasi",
        "Xorazmshohlar davlatini boshqargan ma'muniylar sulolasi (995–1017) davrida ilmga katta e'tibor berildi. Ma'mun II ibn Ma'mun homiyligida 1004-yilda poytaxtda \"Dorul hikma va maorif\" — keyinchalik \"Ma'mun akademiyasi\" deb atalgan ilm markazi tashkil etildi. Unda Abu Nasr ibn Iroq, Beruniy, Ibn Sino, Abulxayr ibn Hammor kabi olimlar ishlagan. Ularning shiori: ilm insonlar hojatini chiqarishga xizmat qilsin.",
    ], [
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

    topic(24, "Mirzo Ulug'bek va uning akademiyasi", [
        "XIV–XV asrlar Vatanimiz ilm-fanining \"oltin asri\" hisoblanadi. Bu Amir Temur va uning nabirasi Mirzo Ulug'bekning ilmga homiyligi natijasi edi. Ulug'bekning otasi Shohruh Mirzo Amir Temurning to'rtinchi o'g'li bo'lgan.",
        "## Ulug'bekning yoshligi",
        "Ulug'bek 1394-yilda tug'ilgan. Amir Temur unga o'z otasining ismi — Muhammad Tarag'ayni qo'ygan. Munajjimlar bola katta olim va buyuk hukmdor bo'lishini bashorat qilgani uchun Temur uni \"Ulug'bek\" deb atay boshlagan. Ulug'bek Movarounnahrda 40 yil hukmronlik qilgan. Unga mashhur olimlar Mavlono Ahmad va Qozizoda Rumiy ustozlik qilgan, bu uning buyuk astronom bo'lib yetishishini belgilab bergan.",
        "## Rasadxona va zij",
        "Ulug'bek Samarqandda osmon jismlarini kuzatish uchun rasadxona qurdirdi. Undagi ulkan asbob yordamida Quyosh, Oy, sayyoralar va yulduzlar o'rganildi. Kuzatishlar natijasida \"Ulug'bek ziji\" deb ataladigan mashhur asar yozildi — unda 1018 yulduzning o'rni va holati bayon etilgan. Ulug'bekdan tarixga oid \"To'rt ulus tarixi\" asari ham meros qolgan.",
        "## Ulug'bek akademiyasi",
        "Samarqanddagi madrasa rasadxona bilan birga \"Ulug'bek akademiyasi\" nomi bilan tarixga kirdi. Fransuz olimi Volter Ulug'bekning buyukligini Samarqandda birinchi fanlar akademiyasini yaratganida ko'rgan. Ulug'bek Buxoro, Samarqand va G'ijduvonda uchta madrasa qurdirgan. Samarqand madrasasida Qozizoda Rumiy, Ulug'bek, Koshiy va Ali Qushchi dars bergan. Buxoro madrasasi eshigiga bilim olish har bir musulmon erkak va ayolning burchi ekani haqidagi hikmat o'yib yozilgan.",
        "1994-yilda Ulug'bek tavalludining 600 yilligi xalqaro miqyosda nishonlandi. BMT 2009-yilni Ulug'bek sharafiga \"Xalqaro astronomiya yili\" deb e'lon qildi.",
    ], [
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

    topic(25, "Adabiyot va san'at ravnaqi", [
        "Alisher Navoiy (1441–1501) — o'zbek xalqining buyuk shoiri, mutafakkiri, davlat arbobi va o'zbek adabiy tilining asoschisi. U 1441-yil 9-fevralda Xuroson poytaxti Hirotda tug'ilgan. Otasi G'iyosiddin Bahodir temuriylar xizmatida bo'lgani uchun Alisher bo'lajak hukmdor Husayn Boyqaro bilan birga tarbiyalangan.",
        "## Navoiyning ijodi",
        "Alisher 4 yoshidan maktabda o'qigan, 15 yoshidayoq turkiy va forsiy she'rlari bilan tanilgan. Turkiy she'rlarini \"Navoiy\", forsiy she'rlarini \"Foniy\" taxallusi bilan yozgan. U turkiy tilda birinchi \"Xamsa\" — besh dostondan iborat buyuk asarni yaratgan; u jahon adabiyotining durdonasiga aylangan. Navoiy odamlarni o'qishga chaqirgan va katta kutubxona barpo ettirgan. U yuqori davlat mansablarida ishlagan, ammo doim oddiy xalq tashvishi bilan yashagan; davlat arboblarini aql va adolatni shior qilishga, xalqni parvarish etishga chaqirgan. Asarlarida ota-onani hurmat qilish farzandning burchi ekanini ta'kidlagan.",
        "## Kamoliddin Behzod",
        "Navoiyning zamondoshi, buyuk rassom Kamoliddin Behzod (1455–1536) Navoiyning muruvvati bilan mohir miniatyurachi bo'lib yetishgan. U Husayn Boyqaroning davlat kutubxonasiga rahbar etib tayinlangan; bu kutubxona o'z davrining badiiy akademiyasiga aylanib, \"Behzod akademiyasi\" deb atalgan. Behzod \"Zafarnoma\", \"Bo'ston\", \"Temurnoma\" va Navoiy asarlariga nafis miniatyuralar chizgan, Husayn Boyqaro, Navoiy, Shayboniyxon kabi zotlarning suratini ishlagan. Toshkentdagi Milliy rassomlik va dizayn institutiga Behzod nomi berilgan; 2000-yilda YUNESKO homiyligida uning 545 yilligi nishonlangan.",
    ], [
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

    topic(26, "Yevropada ilm-fan kashfiyotlari", [
        "XVI asrdan Yevropada ham ilm-fan, ayniqsa tabiiy fanlar tez rivojlana boshladi. Buyuk kashfiyotlar polshalik Nikolay Kopernik hamda italiyalik Jordano Bruno va Galileo Galiley nomlari bilan bog'liq.",
        "## Nikolay Kopernik",
        "Milodiy II asrda yunon olimi Ptolemey Yer olamning markazi, u harakatsiz, Quyosh, Oy va yulduzlar esa uning atrofida aylanadi degan qarashni ilgari surgan edi. Polshalik astronom Nikolay Kopernik bu qarash xato ekanini birinchi bo'lib isbotladi: Yer bir sutkada o'z o'qi atrofida, bir yilda esa Quyosh atrofida bir marta aylanadi. Demak, olamning markazi Yer emas, Quyosh. Kopernik kashfiyotini \"Osmon jismlarining aylanishi haqida\" kitobida bayon etdi. Kitob tez mashhur bo'ldi, ammo diniy aqidalarga zid bo'lgani uchun cherkov uni taqiqladi.",
        "## Jordano Bruno",
        "Italiyalik Jordano Bruno Kopernik ta'limotini yoqlab chiqdi va bundan ham uzoqroq bordi: olam cheksiz, son-sanoqsiz yulduzlardan iborat, har bir yulduz — uzoqdagi Quyosh. Bu fikrlari uchun cherkov uni zindonga tashladi, lekin u fikridan qaytmadi. 1600-yilda Bruno gulxanda yoqib yuborildi.",
        "## Galileo Galiley",
        "Italiyalik olim Galiley o'zi yasagan teleskop bilan osmonni kuzatib, Kopernik va Bruno fikrlarining to'g'riligini dunyoda birinchi bo'lib isbotladi. 1633-yilda cherkov uni qattiq ta'qib qildi, o'lim bilan qo'rqitdi va u ochiqchasiga fikridan voz kechishga majbur bo'ldi. Ammo qalban Kopernik ta'limotiga sodiq qoldi.",
    ], [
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

    topic(27, "Turkiston ma'rifatparvarlari", [
        "Ma'rifat — zamonaviy ta'lim orqali odamlarning bilimi va ongini oshirish, bunga hayotini bag'ishlaganlar esa ma'rifatparvarlar. Yurtimizda ular jadidlar (arabcha \"jadid\" — yangi), harakati esa jadidchilik deb atalgan. Jadidlar faoliyati boshlanganda yurtimiz Rossiya imperiyasining mustamlakasi va ancha qoloq edi.",
        "## Jadidlar maqsadi",
        "Jadidlar Turkistonni ilg'or mamlakatlar qatoriga olib chiqmoqchi edi, buning uchun zamonaviy bilimli mutaxassislar kerak edi. Eski maktablarda asosan diniy bilimlar o'qitilib, fizika, kimyo, biologiya kabi fanlar deyarli o'tilmasdi. Shuning uchun jadidlar \"usuli jadid\" — yangi usul maktablarini ochdi, unda diniy ta'lim bilan birga tabiiy fanlar ham o'qitildi. Ular iqtidorli bolalarni chet elga o'qishga yubordi, gazeta-jurnallar chiqardi, teatrlar tashkil etdi.",
        "## Mahmudxo'ja Behbudiy",
        "Jadidchilik asoschisi Mahmudxo'ja Behbudiy 1875-yilda Samarqandda tug'ilgan. U yangi usul maktabi ochib, unga savod chiqarish va geografiya darsliklarini yozgan. Uning \"Padarkush\" dramasida o'qimagan, johil o'g'ilning otasining qotiliga aylangani hikoya qilinadi. Behbudiy \"Samarqand\" gazetasi va \"Oyina\" jurnalini chiqargan. 1919-yilda u ozodlik dushmanlari tomonidan o'ldirilgan; 2020-yilda tavalludining 145 yilligi nishonlangan.",
        "## Avloniy va Munavvar qori",
        "Abdulla Avloniy 1878-yilda Toshkentda tug'ilgan, arab, fors va rus tillarini bilgan. Toshkentda yangi usul maktabi ochib, \"Birinchi muallim\", \"Ikkinchi muallim\", \"Turkiy guliston yoxud axloq\" darsliklarini yozgan va \"Turon\" teatr jamoasini tuzgan. Munavvar qori Abdurashidxonov 1901-yilda Toshkentda yangi usul maktabini ochgan, darsliklar yozgan va jadidlar yo'lboshchisiga aylangan; mustaqillik uchun kurashgani uchun 1931-yilda otib tashlangan.",
        "Mustaqillikdan keyin bu fidoyilarning nomi tiklandi: 2000-yilda Toshkentda \"Shahidlar xotirasi\" yodgorlik majmuasi, 2002-yilda uning tarkibida \"Qatag'on qurbonlari xotirasi\" muzeyi barpo etildi.",
    ], [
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
