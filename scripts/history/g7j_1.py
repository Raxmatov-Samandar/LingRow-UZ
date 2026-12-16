"""7-sinf «Jahon tarixi» (2022) — 1, 2–3-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan."""
from helpers import mcq, tf, topic

CHAPTER = "I bob. O'rta asrlarda Yevropa xalqlari (V–XIII asrlar)"

TEXT = {
    1: [
        "## German qabilalari",
        "Milodiy IV–VI asrlarda Rim imperiyasining shimolida yashagan german qabilalarining ko'chishi Yevropa tarixidagi eng muhim voqealardan biri bo'ldi. Ular haqidagi ilk yozma ma'lumotlar Yuliy Sezarning \"Galliya urushi haqida xotiralar\" va Rim tarixchisi Korneliy Tatsitning \"Germaniya\" asarlarida uchraydi. Germanlar Yevropaning shimolida, Reyn va Elba daryolari oralig'ida yashagan. Ular baland bo'yli, ko'k ko'zli, qizg'ish sochli, jangovar va uddaburon odamlar sifatida tasvirlangan.",
        "## Xo'jalik va turmush",
        "Germanlarning zich qurilgan qishloqlari bo'lmagan: har bir oila o'tloq va to'qaylar bilan o'ralgan alohida xo'jalikda dehqonchilik va chorvachilik qilgan. Yer urug' jamoasiga tegishli bo'lib, jamoalar birgalikda o'rmon kesib, yangi yerlar ochgan. Dastlab yer yog'och so'qa bilan haydalgan va o'g'itlanmagan; keyinroq almashlab ekish va temir plugga o'tilishi hosilni oshirgan. Ular nondan ko'ra sut, pishloq va go'shtni ko'proq iste'mol qilgan, hayvon terisidan kiyim kiyib, qilich, qalqon, bolta va nayza bilan qurollangan. Kulolchilik, to'quvchilik, zargarlik, teri va yog'ochga ishlov berish rivojlangan, temir, oltin, kumush, mis va qo'rg'oshin qazib olingan. Rimga qullar, chorva, teri va qahrabo sotib, evaziga sopol, shisha, bronza idishlar, taqinchoqlar, qurol va qimmatbaho matolar olingan.",
        "## Boshqaruv va din",
        "Davlat paydo bo'lgunga qadar germanlar urug'chilik bosqichida yashagan. Qabilani xalq yig'inida saylangan konunglar — zodagonlar boshqargan; ular buyruqdan ko'ra shaxsiy namuna va ishontirish bilan ish ko'rgan. Oliy hokimiyat qabilaning barcha qurollangan erkin erkaklari qatnashadigan xalq majlisida bo'lib, u boshliq saylash, nizolarni hal qilish, urush va tinchlik, ko'chish masalalarini hal qilgan. IV–V asrlarda mulkiy tabaqalanish va urushlar ko'payishi bilan harbiy bo'linmalar — drujinalar va ularning sarkardalari nufuzi oshdi, alemann, got va franklarning yirik qabila ittifoqlari shakllandi. Germanlar osmon, momaqaldiroq, shamol va yerni ilohiylashtirgan, ularda dabdabali ibodatxonalar bo'lmagan; keyinchalik targ'ibot orqali xristianlik tarqaldi.",
        "## Rim imperiyasining inqirozi",
        "IV asrdan Rim imperiyasi qudratini yo'qota boshladi. Asosiy sabab qullar mehnatining unumsizligi edi: qullar ishlab chiqarish o'sishidan manfaatdor emasdi, istilolar to'xtagach qullar soni ham kamaydi. Qo'shin va amaldorlarni ta'minlash uchun soliqlar yildan yilga oshib, shaharliklar va dehqonlar noroziligini kuchaytirdi. 395-yilda imperiya G'arbiy va Sharqiy qismlarga bo'lindi.",
        "## Germanlarning bosqinlari",
        "Zaiflashgan G'arbiy imperiyaga vandallar, vestgotlar, ostgotlar, angllar, sakslar, franklar hujum qila boshladi. Xalqlarning buyuk ko'chishini sharqdan kelgan xunnlar tezlashtirdi. Xunnlardan qochib imperiya hududiga o'tgan vestgotlar Rim qo'shinini tor-mor qildi va 410-yilda Alarix boshchiligida Rimni egallab, uch kun taladi. Keyin ular janubiy Galliyaga chekinib, 418-yilda ilk varvar qirolligi — Vestgot qirolligini tuzdi. Vandal va alanlar Shimoliy Afrikada, ostgotlar Italiyada, franklar Galliyada, anglosakslar Britaniyada o'z davlatlarini barpo etdi. Ostgotlar qiroli Teodorix poytaxti Ravenna bo'lgan qirollik tuzib, antik madaniyatni saqlashga intilgan, uning vaziri faylasuf Boetsiy edi; VI asr o'rtasida bu qirollik quladi, Shimoliy Italiyada esa langobardlar qirolligi paydo bo'ldi.",
        "476-yilda sarkarda Odoakr so'nggi G'arbiy Rim imperatori Romul Avgustulni taxtdan ag'darib, imperatorlik nishonlarini Konstantinopolga jo'natdi. Bu sana Yevropada quldorlik jamiyatidan yer egaligi (feodal) munosabatlariga o'tishning boshlanishi hisoblanadi.",
    ],
    2: [
        "## Franklar qirolligining tashkil topishi",
        "German qabilalari tuzgan davlatlar orasida eng mustahkam va uzoq yashagani Franklar qirolligi bo'ldi. Franklar dastlab Reynning quyi oqimida yashagan, V asr o'rtasidan Sena va Luara havzalariga tahdid sola boshlagan. Davlat asoschisi Meroveylar urug'idan chiqqan Sali franklari yo'lboshchisi Xlodvig edi. Uning qo'shini 486-yilda Suasson yaqinida Rim qo'shinini yengdi, so'ng vestgotlarni bo'ysundirib, Janubiy Galliyani ham egalladi. Xlodvig Merovinglar sulolasiga asos solib, xalq yig'inlarini chaqirmay qo'ydi, viloyatlarni graflarga boshqartirdi. Uning buyrug'i bilan eski odat-qonunlar lotin tilida \"Sali haqiqati\" nomi bilan yozib olindi: yer faqat erkaklar orqali meros qolgan, jarimalar esa aybdorning ijtimoiy holatiga qarab turlicha bo'lgan.",
        "Franklar mahalliy rim-gall zodagonlarining yerlariga tegmadi, ular asta-sekin frank zodagonlari bilan qo'shilib ketdi. Aholi aralash lotin-german tilida so'zlashgan, bu til keyinchalik fransuz tilining asosiga aylandi, yozuvda esa faqat lotin tili ishlatilgan.",
        "## Xristianlikning qabul qilinishi",
        "Xlodvig cherkovning nufuzi va \"har qanday hokimiyat xudodan\" degan aqidasi o'ziga foydali ekanini angladi va 496-yilda Rim cherkovi tartibida xristianlikni qabul qildi; uning ortidan drujina va oddiy franklar ham shu dinga o'tdi. Bu qirol hokimiyati bilan Rim papasi boshchiligidagi g'arbiy cherkov ittifoqini mustahkamladi, franklar va rim-gallarni bir xalqqa aylantira boshladi. Ammo Xlodvig yerlarini o'g'illariga bo'lib bergani keyinchalik davlatni parchaladi. X asrdan mamlakat poytaxt Parij atrofidagi Il-de-Frans viloyati nomidan Fransiya deb atala boshladi; bizda uni Farangiston, aholisini faranglar deyishgan.",
        "## Karl Martell va benefitsiy islohoti",
        "Karl Martell davrida ichki nizolarga barham berildi. Pireneydan bostirib kirgan arablar 732-yilgi yetti kunlik Puate jangida to'xtatildi va shu g'alaba uchun Karlga \"Martell\" (Bolg'a) laqabi berildi. Kuchli otliq qo'shin tuzish uchun u jangchilarga harbiy xizmat sharti bilan yer — benefitsiy (\"ehson\") ulashdi. Benefitsiy merosiy emasdi: xizmat to'xtasa, yer qaytarib olingan. X asrga kelib u merosiy yer-mulk — feodga aylandi, feod egalari feodallar deb atala boshlandi va ritsarlik asoslari yaratildi.",
        "## Pipin Pakana va Karolinglar",
        "Karl Martellning o'g'li Pipin Pakana cherkov bilan yaqinlashdi va papa qo'llab-quvvatlashi bilan so'nggi Meroving qirolini taxtdan tushirdi. 751-yilda Suassonda zodagonlar yig'ilishida u qirol deb e'lon qilindi va Karolinglar sulolasi (751–987) boshlandi. Langobardlar Rimni qamal qilganda Pipin papaga yordam berib, markaziy Italiyani unga topshirdi — 756-yilda papaning dunyoviy davlati (hozirgi Vatikan) vujudga keldi.",
        "## Buyuk Karl va imperiya",
        "Pipinning o'g'li Buyuk Karl 768–814-yillarda, 46 yil hukmronlik qilib, 53 ta harbiy yurish o'tkazdi. U langobardlarni yengib, Italiyaning katta qismini egalladi, arab Ispaniyasida Ispan markasini tuzdi, sakslar bilan 772–804-yillarda og'ir urush olib bordi. Uning lotincha ismi Karolusdan Yevropada \"korol\" (qirol) so'zi kelib chiqqan. 800-yilda Rim zodagonlari isyonidan qochgan papa Lev III ga yordam bergani uchun papa o'sha yil dekabrida avliyo Pyotr ibodatxonasida Karlga imperatorlik tojini kiygizdi. Markazi Axen bo'lgan \"Yangi Rim imperiyasi\" tuzildi. Yirik qabilalarni gersoglar, kichik hududlarni graflar, chegara viloyatlari — markalarni markgraflar boshqargan, joylarni \"hukmdor vakillari\" nazorat qilgan. Yilnomalarga ko'ra, xalifa Horun ar-Rashid ham Karlga elchi va sovg'alar yuborgan.",
        "## Imperiyaning parchalanishi va Kapetinglar",
        "Turli xalqlardan istilo yo'li bilan tuzilgan imperiya uzoq yashamadi. 843-yilgi Verden shartnomasi bo'yicha Karlning nabiralari uni uchga bo'ldi va shu asosda Fransiya, Germaniya va Italiya shakllandi. G'arbiy Frank qirolligi Fransiya (\"franklar mamlakati\") deb atala boshladi. 987-yilda so'nggi Karoling Lyudovik V vafot etgach, zodagonlar va ruhoniylar graf Gugo Kapetni qirol qilib, Kapetinglar sulolasiga asos soldi. Dastlab qirol faqat Parij va Orleanni o'z ichiga olgan domenida hukmron bo'lib, mamlakat Normandiya, Akvitaniya, Burgundiya gersogliklari, Tuluza, Shampan, Flandriya grafliklariga bo'linib ketgan edi. XII asrdan shaharliklar yordamiga tayangan Kapetinglar mamlakatni birlashtira boshladi: Lyudovik VI baronlar qal'alarini bo'ysundirdi, Lyudovik VII Akvitaniya merosxo'ri Eleonoraga uylanib domenini kengaytirdi, XIII asr boshida esa Filipp II deyarli butun Fransiyada hukmronlik o'rnatdi.",
    ],
}

TOPICS = [
    topic(1, "German qabilalari va Rim imperiyasi", TEXT[1], [
        tf("German qabilalari haqidagi ilk yozma ma'lumotlar Yuliy Sezar va Korneliy Tatsit asarlarida uchraydi.", "T", "\"Galliya urushi haqida xotiralar\" va \"Germaniya\" asarlarida."),
        tf("Germanlar zich qurilgan katta qishloqlarda yashagan.", "F", "Har bir oila alohida, o'tloq va to'qaylar bilan o'ralgan xo'jalikda yashagan."),
        tf("Germanlarda oliy hokimiyat xalq majlisiga tegishli bo'lgan.", "T", "Unda barcha qurollangan erkin erkaklar qatnashgan."),
        tf("Germanlar Rimga oltin va kumush taqinchoqlar sotgan.", "F", "Aksincha, taqinchoqlarni Rimdan olgan; o'zlari qullar, chorva, teri va qahrabo sotgan."),
        mcq("Rim imperiyasi qaysi yilda G'arbiy va Sharqiy qismlarga bo'lindi?", ["395-yil", "410-yil", "476-yil", "418-yil"], "395-yilda."),
        mcq("410-yilda Rimni egallagan vestgotlar sarkardasi kim?", ["Alarix", "Odoakr", "Teodorix", "Xlodvig"], "Alarix boshchiligidagi vestgotlar Rimni uch kun talagan."),
        mcq("Ilk varvar qirolligi qaysi?", ["Vestgot qirolligi", "Ostgot qirolligi", "Franklar qirolligi", "Langobard qirolligi"], "418-yilda janubi-g'arbiy Galliyada tuzilgan."),
        mcq("476-yilda so'nggi G'arbiy Rim imperatori Romul Avgustulni kim taxtdan ag'dardi?", ["Odoakr", "Alarix", "Boetsiy", "Teodorix"], "Sarkarda Odoakr."),
    ], terms=[
        ("Konung", "qabila boshlig'i, zodagonlarning oliy vakili"),
        ("Drujina", "sarkarda atrofidagi harbiy bo'linma"),
        ("Xalq majlisi", "qurollangan erkin erkaklar yig'ini — oliy hokimiyat"),
        ("Varvar qirolligi", "Rim hududida germanlar tuzgan davlat"),
    ], dates=[
        ("IV–VI asrlar", "Xalqlarning buyuk ko'chishi"),
        ("395-yil", "Rim imperiyasi ikkiga bo'lindi"),
        ("410-yil", "Vestgotlar Rimni egalladi"),
        ("418-yil", "Vestgot qirolligi tuzildi"),
        ("476-yil", "G'arbiy Rim imperiyasi quladi"),
    ], people=[
        ("Korneliy Tatsit", "Rim tarixchisi, \"Germaniya\" asari muallifi"),
        ("Alarix", "vestgotlar sarkardasi, Rimni egallagan"),
        ("Teodorix", "ostgotlar qiroli, poytaxti Ravenna"),
        ("Odoakr", "so'nggi Rim imperatorini ag'dargan sarkarda"),
    ]),

    topic(2, "Franklar davlati: qirollikdan imperiya sari", TEXT[2], [
        tf("Franklar qirolligining asoschisi Xlodvig bo'lgan.", "T", "Meroveylar urug'idan chiqqan Sali franklari yo'lboshchisi."),
        tf("\"Sali haqiqati\" frank tilida yozilgan.", "F", "U lotin tilida bitilgan; yozuvda faqat lotin tili ishlatilgan."),
        tf("Benefitsiy dastlab merosiy yer bo'lgan.", "F", "Dastlab xizmat muddatiga berilgan, X asrda merosiy feodga aylangan."),
        tf("Buyuk Karl Sharqiy Rim imperiyasidan tojni tortib olgan.", "N", "Matnda bunday gap yo'q: tojni unga 800-yilda papa Lev III kiygizgan."),
        mcq("Xlodvig xristianlikni qaysi yilda qabul qildi?", ["496-yil", "486-yil", "751-yil", "800-yil"], "496-yilda Rim cherkovi tartibida."),
        mcq("Karl Martell arablarni qaysi jangda to'xtatdi?", ["Puate jangi (732)", "Suasson jangi (486)", "Ronseval jangi (778)", "Verden jangi (843)"], "732-yilgi yetti kunlik Puate jangi."),
        mcq("Buyuk Karl qaysi yili imperator deb toj kiydi?", ["800-yil", "768-yil", "814-yil", "843-yil"], "800-yil dekabrida Rimda."),
        mcq("843-yilgi Verden shartnomasining natijasi nima bo'ldi?", ["Imperiya uchga bo'lindi", "Karolinglar sulolasi boshlandi", "Papa davlati tuzildi", "Kapetinglar taxtga chiqdi"], "Shu asosda Fransiya, Germaniya va Italiya shakllandi."),
    ], terms=[
        ("Benefitsiy", "harbiy xizmat sharti bilan muddatli beriladigan yer"),
        ("Feod", "majburiyat evaziga berilgan merosiy yer-mulk"),
        ("Gersog", "yirik qabila boshlig'i, keyin oliy zodagonlik unvoni"),
        ("Graf", "qirol tayinlagan amaldor"),
        ("Marka", "chegara viloyati; uni markgraf boshqargan"),
        ("Domen", "qirolning shaxsiy yer-mulki"),
    ], dates=[
        ("486-yil", "Suasson yaqinida franklar Rim qo'shinini yengdi"),
        ("496-yil", "Xlodvig xristianlikni qabul qildi"),
        ("732-yil", "Puate jangi"),
        ("751-yil", "Pipin Pakana qirol — Karolinglar sulolasi"),
        ("756-yil", "Papa davlati tuzildi"),
        ("800-yil", "Buyuk Karl imperator"),
        ("843-yil", "Verden shartnomasi"),
        ("987-yil", "Kapetinglar sulolasi boshlandi"),
    ], people=[
        ("Xlodvig", "Franklar qirolligi va Merovinglar sulolasi asoschisi"),
        ("Karl Martell", "Puate jangi g'olibi, benefitsiy islohoti muallifi"),
        ("Pipin Pakana", "Karolinglar sulolasining asoschisi"),
        ("Buyuk Karl", "768–814-yillarda hukmdor, 800-yildan imperator"),
        ("Gugo Kapet", "Kapetinglar sulolasi asoschisi"),
    ]),
]
