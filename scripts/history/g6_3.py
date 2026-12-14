"""6-sinf «Qadimgi dunyo tarixi» — II bo'lim, Mesopotamiya va Old Osiyo (11–14-§). Matn o'z so'zlarimiz bilan."""
from helpers import mcq, tf, topic

CHAPTER = "II bo'lim. Qadimgi Sharq va O'rta Osiyo"

TEXT = {
    11: [
        "## Tabiiy sharoiti va aholisi",
        "Dajla va Frot daryolari oralig'idagi vodiyni yunonlar Mesopotamiya — \"ikki daryo oralig'i\" deb atagan. Uning tabiiy sharoiti Misrnikiga o'xshaydi: daryo toshqinlari va ishlov berishga qulay serunum yerlar; qishda surunkali yomg'irlar yog'ib, daryolar toshgan. Mil. avv. 4-mingyillikda janubiy Mesopotamiyada shumerlarning manzilgoh va shaharlari paydo bo'ldi, ular bu yurtni Shumer deb atadi. Shimoliy qism — Akkadda akkadlar yashagan.",
        "## Mesopotamiya aholisining mashg'ulotlari",
        "Asosiy mashg'ulot dehqonchilik edi: har yilgi toshqin dalalarga unumdor loyqa olib kelgan. Mesopotamiyada yog'och va metall yo'q edi, lekin don va chorva mo'l bo'lgan. Shuning uchun aholi savdo bilan ham shug'ullanib, Kavkazorti va Erondan donga ayirboshlab oltin, mis, kumush, qalay va noyob toshlar keltirgan. Metall buyumlar, zeb-ziynat, qurol va kulolchilik mahsulotlari qadrlangan. Savdoda kumush quymalari ishlatilgan; og'irlik o'lchovi \"mino\" 550 gramm kumushga teng bo'lgan.",
        "Shumerlar jahondagi eng qadimgi yozuvlardan biri — mixxatni ixtiro qilgan: uchi o'tkir tayoqcha bilan nam loy taxtachalarga yozishgan. Ular bilimdon quruvchi va hunarmandlar ham edi.",
        "## Mesopotamiyadagi qadimiy shahar-davlatlar",
        "Mil. avv. 4-mingyillik oxirida Uruk, Umma, Lagash, Ur kabi shaharlar paydo bo'ldi. Ular shahar va unga tutash dehqonchilik yerlaridan iborat shahar-davlatlar edi. Har bir shaharda oliy ma'bud nomidan kohinlar hukmronlik qilgan, ibodatxona hokimiyat markazi bo'lgan. Ibodatxonalar — zikkuratlar xom g'ishtdan terilgan zinapoyali ulkan inshootlar edi. Quyosh ma'budi Shamash oliy hakam sifatida alohida e'zozlangan; Oy ma'budi Sin, suv ma'budi Ea va hosildorlik, sevgi, urush va g'alaba ma'budasi Ishtarga ham sig'inishgan.",
        "Katta yerlar hukmdor va kohinlar qo'lida bo'lib, ularda qullar va yollanma ishchilar ishlagan; shahar atrofidagi aholining kichik yer ulushlari bo'lgan. Shaharlar mudofaa devori bilan o'ralgan, bosh darvozadan boshlangan ko'chalar markaziy maydon, ibodatxona va saroyga olib borgan. Urush vaqtida aholi sardor saylagan; vaqt o'tib sardorlar doimiy hukmdor — podshoga aylanib, aslzodalar, kohinlar va qo'shinga tayangan holda amaldorlar orqali boshqargan.",
        "## Gilgamish haqidagi rivoyat",
        "Mesopotamiya rivoyatlarining sevimli qahramoni — Uruk podshosi Gilgamish. Afsonaga ko'ra, bobosi taxtdan ayrilishdan qo'rqib, chaqaloqni jarga tashlatadi, uni burgut ilib olib bog'bonga eltadi. Voyaga yetgan Gilgamish Urukni boshqaradi, pahlavon Enkidu bilan do'stlashib, yovuz maxluqlarga qarshi kurashadi. Enkidu o'lgach, Gilgamish boqiy hayot beradigan sehrli giyohni dengiz tubidan topadi, lekin qaytishda cho'milayotganda uni ilon o'g'irlab ketadi. Oxirida u insonni ezgu ishlari va himoya qilgan shahri boqiy qilishini tushunadi.",
        "## Akkadning yuksalishi",
        "Shahar-davlatlar o'zaro tinimsiz urushgan. Mil. avv. 3-mingyillikning ikkinchi yarmida Akkad podshosi Sargon I Akkad va Shumer shaharlarini o'z hokimiyati ostida birlashtirdi. U savdoni rivojlantirish uchun barcha shaharlarga yagona uzunlik, maydon va og'irlik o'lchovlarini joriy etdi va jahon tarixida birinchi bo'lib 5400 jangchidan iborat muntazam qo'shin tuzdi. Ko'p yerlarni bosib olgan Sargon I o'zini \"to'rt iqlim mamlakati podshosi\" deb e'lon qildi. Uning vorislari qo'zg'olonlarni bostirishga majbur bo'ldi, Shumer-Akkad davlati esa ko'chmanchilar zarbasidan parchalandi.",
    ],
    12: [
        "## Bobil – \"xudolar darvozasi\"",
        "Mil. avv. 2-mingyillikda Bobil podsholigi janubiy Mesopotamiyadagi eng qudratli davlatga aylandi. Bobil Dajla va Frot o'zanlari bir-biriga yaqinlashgan qulay joyda bo'lib, kemalarda kelgan savdogarlar unda to'xtab o'tgan. \"Bobil\" so'zi \"xudolar darvozasi\" degan ma'noni bildiradi. Shaharda ajoyib saroy va ibodatxonalar bo'lgan, bosh ko'cha g'alaba ma'budasi Ishtar darvozasidan boshlangan. Dehqonchilik, hunarmandchilik va savdo rivojlangan, lekin o'zaro urushlar xalaqit bergan. Mil. avv. XVIII asrda podsho Xammurapi butun Mesopotamiyani yagona davlatga birlashtirdi va Bobil eng qudratli davlatga aylandi.",
        "## Xammurapi qonunlari",
        "Xammurapi tarixda qonunlar tuzgan hukmdor sifatida qoldi. Uning qonunlari avvalgilaridan ustun turgan va boy-kambag'al hamma uchun bir xil bo'lgan. Qonun matnlari barcha shaharlarda o'rnatilgan tosh ustunlarga yozib qo'yilgan. Ular juda qattiq edi: jarrohlikdan keyin bemor o'lsa, tabibning qo'li kesilgan; uy qulab odamni bosib qolsa, quruvchi qatl etilgan; yong'in paytida o'g'rilik qilgan olovga tashlangan, qulfbuzar o'g'ri esa jinoyat joyida o'ldirilib, o'sha yerga ko'milgan. Qonunlar ma'budlar irodasi deb talqin qilingani uchun so'zsiz bajarilishi talab etilgan. Natijada talonchilik va o'g'rilik deyarli bo'lmagan, bu jamiyat rivojiga yordam bergan.",
        "## Yangi Bobil podsholigi",
        "Mil. avv. VII asrda Yangi Bobil podsholigi vujudga keldi va Navuxodonosor II davrida eng yuksak cho'qqiga chiqdi. U Misrni o'z davlatiga qo'shib oldi, Iyerusalimni (Quddusni) vayron qildi va Bobilni mustahkam qal'aga aylantirdi. Uning farmoni bilan uy va devorlar pishgan g'ishtdan qurildi. Bobilning sakkiz darvozasi bo'lib, har biri bosh ma'budlardan birining nomi bilan atalgan; eng chiroylisi — afsonaviy hayvonlar tasvirlangan naqshinkor taxtachalar bilan bezatilgan Ishtar darvozasi. Mil. avv. 539-yilda forslar Bobilni zabt etib, uni Fors davlatiga qo'shib oldi.",
        "## Bobil madaniyati",
        "Shumer va Akkad Bobil madaniyatining eng qadimgi o'choqlari edi. Shumer mixxati dastlab \"suv\", \"quyosh\" kabi alohida so'zlarni bildiruvchi rasmlardan iborat bo'lgan. Saroy va ibodatxonalarda zodagon va boy oilalar farzandlari o'qiydigan maktablar bo'lgan. O'quvchilar nam loy taxtachalarga suyak yoki yog'och tayoqcha bilan yozgan; taxtachalar oftobda quritilib, xumdonda pishirilgan. Bu ilk kitoblarga afsonalar, o'simlik, qush, hayvon, mamlakat va shahar nomlari ro'yxatlari yozilgan.",
        "Shumerlar sanoq tizimi, quyosh va oy taqvimlarini yaratgan: quyosh yili 365 kun, oy yili 354 kun deb belgilangan. Kohin-munajjimlar astronomiyani bilgan, eng qadimgi rasadxonalar zikkuratlar tepasidagi maydonchalarda bo'lgan. Mesopotamiyada dori tayyorlash qo'llanmasi tuzilgan, geografik bilimlar dengizda suzishga imkon bergan, olam yaratilishi haqidagi eng qadimgi afsonalardan biri ham shu yerda paydo bo'lgan.",
    ],
    13: [
        "## Ossuriya podsholigi",
        "Mil. avv. 2-mingyillikda Old Osiyoda Ossuriya podsholigi vujudga keldi. Ossuriyaliklar dastlab Dajla va Frotning yuqori oqimidagi (hozirgi Iroq) kichik hududni egallagan; poytaxt avval Ashshur, keyin Nineviya shahri bo'lgan. Aholi dehqonchilik va savdo bilan shug'ullangan, lekin ossuriyaliklar jangari xalq edi: qudratli qo'shin har yili yangi yerlarni bosib olishga otlangan, bo'ysundirilgan xalqlar katta o'lpon to'lagan.",
        "Poytaxtda ulug'vor saroy va ibodatxonalar qurilgan. Ashshurbanipal hukmronligi yillarida Nineviyada sopol taxtachalardan iborat yirik kutubxona to'plangan. Asta-sekin Ossuriya zaiflashdi va mil. avv. 605-yilda uning qo'shinlari Midiya va Bobil tomonidan tor-mor etilgach, davlat barham topdi.",
        "## Urartu podsholigi",
        "Urartu Kavkazortida — hozirgi Turkiyaning sharqi va Armaniston hududida joylashgan, aholisi urartlar deb atalgan. Ossuriya hujumlaridan himoyalanish zarurati davlatning tashkil topishini tezlashtirgan. Mil. avv. IX–VIII asr boshlarida Urartu gullab-yashnadi, poytaxti Tushpa shahri bo'ldi. Urartlar bir necha marta ossuriyaliklarni yenggan, lekin keyin Ossuriya qo'shini ularni tor-mor qildi. Keyinroq Teyshebaini qal'asini ko'chmanchi skif qabilalari egallab vayron qildi, Urartuni esa Midiya bosib oldi.",
        "## Finikiya",
        "Finikiya O'rta Yer dengizining sharqiy qirg'og'ida — hozirgi Livan va Suriyaning bir qismida joylashgan. Finikiyaliklarning asosiy mashg'uloti savdo bo'lib, ular qo'shnilarga yog'och, metall va gazlama sotgan. Sohilda Tir, Sidon, Ugarit kabi yirik dengiz bo'yi shaharlari vujudga kelgan. Mil. avv. X asrda Finikiyada 22 ta undosh harfdan iborat alifbo yaratildi; yunonlar uni o'zlashtirib, unli harflarni qo'shgan.",
        "## Falastin",
        "Mil. avv. XI asrda Falastinda Isroil podsholigi vujudga keldi, keyin u Yahudiy podsholigi bilan birlashdi. Yahudiy podsholigini Bobil bosib oldi. Qadimgi yahudiylarning afsonalari diniy kitoblarga yozilib, Bibliyaga jamlangan; bu so'z yunonchada \"kitob\" degani. Bibliyada olamning, ilk odamlar Odam Ato va Momo Havoning yaratilishi, yer yuzini to'fon bosishi haqidagi rivoyatlar bor.",
    ],
    14: [
        "## Qadimgi Eron aholisi va davlatlari",
        "Hozirgi Eron hududida qadimda kassiylar, elamiylar kabi qabilalar yashagan, keyin bu yerga midiyaliklar va forslar ko'chib kelgan. Tog'oldi vodiylarida dehqonchilik, dashtlarda chorvachilik qilingan. Eronning janubi-g'arbida, Mesopotamiya bilan chegarada poytaxti Suza bo'lgan Elam davlati vujudga keldi; Elamda jahondagi eng qadimgi yozuvlardan biri yaratilgan. Kaspiy dengizidan janubi-g'arbda Midiya joylashgan: mil. avv. VII asrda podsho Kiaksar davrida u qudratli davlatga aylanib, Bobil bilan ittifoqda Ossuriyani bosib oldi. Fors ko'rfaziga tutash Fors viloyatida ham davlat paydo bo'ldi.",
        "## Kir II – fors hukmdori",
        "Mil. avv. 558-yilda Ahamoniylar sulolasidan bo'lgan Kir II barcha forslarni birlashtirdi. Midiyani bo'ysundirgach, katta qo'shin tuzib, Armaniston va Bobilni zabt etdi; forslar O'rta Yer dengiziga chiqib, Falastin va Finikiyani ham bo'ysundirdi. Uning istilochilik siyosatini vorislari Kambiz II va Doro I davom ettirdi: Kambiz II Misrni bosib olib, davlat hududini juda kengaytirdi. Ahamoniylar davlati jahondagi eng yirik davlatlardan biriga aylandi.",
        "## Doro I islohotlari",
        "Mil. avv. 522-yilda taxtga chiqqan Doro I bosib olingan mamlakatlardagi qo'zg'olonlarni bostirdi, Qora dengiz bo'yidagi skiflarga yurish qildi. Uning Kichik Osiyodagi yunon koloniyalari va Frakiyani bosib olishi yunon-fors urushlariga sabab bo'ldi. Doro I davrida davlat Hindiston shimolidan O'rta Yer dengizigacha cho'zildi. U butun mamlakat uchun \"darik\" deb atalgan yagona oltin tangani joriy etdi, Persepoldan O'rta Yer dengizigacha \"shoh yo'li\" deb ataluvchi savdo yo'lini qurdirdi, qo'shinni qayta tuzdi va saltanatni satrapiyalar — harbiy-ma'muriy o'lkalarga bo'ldi.",
        "## Qadimgi forslar madaniyati",
        "Suza, Ekbatana va boshqa shaharlar muhim savdo markazlari edi. Persepolda Doro I va Kserks saroyining qoldiqlari, jumladan, yuz ustunli zal saqlanib qolgan. Saroy afsonaviy qushlar tasviri bilan bezatilgan, devorlardagi bo'rtma naqshlarda Fors shohlariga o'lpon keltirayotgan ko'plab xalqlar tasvirlangan. Forslar mixxatdan foydalangan; shohlar bitiklari Behistun va Naqshi Rustam qoyalariga, Persepol saroyi devorlariga o'yilgan va yurishlar, qo'zg'olonlar, davlat voqealari haqida ma'lumot beradi. Mil. avv. 330-yilda Makedoniyalik Aleksandr Fors davlatini bosib oldi.",
    ],
}

TOPICS = [
    topic(11, "Mesopotamiya sivilizatsiyalari", TEXT[11], [
        tf("\"Mesopotamiya\" so'zi \"ikki daryo oralig'i\" degan ma'noni bildiradi.", "T", "Dajla va Frot oralig'idagi vodiy."),
        tf("Mesopotamiyada yog'och va metall mo'l bo'lgan.", "F", "Yog'och va metall yo'q edi, shuning uchun ular savdo orqali olingan."),
        tf("Sargon I jahon tarixida birinchi bo'lib muntazam qo'shin tuzgan.", "T", "Qo'shin 5400 jangchidan iborat bo'lgan."),
        tf("Gilgamish Ur shahrida tug'ilgan.", "N", "Gilgamish Uruk podshosi bo'lgan; tug'ilgan shahri aytilmagan."),
        mcq("Mesopotamiyadagi zinapoyali ibodatxonalar qanday ataladi?", ["Zikkurat", "Piramida", "Sfinks", "Sarkofag"], "Zikkuratlar xom g'ishtdan qurilgan."),
        mcq("Shumerlar qanday yozuvni ixtiro qilgan?", ["Mixxat", "Iyeroglif", "Lotin alifbosi", "Finikiya alifbosi"], "Shumerlar loy taxtachalarga mixxatda yozgan."),
        mcq("Shumerlar oliy hakam deb bilgan Quyosh ma'budi kim?", ["Shamash", "Sin", "Ea", "Ishtar"], "Shamash — Quyosh ma'budi, oliy hakam."),
        mcq("Mesopotamiyadagi og'irlik o'lchovi \"mino\" nechaga teng bo'lgan?", ["550 g kumush", "52,5 g oltin", "1 kg mis", "100 g kumush"], "Mino — 550 gramm kumush."),
    ], terms=[
        ("Mesopotamiya", "\"ikki daryo oralig'i\" — Dajla va Frot vodiysi"),
        ("Mixxat", "loy taxtachaga tayoqcha bilan yozilgan shumer yozuvi"),
        ("Zikkurat", "Mesopotamiyadagi zinapoyali ibodatxona"),
        ("Shahar-davlat", "shahar va unga tutash yerlardan iborat davlat"),
    ], dates=[
        ("Mil. avv. 4-mingyillik", "shumerlar shaharlari vujudga keldi"),
        ("Mil. avv. 3-mingyillik 2-yarmi", "Sargon I Akkad va Shumerni birlashtirdi"),
    ], people=[
        ("Gilgamish", "Uruk podshosi, afsonalar qahramoni"),
        ("Sargon I", "Akkad podshosi, birinchi muntazam qo'shin tuzgan"),
    ]),

    topic(12, "Bobil podsholigi", TEXT[12], [
        tf("\"Bobil\" so'zi \"xudolar darvozasi\" degan ma'noni bildiradi.", "T", "Shunday."),
        tf("Xammurapi qonunlari faqat boylar uchun amal qilgan.", "F", "Qonunlar boy-kambag'al hamma uchun bir xil bo'lgan."),
        tf("Navuxodonosor II davrida Bobil sakkizta darvozaga ega bo'lgan.", "T", "Har biri bosh ma'budlardan biri nomi bilan atalgan."),
        tf("Xammurapi qonunlari 300 moddadan iborat bo'lgan.", "N", "Moddalar soni matnda aytilmagan."),
        mcq("Butun Mesopotamiyani mil. avv. XVIII asrda birlashtirgan Bobil podshosi kim?", ["Xammurapi", "Navuxodonosor II", "Sargon I", "Ashshurbanipal"], "Xammurapi."),
        mcq("Forslar Bobilni qachon zabt etgan?", ["Mil. avv. 539-yilda", "Mil. avv. 605-yilda", "Mil. avv. 525-yilda", "Mil. avv. 330-yilda"], "Mil. avv. 539-yilda."),
        mcq("Shumerlar oy yilini necha kun deb belgilagan?", ["354 kun", "365 kun", "360 kun", "300 kun"], "Quyosh yili 365, oy yili 354 kun."),
        mcq("Xammurapi qonunlariga ko'ra, uy qulab odamni bosib qolsa, quruvchi bilan nima qilingan?", ["Qatl etilgan", "Jarima to'lagan", "Qo'li kesilgan", "Shahardan haydalgan"], "Quruvchi qatl etilgan; qo'li kesish — tabibga jazo."),
    ], terms=[
        ("Bobil", "\"xudolar darvozasi\"; Mesopotamiyadagi qudratli davlat va shahar"),
        ("Qonun", "hamma bajarishi shart bo'lgan qoida"),
    ], dates=[
        ("Mil. avv. XVIII asr", "Xammurapi Mesopotamiyani birlashtirdi"),
        ("Mil. avv. VII asr", "Yangi Bobil podsholigi vujudga keldi"),
        ("Mil. avv. 539-yil", "forslar Bobilni zabt etdi"),
    ], people=[
        ("Xammurapi", "Bobil podshosi, mashhur qonunlar muallifi"),
        ("Navuxodonosor II", "Yangi Bobil podsholigini cho'qqiga olib chiqqan podsho"),
    ]),

    topic(13, "Old Osiyo davlatlari", TEXT[13], [
        tf("Ossuriya poytaxti avval Ashshur, keyin Nineviya bo'lgan.", "T", "Shunday."),
        tf("Finikiya alifbosi unli harflardan iborat bo'lgan.", "F", "Finikiya alifbosi 22 undosh harfdan iborat; unlilarni yunonlar qo'shgan."),
        tf("\"Bibliya\" so'zi yunonchada \"kitob\" degan ma'noni bildiradi.", "T", "Shunday."),
        tf("Urartu poytaxti Tushpada yirik kutubxona bo'lgan.", "N", "Yirik kutubxona Nineviyada bo'lgan; Tushpa kutubxonasi haqida gap yo'q."),
        mcq("Nineviyada sopol taxtachalardan iborat kutubxonani kim to'plagan?", ["Ashshurbanipal", "Xammurapi", "Sargon I", "Kiaksar"], "Ashshurbanipal davrida."),
        mcq("Ossuriya qo'shinlari mil. avv. 605-yilda kimlar tomonidan tor-mor etilgan?", ["Midiya va Bobil", "Misr va Finikiya", "Forslar va yunonlar", "Skiflar va urartlar"], "Midiya va Bobil."),
        mcq("Finikiya shaharlari qatoriga qaysi biri kirmaydi?", ["Nineviya", "Tir", "Sidon", "Ugarit"], "Nineviya — Ossuriya poytaxti."),
        mcq("Urartu davlati qayerda joylashgan?", ["Kavkazortida", "Nil vodiysida", "Hind vodiysida", "Bolqon yarimorolida"], "Hozirgi Turkiya sharqi va Armaniston hududida."),
    ], terms=[
        ("O'lpon", "bo'ysundirilgan xalq to'laydigan soliq"),
        ("Alifbo", "tovushlarni ifodalovchi harflar tizimi"),
        ("Bibliya", "\"kitob\"; qadimgi yahudiy diniy kitoblari to'plami"),
    ], dates=[
        ("Mil. avv. 2-mingyillik", "Ossuriya podsholigi vujudga keldi"),
        ("Mil. avv. 605-yil", "Ossuriya Midiya va Bobil tomonidan tor-mor etildi"),
        ("Mil. avv. X asr", "Finikiya alifbosi yaratildi"),
        ("Mil. avv. XI asr", "Falastinda Isroil podsholigi vujudga keldi"),
    ], people=[
        ("Ashshurbanipal", "Ossuriya podshosi, Nineviya kutubxonasi asoschisi"),
    ]),

    topic(14, "Ahamoniylar davlati", TEXT[14], [
        tf("Elam davlatining poytaxti Suza shahri bo'lgan.", "T", "Shunday."),
        tf("Kir II Misrni bosib olgan.", "F", "Misrni Kir II ning o'g'li Kambiz II bosib olgan."),
        tf("Doro I saltanatni satrapiyalarga bo'lgan.", "T", "Satrapiya — harbiy-ma'muriy o'lka."),
        tf("Darik tangasi kumushdan zarb qilingan.", "N", "Matnda darik oltin tanga deb aytilgan; kumush tanga haqida gap yo'q."),
        mcq("Kir II barcha forslarni qachon birlashtirgan?", ["Mil. avv. 558-yilda", "Mil. avv. 522-yilda", "Mil. avv. 330-yilda", "Mil. avv. 605-yilda"], "Mil. avv. 558-yilda."),
        mcq("Doro I joriy etgan yagona oltin tanga qanday ataladi?", ["Darik", "Mino", "Drahma", "Dinor"], "Darik."),
        mcq("Persepoldan O'rta Yer dengizigacha qurilgan savdo yo'li qanday atalgan?", ["Shoh yo'li", "Buyuk ipak yo'li", "Oltin yo'l", "Dengiz yo'li"], "\"Shoh yo'li\"."),
        mcq("Fors davlatini mil. avv. 330-yilda kim bosib olgan?", ["Makedoniyalik Aleksandr", "Kambiz II", "Kserks", "Navuxodonosor II"], "Makedoniyalik Aleksandr."),
    ], terms=[
        ("Satrapiya", "Ahamoniylar davlatidagi harbiy-ma'muriy o'lka"),
        ("Darik", "Doro I joriy etgan oltin tanga"),
        ("Sulola", "bir oiladan chiqqan hukmdorlar ketma-ketligi"),
    ], dates=[
        ("Mil. avv. 558-yil", "Kir II forslarni birlashtirdi"),
        ("Mil. avv. 522-yil", "Doro I taxtga chiqdi"),
        ("Mil. avv. 330-yil", "Aleksandr Fors davlatini bosib oldi"),
    ], people=[
        ("Kir II", "Ahamoniylar sulolasidan fors podshosi"),
        ("Doro I", "islohotlar o'tkazgan fors shohi"),
        ("Kiaksar", "Midiya podshosi"),
    ]),
]
