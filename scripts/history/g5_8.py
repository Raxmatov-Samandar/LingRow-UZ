"""5-sinf «Tarixdan hikoyalar» — XI–XIII boblar (45–52-mavzular). Matn o'z so'zlarimiz bilan."""
from helpers import mcq, tf, topic

CH11 = "XI bob. O'zbekiston mustaqil taraqqiyot yo'lida"
CH12 = "XII bob. Dunyo xalqlari XXI asrda"
CH13 = "XIII bob. Yangi O'zbekiston"

CH11_TOPICS = [
    topic(45, "O'zbekiston davlat mustaqilligining qo'lga kiritilishi", [
        "O'zbekiston Sovet Ittifoqi tarkibida mustamlaka edi. XX asrning 80-yillarida Ittifoq inqirozga yuz tutdi, xalqlarning mustaqillik uchun kurashi bu inqirozni chuqurlashtirdi. Shunday paytda 1989-yil 23-iyunda respublikaga Islom Karimov rahbar bo'ldi.",
        "## Birinchi Prezident",
        "1990-yil 24-martda O'zbekistonda birinchi marta prezidentlik lavozimi ta'sis etildi va Islom Karimov Prezident etib saylandi. \"Prezident\" lotincha so'z bo'lib, \"oldinda o'tiruvchi\" degani; u ma'lum muddatga saylanadigan davlat boshlig'idir. 1990-yilda \"Mustaqillik Deklaratsiyasi\" qabul qilindi.",
        "## Mustaqillik e'lon qilindi",
        "1991-yil avgustida Ittifoq rahbarlari uni kuch bilan saqlab qolishga urindi, ammo muvaffaqiyatsiz. 31-avgustda Oliy Kengash \"O'zbekiston Respublikasining Davlat mustaqilligi asoslari to'g'risida\"gi qonunni qabul qildi, 1-sentabr Mustaqillik kuni deb belgilandi. Dunyo xaritasida yangi davlat paydo bo'ldi. 1991-yil 29-dekabrda Islom Karimov muqobillik asosida — bir necha nomzod ichidan — mustaqil O'zbekiston Prezidenti etib saylandi.",
        "## Davlat ramzlari",
        "Ramzlar davlatni dunyoga tanitadi va xalqning o'tmishi, orzularini aks ettiradi. Davlat bayrog'i 1991-yil 18-noyabrda, gerbi 1992-yil 2-iyulda, madhiyasi 1992-yil 10-dekabrda tasdiqlandi. Mustaqillik bilan Qoraqalpog'istonga O'zbekiston tarkibidagi respublika maqomi berildi; u o'z Konstitutsiyasi va ramzlariga ega. O'zbeklar va qoraqalpoqlar asrlar davomida og'a-inidek yashab kelgan.",
    ], [
        tf("Prezidentlik lavozimi O'zbekistonda 1990-yil 24-martda ta'sis etilgan.", "T", "Shu kuni Islom Karimov Prezident etib saylangan."),
        tf("Mustaqillik kuni 31-avgust deb belgilangan.", "F", "31-avgustda qonun qabul qilingan; Mustaqillik kuni — 1-sentabr."),
        tf("Qoraqalpog'iston o'z Konstitutsiyasi va ramzlariga ega.", "T", "U O'zbekiston tarkibidagi respublika."),
        tf("Davlat madhiyasi matnini Islom Karimov yozgan.", "N", "Madhiya muallifi matnda aytilmagan."),
        mcq("\"Prezident\" so'zi nimani anglatadi?", ["Oldinda o'tiruvchi", "Xalq vakili", "Bosh qo'mondon", "Qonun chiqaruvchi"], "Lotincha: oldinda o'tiruvchi."),
        mcq("Davlat bayrog'i qachon tasdiqlangan?", ["1991-yil 18-noyabr", "1992-yil 2-iyul", "1992-yil 10-dekabr", "1991-yil 1-sentabr"], "Bayroq — 1991-yil 18-noyabr; gerb — 1992-yil 2-iyul; madhiya — 1992-yil 10-dekabr."),
        mcq("Islom Karimov mustaqil O'zbekiston Prezidenti etib qachon saylangan?", ["1991-yil 29-dekabr", "1990-yil 24-mart", "1989-yil 23-iyun", "1992-yil 2-iyul"], "1991-yil 29-dekabrda, muqobillik asosida."),
        mcq("\"Muqobillik\" nimani bildiradi?", ["Lavozimga kamida ikki nomzod bo'lishi", "Saylovsiz tayinlash", "Bir umrga saylash", "Faqat bitta nomzod"], "Nomzodlar ikkitadan kam bo'lmasligi."),
    ], terms=[
        ("Prezident", "ma'lum muddatga saylanadigan davlat boshlig'i"),
        ("Gerb", "davlat muhri, pul va hujjatlardagi farqli belgi"),
        ("Bayroq", "davlat mustaqilligining asosiy ramzi"),
        ("Muqobillik", "lavozimga nomzodlarning ikkitadan kam bo'lmasligi"),
    ], dates=[
        ("1990-yil 24-mart", "Islom Karimov Prezident etib saylandi"),
        ("1991-yil 31-avgust", "Davlat mustaqilligi to'g'risidagi qonun qabul qilindi"),
        ("1991-yil 1-sentabr", "Mustaqillik kuni"),
        ("1991-yil 18-noyabr", "Davlat bayrog'i tasdiqlandi"),
        ("1992-yil 2-iyul", "Davlat gerbi tasdiqlandi"),
        ("1992-yil 10-dekabr", "Davlat madhiyasi tasdiqlandi"),
    ], people=[
        ("Islom Karimov", "O'zbekistonning Birinchi Prezidenti (1938–2016)"),
    ]),

    topic(46, "O'zbekiston iqtisodiyotidagi yutuqlar", [
        "Sovet davrida O'zbekiston Ittifoqni paxta bilan ta'minlardi va o'ziga kerakli g'allaning asosiy qismini paxta evaziga olardi. Ittifoq parchalangach, aloqalar uzilib, respublikada atigi bir haftalik g'alla zaxirasi qolgan kunlar ham bo'ldi.",
        "## G'alla mustaqilligi",
        "Islom Karimov tashabbusi bilan g'alla mustaqilligiga erishish qarori qabul qilindi: paxta maydonlari qisqartirilib, bo'shagan yerlarga g'alla ekildi va hosildorlik oshirildi. 2003-yilda O'zbekiston g'alla mustaqilligiga erishdi — 5,1 million tonna g'alla yetishtirildi, bu 1991-yildagidan 5,5 baravar ko'p edi. 2007-yilda qishloq xo'jaligida fermer xo'jaliklari to'la qaror topdi, g'allani eksport qilish imkoni paydo bo'ldi. 2019-yilda 8 million tonnadan ortiq g'alla olindi.",
        "## Paxta — oq oltin",
        "O'zbekiston paxta yetishtirish va eksport qilishda dunyoda yetakchilar qatorida. Bir tonna paxtadan o'rtacha 320–350 kg tola olinadi, undan 3500 kv. metr gazlama to'qish mumkin; yana 620 kg chigit chiqadi, undan moy, kunjara va boshqa mahsulotlar olinadi. O'zbek paxtasi tolasi sifatli bo'lgani uchun jahonda talab katta; Toshkentda \"Xalqaro O'zbekiston paxta yarmarkasi\" an'anaga aylangan.",
        "## Zamonaviy sanoat",
        "Sanoatsiz iqtisodiyot rivojlanmaydi: elektr energiyasi bo'lmasa korxonalar to'xtaydi, mashinasozlik bo'lmasa qishloq texnikasi va avtomobil yaratilmaydi, kimyo sanoatisiz o'g'it va zararkunandalarga qarshi vositalar bo'lmaydi. Buning uchun yangicha fikrlaydigan yosh mutaxassislar kerak; shu maqsadda \"Vatan iftixorlari\" uyushmasini tuzish taklif qilingan.",
    ], [
        tf("O'zbekiston 2003-yilda g'alla mustaqilligiga erishgan.", "T", "Shu yili 5,1 mln tonna g'alla yetishtirilgan."),
        tf("G'alla mustaqilligi uchun paxta maydonlari kengaytirilgan.", "F", "Paxta maydonlari qisqartirilib, o'rniga g'alla ekilgan."),
        tf("Fermer xo'jaliklari 2007-yilda to'la qaror topgan.", "T", "Bu g'allani eksport qilishga imkon yaratgan."),
        tf("2019-yilda O'zbekiston paxta yetishtirishda dunyoda birinchi o'rinni olgan.", "N", "Matnda faqat \"yetakchi o'rinlarda\" deyilgan."),
        mcq("2003-yilda qancha g'alla yetishtirilgan?", ["5,1 million tonna", "8 million tonna", "3 million tonna", "620 ming tonna"], "5 mln 100 ming tonna."),
        mcq("Bir tonna paxtadan o'rtacha qancha tola olinadi?", ["320–350 kg", "620 kg", "110 kg", "3500 kg"], "320–350 kg tola, 620 kg chigit."),
        mcq("Ittifoq parchalangach, eng og'ir paytda g'alla zaxirasi qancha vaqtga yetardi?", ["Bir haftaga", "Bir oyga", "Bir yilga", "Bir kunga"], "Atigi bir haftalik zaxira qolgan."),
        mcq("Kimyo sanoati qishloq xo'jaligiga nima beradi?", ["Mineral o'g'it va zararkunandalarga qarshi vositalar", "Traktor va kombaynlar", "Elektr energiyasi", "Gazlama"], "O'g'itlar hosildorlikni oshiradi."),
    ], terms=[
        ("Iqtisodiyot", "aholini zarur narsalar bilan ta'minlovchi xo'jalik, ishlab chiqarish"),
        ("Eksport", "mahsulotni chet elga sotish"),
        ("Yarmarka", "mahsulotlar ko'rgazmasi va savdosi"),
        ("Chigit", "paxta urug'i"),
    ], dates=[
        ("2003-yil", "G'alla mustaqilligiga erishildi"),
        ("2007-yil", "Fermer xo'jaliklari to'la qaror topdi"),
        ("2019-yil", "8 mln tonnadan ortiq g'alla yetishtirildi"),
    ]),

    topic(47, "Ma'naviy-ma'rifiy yuksalish", [
        "Qadriyat — insonlar uchun qadrli va qimmatli bo'lgan barcha narsalar. Ular avloddan avlodga meros bo'lib o'tadi va boyib boradi. Mustamlaka yillarida ko'plab qadriyatlarimiz kamsitildi, mustaqillikdan so'ng esa ular tiklana boshladi.",
        "## Davlat tili",
        "1989-yil 21-oktabrda o'zbek tiliga davlat tili maqomi berildi. Ammo bu qonun uzoq vaqt to'la bajarilmagani uchun 2019-yil 21-oktabrda Prezident farmoni qabul qilinib, 21-oktabr \"O'zbek tili bayrami kuni\" deb belgilandi. Asosiy e'tibor tilning sofligi, boyishi va nutq madaniyatiga qaratildi.",
        "## Navro'z va diniy bayramlar",
        "Navro'z — qadimiy bayram; qadimda u kunlarda hatto urushlar to'xtatilgan, dehqonchilik ishlari ham shu paytda boshlangan. Sovet davrida u \"eskilik sarqiti\" deb taqiqlangan edi. 1990-yildan Navro'z qayta tiklandi, 21-mart milliy bayram va dam olish kuni bo'ldi. 1991-yildan Qurbon hayiti, 1992-yildan Ramazon hayitining birinchi kuni dam olish kuni qilindi; Qur'on ma'nolari va hadislar o'zbek tilida nashr etildi.",
        "## Bag'rikenglik va totuvlik",
        "Diniy bag'rikenglik — Vatani bir, e'tiqodi har xil fuqarolarning bir-birining dinini hurmat qilishi. O'zbekistonda 16 diniy konfessiyaga mansub tashkilotlar faoliyat yuritadi va ular qonun oldida teng. Mamlakatda 130 dan ortiq millat va elat vakillari yashaydi. Maktablarda o'zbek tilidan tashqari yana 6 tilda ta'lim beriladi, darsliklar 7 tilda nashr etiladi; millatlar o'z milliy-madaniy markazlarini tuzishi mumkin.",
    ], [
        tf("O'zbek tiliga davlat tili maqomi 1989-yil 21-oktabrda berilgan.", "T", "Birinchi Prezident tashabbusi bilan."),
        tf("Sovet davrida Navro'z davlat bayrami bo'lgan.", "F", "U \"eskilik sarqiti\" deb taqiqlangan, 1990-yilda tiklangan."),
        tf("O'zbekistonda 130 dan ortiq millat vakillari yashaydi.", "T", "130 dan ortiq millat va elat."),
        tf("Qadimda Navro'z kunlari bozorlar yopilgan.", "N", "Matnda urushlar to'xtatilgani aytilgan, bozorlar haqida emas."),
        mcq("\"O'zbek tili bayrami kuni\" qaysi sana?", ["21-oktabr", "21-mart", "1-sentabr", "8-dekabr"], "21-oktabr."),
        mcq("Maktablarda o'zbek tilidan tashqari yana nechta tilda ta'lim beriladi?", ["6 ta", "16 ta", "3 ta", "130 ta"], "Qoraqalpoq, rus, tojik, turkman, qozoq va qirg'iz tillarida."),
        mcq("O'zbekistonda nechta diniy konfessiya tashkilotlari faoliyat yuritadi?", ["16 ta", "6 ta", "130 ta", "7 ta"], "16 diniy e'tiqodga mansub tashkilotlar."),
        mcq("Navro'z qaysi yildan qayta tiklangan?", ["1990-yildan", "1991-yildan", "1989-yildan", "2019-yildan"], "1990-yildan, 21-mart dam olish kuni."),
    ], terms=[
        ("Qadriyat", "insonlar uchun qadrli, qimmatli bo'lgan narsalar"),
        ("Diniy bag'rikenglik", "turli e'tiqoddagilarning bir-birini hurmat qilishi"),
        ("Hadis ilmi", "Payg'ambar so'zlari va ko'rsatmalarini to'plash va saralash ilmi"),
    ], dates=[
        ("1989-yil 21-oktabr", "O'zbek tiliga davlat tili maqomi berildi"),
        ("1990-yil", "Navro'z qayta tiklandi"),
        ("2019-yil 21-oktabr", "\"O'zbek tili bayrami kuni\" belgilandi"),
    ]),

    topic(48, "O'zbekiston va jahon", [
        "O'zbekiston mustaqilligini dunyo davlatlari birin-ketin tan oldi va mamlakat ular bilan teng huquqli hamkorlik boshladi. Bugun 100 dan ortiq davlat bilan aloqalar o'rnatilgan, ular orasida Rossiya, Xitoy, Janubiy Koreya, Yaponiya va AQSh kabi yirik davlatlar bor.",
        "## Rossiya, Xitoy va Koreya",
        "Rossiya bilan ittifoqchilik munosabatlari to'g'risida shartnoma imzolangan, Rossiya eng yirik savdo hamkorimiz. Xitoy bilan hamkorlikda qo'shma korxonalar tashkil etilgan, ularning mahsulotlari chet elga ham sotiladi. Janubiy Koreyaning \"DAEWOO\" kompaniyasi bilan Asaka shahrida avtomobil zavodi qurildi; 1996-yil 26-martda birinchi avtomobil ishlab chiqarilib, O'zbekiston avtomobil ishlab chiqaruvchi 28-davlatga aylandi.",
        "## Yaponiya va AQSh",
        "O'zbekiston 2030-yilgacha dunyoning rivojlangan 50 davlati qatoriga kirishni maqsad qilgan, shuning uchun yuksak texnologiyali Yaponiya bilan aloqalar muhim. 2019-yil 17–20-dekabrda Prezident Shavkat Mirziyoyev Yaponiyaga tarixiy tashrif buyurdi. Yaponiyaning 30 ga yaqin olimi Nobel mukofotini olgan, ulardan 6 nafari Nagoya universitetidan. Prezidentimiz shu universitetga ham bordi va faxriy doktor unvonini oldi; u yerda 30 nafar o'zbekistonlik yosh o'qiydi. 2018-yilda Prezident AQShga tashrif buyurib, hamkorlikni yangi bosqichga ko'tarish bo'yicha muzokaralar o'tkazdi. Qo'shni Tojikiston, Qirg'iziston, Qozog'iston, Turkmaniston va Afg'oniston bilan ham munosabatlar rivojlantirilmoqda.",
    ], [
        tf("O'zbekiston 100 dan ortiq davlat bilan hamkorlik qiladi.", "T", "Rossiya, Xitoy, Koreya, Yaponiya, AQSh va boshqalar."),
        tf("Asakadagi avtomobil zavodi Yaponiya bilan hamkorlikda qurilgan.", "F", "U Janubiy Koreyaning \"DAEWOO\" kompaniyasi bilan qurilgan."),
        tf("Prezident Sh. Mirziyoyev Nagoya universitetining faxriy doktori bo'lgan.", "T", "2019-yilgi tashrif chog'ida."),
        tf("Asakada yiliga 1 million avtomobil ishlab chiqariladi.", "N", "Ishlab chiqarish hajmi matnda berilmagan."),
        mcq("Asakada birinchi avtomobil qachon ishlab chiqarilgan?", ["1996-yil 26-mart", "1991-yil 1-sentabr", "2019-yil 17-dekabr", "1992-yil 2-mart"], "1996-yil 26-mart."),
        mcq("O'zbekiston nechanchi avtomobil ishlab chiqaruvchi davlat bo'lgan?", ["28-davlat", "50-davlat", "6-davlat", "100-davlat"], "28-davlat."),
        mcq("O'zbekistonning eng yirik savdo hamkori qaysi davlat?", ["Rossiya", "Xitoy", "Yaponiya", "AQSh"], "Rossiya Federatsiyasi."),
        mcq("O'zbekiston qaysi yilgacha rivojlangan 50 davlat qatoriga kirishni maqsad qilgan?", ["2030-yilgacha", "2021-yilgacha", "2050-yilgacha", "2003-yilgacha"], "2030-yilgacha."),
    ], terms=[
        ("Korporatsiya", "yirik hissadorlik jamiyati"),
        ("Qo'shma korxona", "ikki yoki undan ortiq davlat sheriklari birga tuzgan korxona"),
        ("Nobel mukofoti", "Alfred Nobel vasiyati bilan ta'sis etilgan xalqaro mukofot"),
    ], dates=[
        ("1996-yil 26-mart", "Asakada birinchi avtomobil ishlab chiqarildi"),
        ("2018-yil", "Prezidentning AQShga tashrifi"),
        ("2019-yil 17–20-dekabr", "Prezidentning Yaponiyaga tashrifi"),
    ], people=[
        ("Alfred Nobel", "shvetsiyalik ixtirochi, dinamitni ixtiro qilgan"),
    ]),
]

CH12_TOPICS = [
    topic(49, "Dunyo xavfsizligiga tahdid", [
        "Bugun insoniyat tinchligiga mintaqaviy mojarolar, xalqaro terrorchilik, diniy ekstremizm va ekologik muammolar xavf solmoqda. Islom Karimov 1997-yildayoq \"O'zbekiston XXI asr bo'sag'asida\" asarida bu xavflar haqida ogohlantirgan edi.",
        "## Mintaqaviy mojarolar",
        "Mintaqaviy mojaro — biror hududdagi davlatlar o'rtasidagi nizo yoki bir davlat ichidagi fuqarolar urushi. Qo'shnimiz Afg'oniston xalqi 40 yildan ortiq tinchlik ko'rmadi. Bunday mojarolar qo'shnilar tinchligiga xavf soladi, qochoqlar muammosini tug'diradi, giyohvand moddalar va noqonuniy qurol savdosini ko'paytiradi.",
        "## Terrorchilik va ekstremizm",
        "Terrorchilar suiqasd, garovga olish, portlatish va samolyot olib qochish kabi jinoyatlar sodir etadi. 2001-yil 11-sentabrda ular egallagan samolyotlar Nyu-Yorkdagi Savdo markazi osmono'par binolarini vayron qildi, minglab kishi halok bo'ldi. Ekstremizm — maqsadga zo'ravonlik va terror bilan erishish yo'li; uni diniy aqidaparastlik keltirib chiqaradi. Aqidaparastlar 1999-yil 16-fevralda Toshkentda Islom Karimovga suiqasd uyushtirdi, 2005-yilda Andijonda hokimiyat binosini egalladi, ammo xalq ularni qo'llamadi.",
        "## Orol fojiasi",
        "Ekologik muammolar orasida O'zbekistonni eng ko'p tashvishga solayotgani — Orol fojiasi. Amudaryo va Sirdaryodan yetarli suv kelmagani sababli bir paytlar dunyodagi to'rtinchi yirik ko'l bo'lgan Orol deyarli qurib qoldi, suvi o'nlab baravar sho'rlandi, hayvonot va o'simlik dunyosi halok bo'ldi. Markaziy Osiyoning besh davlati \"Orolni qutqarish xalqaro jamg'armasi\"ni tuzdi. BMT Bosh kotibi Antonio Guterrish Orol bo'yiga keldi va 2018-yilda BMT rahnamoligida Orol bo'yi uchun maxsus jamg'arma tuzildi.",
    ], [
        tf("Afg'oniston xalqi 40 yildan ortiq urush sharoitida yashagan.", "T", "Fuqarolar urushi tufayli."),
        tf("2001-yil 11-sentabr hujumi Londonda sodir bo'lgan.", "F", "Hujum AQShning Nyu-York shahrida bo'lgan."),
        tf("Orol dengizi bir paytlar dunyodagi to'rtinchi yirik ko'l bo'lgan.", "T", "Guterrish shunday deb ta'kidlagan."),
        tf("Orol dengizi 2030-yilgacha to'liq tiklanadi.", "F", "Matnda Orolni avvalgi holiga qaytarib bo'lmasligi aytilgan."),
        mcq("Islom Karimovga suiqasd qachon uyushtirilgan?", ["1999-yil 16-fevral", "2001-yil 11-sentabr", "2005-yil", "1997-yil"], "1999-yil 16-fevralda Toshkentda."),
        mcq("Orol fojiasining asosiy sababi nima?", ["Amudaryo va Sirdaryodan yetarli suv kelmagani", "Zilzila", "Dengizga neft to'kilgani", "Iqlimning sovushi"], "Daryolar suvi dengizga yetib bormagan."),
        mcq("Ekstremizm nima?", ["Maqsadga zo'ravonlik va terror bilan erishish yo'li", "Diniy bag'rikenglik", "Tinch namoyish", "Xalqaro savdo"], "Keskin choralar — zo'ravonlik, kuch ishlatish."),
        mcq("Orol bo'yiga kelgan BMT Bosh kotibi kim?", ["Antonio Guterrish", "Islom Karimov", "Sinzo Abe", "Si Szinpin"], "A. Guterrish."),
    ], terms=[
        ("Mintaqaviy mojaro", "biror hududdagi davlatlar nizosi yoki fuqarolar urushi"),
        ("Ekstremizm", "maqsadga zo'ravonlik bilan erishish yo'li"),
        ("Aqida", "muhokamasiz ishonilishi talab qilinadigan qoidalar"),
        ("Ekologiya", "atrof-muhit holati"),
    ], dates=[
        ("1999-yil 16-fevral", "Toshkentda Prezidentga suiqasd"),
        ("2001-yil 11-sentabr", "Nyu-Yorkdagi terror hujumi"),
        ("2018-yil", "BMT rahnamoligida Orol bo'yi jamg'armasi tuzildi"),
    ], people=[
        ("Antonio Guterrish", "BMT Bosh kotibi"),
    ]),
]

CH13_TOPICS = [
    topic(50, "Milliy tiklanishdan — milliy yuksalish sari", [
        "Shavkat Mirziyoyev 1957-yilda Jizzax viloyatida shifokor oilasida tug'ilgan. 1981-yilda Toshkent irrigatsiya va qishloq xo'jaligini mexanizatsiyalash muhandislari institutini tamomlagan, so'ng Jizzax va Samarqand viloyatlari hokimi bo'lgan. 13 yil Bosh vazir lavozimida ishlagan. 2016-yil 2-sentabrda Islom Karimov vafotidan keyin vaqtincha Prezident vazifasini bajargan va 4-dekabrda Prezident etib saylangan.",
        "## Harakatlar strategiyasi",
        "1991–2016-yillarda milliy tiklanish amalga oshdi; endi maqsad milliy yuksalish — 10–15 yilda rivojlangan 50 davlat qatoriga kirish va xalq turmushini yuksaltirish. 2017-yilda besh yo'nalishli Harakatlar strategiyasi e'lon qilindi: ishlab chiqarishni ko'paytirish; qonun ustuvorligini ta'minlash; Oliy Majlis va siyosiy partiyalar nufuzini oshirish; aholi farovonligi, ta'lim va sog'liqni saqlashni yaxshilash; xavfsizlik, millatlararo totuvlik va qo'shnilar bilan do'stlikni mustahkamlash.",
        "## Besh tashabbus",
        "2019-yilda yoshlarning bo'sh vaqtini mazmunli tashkil etish uchun besh muhim tashabbus ilgari surildi: yoshlarni musiqa, rassomlik, adabiyot va teatrga qiziqtirish; jismoniy chiniqtirish va sport; kompyuter va internetdan samarali foydalanish; kitobxonlikni targ'ib qilish; xotin-qizlarni ish bilan ta'minlash. Ish Toshkent viloyatining Bo'ka tumanidan boshlandi: madaniyat maskanlari ta'mirlandi, sport maydonlari qurildi, maktablar kompyuter bilan ta'minlandi, mahallalarda kutubxonalar ochildi, ayollar uchun tikuvchilik korxonalari qurildi.",
    ], [
        tf("Shavkat Mirziyoyev 13 yil Bosh vazir bo'lgan.", "T", "2016-yilgacha."),
        tf("Harakatlar strategiyasi uch yo'nalishdan iborat.", "F", "U besh yo'nalishdan iborat."),
        tf("Besh tashabbus Bo'ka tumanidan boshlab amalga oshirilgan.", "T", "Toshkent viloyatining Bo'ka tumanidan."),
        tf("Besh tashabbusning biri chet tillarini o'rganishga bag'ishlangan.", "F", "Beshtasi: san'at, sport, kompyuter, kitobxonlik va xotin-qizlar bandligi."),
        mcq("Sh. Mirziyoyev Prezident etib qachon saylangan?", ["2016-yil 4-dekabr", "2016-yil 2-sentabr", "2017-yil 1-yanvar", "2019-yil 22-dekabr"], "2016-yil 4-dekabr."),
        mcq("Harakatlar strategiyasi qachon e'lon qilingan?", ["2017-yilda", "2016-yilda", "2019-yilda", "2021-yilda"], "2017-yilda."),
        mcq("Qaysi biri besh tashabbusga kiradi?", ["Kitobxonlikni keng targ'ib qilish", "Paxta maydonlarini kengaytirish", "Yangi shahar qurish", "Armiyani qisqartirish"], "To'rtinchi tashabbus — kitobxonlik."),
        mcq("\"Milliy yuksalish\" nimani anglatadi?", ["Rivojlangan 50 davlat qatoriga kirish va turmushni yuksaltirish", "Mustaqillikni e'lon qilish", "Yangi davlat ramzlarini qabul qilish", "Paxta yakkahokimligi"], "10–15 yilda rivojlangan 50 davlat qatoriga kirish."),
    ], terms=[
        ("Strategiya", "uzoq muddatli harakat rejasi"),
        ("Qonun ustuvorligi", "hamma — tashkilotlar, amaldorlar va fuqarolar qonunga bo'ysunishi"),
        ("Tashabbus", "biror ishni boshlash taklifi"),
    ], dates=[
        ("2016-yil 4-dekabr", "Sh. Mirziyoyev Prezident etib saylandi"),
        ("2017-yil", "Harakatlar strategiyasi e'lon qilindi"),
        ("2019-yil", "Besh muhim tashabbus ilgari surildi"),
    ], people=[
        ("Shavkat Mirziyoyev", "O'zbekiston Prezidenti"),
    ]),

    topic(51, "Ta'lim-tarbiya — Prezident faoliyatining bosh maqsadi", [
        "Ta'lim-tarbiyaning asosiy vazifasi — o'zligini anglagan vatanparvar avlodni voyaga yetkazish. O'zlikni anglash \"biz kimmiz, kimlarning avlodimiz?\" degan savoldan boshlanadi. Dunyodagi ko'p xalqlarning o'z davlati yo'q; biz o'z davlatiga ega kam sonli xalqlardan birimiz.",
        "## Buyuk ajdodlar izdoshlari",
        "Yurtimiz ikki marta — X–XII va XIV–XV asrlarda Uyg'onish davrini boshdan kechirgan. Xorazmiy, Farg'oniy, Beruniy, Ibn Sino, Imom Buxoriy, Amir Temur, Jaloliddin Manguberdi, Ulug'bek, Navoiy, Bobur kabi allomalar va qahramonlar ajdodlarimizdir. Endi Uchinchi Uyg'onish davriga poydevor qo'yilmoqda.",
        "## Yangi maktablar",
        "Rivojlangan 50 davlat qatoriga kirish aholining 60 foizini tashkil etuvchi yoshlarning bilimiga bog'liq. Shu sababli Mirzo Ulug'bek va Muhammad Xorazmiy nomidagi iqtidorli bolalar maktablari, ijod maktablari, xususiy maktablar va Prezident maktablari ochildi. Prezident maktabiga 4-sinfni bitirganlar orasidan tanlov asosida 144 o'quvchi qabul qilindi; ular haftada 5 kun o'qiydi, asosiy o'lchov — dunyoning nufuzli universitetlariga kira olish. 2019-yil 10-sentabrda maktabga kelgan Prezident o'quvchilarni O'zbekistonning \"oltin fondi\" deb atadi. Ogahiy, Ibrat, Hamid Olimjon va Zulfiya, Erkin Vohidov, Abdulla Oripov kabi adiblar nomidagi ijod maktablari ham tashkil etildi.",
    ], [
        tf("Yurtimiz ikki marta Uyg'onish davrini boshidan kechirgan.", "T", "X–XII va XIV–XV asrlarda."),
        tf("Prezident maktabiga 7-sinfni bitirganlar qabul qilinadi.", "F", "4-sinfni bitirganlar orasidan tanlov asosida qabul qilingan."),
        tf("Yoshlar mamlakat aholisining 60 foizini tashkil etadi.", "T", "Matnda shunday deyilgan."),
        tf("Prezident maktabi o'quvchilari haftada 6 kun o'qiydi.", "F", "Ular haftada 5 kun o'qiydi."),
        mcq("Prezident maktabiga birinchi qabulda nechta o'quvchi olingan?", ["144 nafar", "60 nafar", "30 nafar", "500 nafar"], "144 nafar."),
        mcq("Prezident maktab o'quvchilarini qanday atagan?", ["\"Oltin fond\"", "\"Kelajak yulduzlari\"", "\"Yosh olimlar\"", "\"Vatan qo'riqchilari\""], "O'zbekistonning \"oltin fondi\"."),
        mcq("Prezident maktabi o'quvchilari uchun asosiy o'lchov nima?", ["Dunyoning nufuzli universitetlariga kira olish", "Sport musobaqalarida g'alaba", "Eng ko'p kitob o'qish", "Olimpiada medali soni"], "Nufuzli universitetlarga kirish."),
        mcq("Ikkinchi Uyg'onish davri qaysi asrlarga to'g'ri keladi?", ["XIV–XV asrlar", "X–XII asrlar", "XVII–XVIII asrlar", "XX asr"], "XIV–XV asrlar (Temuriylar davri)."),
    ], terms=[
        ("Uyg'onish davri (Renessans)", "ilm-fan va madaniyat gullagan davr"),
        ("Iqtidorli", "alohida qobiliyatga ega"),
        ("O'zlikni anglash", "o'z xalqi va ajdodlarini bilish, qadrlash"),
    ], dates=[
        ("X–XII asrlar", "Birinchi Uyg'onish davri"),
        ("XIV–XV asrlar", "Ikkinchi Uyg'onish davri"),
        ("2019-yil 10-sentabr", "Prezident Prezident maktabiga tashrif buyurdi"),
    ]),

    topic(52, "XXI asr — ilm-fan va taraqqiyot asri", [
        "Ilm — dunyodagi bilimlar tizimi; \"fan\" so'zi ham shu ma'noda ishlatiladi. Inson jismoniy mehnatini yengillashtirishga intilgani uchun texnikada ulkan kashfiyotlar qilindi.",
        "## Texnika va inson",
        "Texnika — mehnatni yengillashtiradigan va zarur mahsulotni ko'p ishlab chiqarishga imkon beruvchi mashina, asbob va moslamalar: ekskavator, traktor, kombayn, transport, samolyot, raketa, kompyuter, internet. Bir vaqtlar ketmon bilan kanal qazigan inson endi ekskavator ishlatadi. Tibbiyot texnikasi yurak kabi a'zolarni ko'chirib o'tkazishga imkon berdi, inson hatto Oyga qo'ndi. Ilm-fan va texnikadagi bunday yutuqlar fan-texnika inqilobi deb ataladi. Ilm-fanga e'tibor bergan davlatlar rivojlangan, fuqarolari farovon yashamoqda; buyuk kashfiyot egalari Nobel mukofoti bilan taqdirlanadi.",
        "## Nanotexnologiya",
        "XXI asrda ilm-fan yanada shiddatli rivojlanmoqda. Kompyuter yordamida katta ma'lumotlarni yaratish, saqlash va uzatish odatiy holga aylandi: kichik fleshkaga yuzlab kitob sig'adi. Texnologiyalarning ixchamlashuvi nanotexnologiya deyiladi (\"nano\" — milliarddan bir ulush). U ishlab chiqarish, tibbiyot, ekologiya va aviatsiyada yuqori samara beradi. Xulosa: ilmga intilish bo'lmasa, fan rivojlanmaydi, fan rivojlanmasa, mamlakat kelajagi yo'q. Islom Karimovning \"Kuch — bilim va tafakkurda\" degan so'zlari ham shuni anglatadi.",
    ], [
        tf("\"Ilm\" va \"fan\" so'zlari bir ma'noni anglatadi.", "T", "Ikkalasi ham bilimlar tizimini bildiradi."),
        tf("Nanotexnologiya texnikani kattalashtirish demakdir.", "F", "Nanotexnologiya — texnologiyalarning ixchamlashuvi, mittilashuvi."),
        tf("Inson texnika rivoji tufayli Oyga qo'nishga muvaffaq bo'lgan.", "T", "Matnda shunday deyilgan."),
        tf("Birinchi fleshkani o'zbek olimi ixtiro qilgan.", "N", "Bunday ma'lumot matnda yo'q."),
        mcq("Ilm-fan va texnikadagi ulkan yutuqlar tarixga qanday nom bilan kirgan?", ["Fan-texnika inqilobi", "Uyg'onish davri", "Sanoat yarmarkasi", "Harakatlar strategiyasi"], "Fan-texnika inqilobi."),
        mcq("\"Nano\" nimani anglatadi?", ["Milliarddan bir ulush", "Mingdan bir ulush", "Million baravar", "Juda katta"], "Milliardning bir bo'lagi."),
        mcq("\"Kuch — bilim va tafakkurda\" so'zlari kimga tegishli?", ["Islom Karimov", "Abu Ali ibn Sino", "Alfred Nobel", "Mirzo Ulug'bek"], "Birinchi Prezident Islom Karimov."),
        mcq("Qaysi biri texnikaga misol bo'lolmaydi?", ["Qadriyat", "Ekskavator", "Kompyuter", "Kombayn"], "Qadriyat — ma'naviy tushuncha."),
    ], terms=[
        ("Ilm (fan)", "dunyodagi bilimlar tizimi"),
        ("Texnika", "mehnatni yengillashtiruvchi mashina va asboblar majmui"),
        ("Nanotexnologiya", "o'ta mitti o'lchamdagi texnologiya"),
        ("Fan-texnika inqilobi", "ilm va texnikadagi ulkan yutuqlar davri"),
    ]),
]

CHAPTERS = [(CH11, CH11_TOPICS), (CH12, CH12_TOPICS), (CH13, CH13_TOPICS)]
