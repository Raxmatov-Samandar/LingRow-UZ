"""10-sinf «Jahon tarixi» (2022, Sh. Ergashev va b.) — 1–8-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Vilgelm I 1871-yilgacha Prussiya qiroli edi (darslikda «Prussiya imperatori»).
- Alyaska 1867-yilda sotib olingan (darslikda yili yo'q).
- Serbiya mustaqilligi 1878-yilgi Berlin kongressida tan olingan.
- Hindistondagi Musulmon ligasi 1906-yil dekabrda tuzilgan.
"""
from helpers import mcq, tf, topic

CHAPTER = "I bob. XIX asr oxiri – XX asr boshlarida Yevropa, Amerika, Osiyo va Afrika"

TEXT = {
    1: [
        "## Industrial sivilizatsiya",
        "Sanoat to'ntarishi Angliyada boshlandi, keyin Fransiya, AQSH, Germaniya va boshqa mamlakatlarga yoyildi. XIX asrda texnika taraqqiyoti va inson erkinligini qadrlaydigan industrial sivilizatsiya Yevropa va AQSHda qaror topdi.",
        "## Kashfiyotlar",
        "1870-yillarda telefon, elektr lampa va elektrdvigatel, keyinroq radio yaratildi. Ichki yonuv dvigateli avtomobil va samolyotga yo'l ochdi. Bessemer, Marten va Tomas usullari po'latni arzonlashtirdi, shuning uchun bu davr \"po'lat davri\" deb ataladi. Elektrotexnika va kimyo kabi yangi tarmoqlar paydo bo'ldi.",
        "## Yirik kapital",
        "Katta korxonalar uchun ko'p mablag' kerak edi, uni aksiyadorlik jamiyatlari to'pladi. Bank va sanoat kapitali qo'shilib, iqtisod va siyosatga ta'sir o'tkazadigan moliya oligarxiyasi shakllandi.",
        "## Jamiyat va davlat",
        "Mutlaq monarxiyalar o'rnini konstitutsiyaviy monarxiya va respublikalar egalladi. Huquqiy davlatda hokimiyat qonun chiqaruvchi, ijro va sud tarmoqlariga bo'linadi, fuqarolar qonun oldida teng bo'ladi. Siyosiy partiyalar tuzildi, ayollar tenglik uchun kurashdi, maktab va davlat dindan ajratila boshladi.",
        "## Boshqa tomoni",
        "Sanoat davlatlari xomashyo va bozor izlab, Osiyo, Afrika va Lotin Amerikasini ta'sir doiralariga bo'lib oldi. Bu xalqlar siyosiy va iqtisodiy qaramlikka tushdi. Shu tariqa dunyo boy sanoat markazi va qoloq chekkaga ajraldi.",
    ],
    2: [
        "## \"Jahon ustaxonasi\"",
        "XIX asr o'rtalarida Angliya sanoat va moliyada dunyoda birinchi edi. Mamlakat inqilobsiz, bosqichma-bosqich islohot yo'lini tanladi. Ishchilar kasaba uyushmalari orqali ish vaqtini qisqartirishga erishdi. Shu sababli uni \"jahon ustaxonasi\" deb atashardi.",
        "## Yetakchilikning yo'qolishi",
        "1870-yillardan AQSH va Germaniya Angliyani quvib o'ta boshladi. Ingliz zavodlarining uskunalari eskirgan, yosh sanoat davlatlari esa korxonalarini eng yangi texnika bilan qurgan edi. Shunga qaramay, London jahon moliya markazi bo'lib qoldi: banklar mablag'ini chet elga joylashtirib, katta foyda oldi. Bu kapital eksporti deyiladi.",
        "## Imperiya",
        "Birinchi jahon urushi arafasida mustamlakalarda 400 million kishi yashardi. 1899–1902-yillardagi ingliz-bur urushidan so'ng Janubiy Afrikadagi Transvaal va Oranj bo'ysundirildi. Kanada, Avstraliya va Yangi Zelandiya o'zini o'zi boshqaradigan dominion maqomini oldi.",
        "## Siyosiy hayot",
        "Saylov huquqi kengayib, jamoalar palatasining roli oshdi. 64 yil hukmronlik qilgan Viktoriya 1901-yilda vafot etdi. Eduard VII davrida Angliya yakkalanish siyosatidan voz kechib, Fransiya va Rossiya bilan yaqinlashdi. Bu yaqinlashuv keyinroq Antanta ittifoqiga asos bo'ldi.",
        "## Imperiya mafkurasi",
        "Yozuvchi Kipling \"Oq tanlilar yuki\" she'rida mustamlakachilikni \"madaniyat tarqatish\" deb oqladi. Aslida mustamlaka xalqlari yeridan ayrildi va og'ir soliq to'ladi.",
    ],
    3: [
        "## Fransiya-Prussiya urushi",
        "1870-yilda boshlangan urushda Fransiya tez yengildi, Napoleon III asir tushdi. 4-sentabrda Uchinchi respublika e'lon qilindi va u Ikkinchi jahon urushigacha yashadi.",
        "## Parij kommunasi",
        "1871-yil 18-martda ochlik va mag'lubiyatdan norozi parijliklar qo'zg'oldi. Kommuna doimiy armiyani bekor qildi, cherkovni davlatdan ajratdi, rahbarlarni saylash tartibini joriy etdi. 72 kundan keyin, 28-mayda u qonga botirildi, minglab odam qatl va surgun qilindi.",
        "## Fransiya iqtisodi",
        "Fransiya sanoatda AQSH va Germaniyadan orqada qoldi, ammo banklari juda boy edi. Ular chet davlatlarga qarz berib daromad oldi. Shuning uchun Fransiyani sudxo'r davlat deb ham atashardi.",
        "## Germaniyaning birlashishi",
        "1871-yil yanvarda Versal saroyida Prussiya qiroli Vilgelm I Germaniya imperatori deb e'lon qilindi. Bu kansler Otto fon Bismark siyosatining natijasi edi. Yagona pul, o'lchov va ichki bozor sanoatni tez o'stirdi: 1913-yilda Germaniya ishlab chiqarishda AQSHdan keyin ikkinchi o'ringa chiqdi. 1910-yilda aholining uchdan ikki qismi shaharlarda yashardi.",
        "## \"Yangi kurs\"",
        "Imperator Vilgelm II mustamlakalarni qayta bo'lishni talab qildi va armiya hamda flotni kuchaytirdi. Elzas va Lotaringiyani yo'qotgan Fransiya esa qasos olishni istardi. Bu ziddiyat Yevropani katta urushga yaqinlashtirdi.",
    ],
    4: [
        "## Bolqon",
        "Bolqon xalqlari uzoq vaqt Usmoniylar hukmronligida yashadi. Serbiya Rossiya ko'magi bilan 1878-yilda mustaqillikka erishdi. Serblar ham yashaydigan Bosniya va Gersegovinani 1908-yilda Avstriya-Vengriya qo'shib oldi. Bu Serbiya bilan munosabatni keskinlashtirdi.",
        "## Avstriya-Vengriya",
        "1867-yilda Avstriya va Vengriya hukmron doiralari kelishib, qo'shma imperiya tuzdi. Uni Gabsburglar sulolasi boshqarardi. Sanoat sust rivojlandi, aholining uchdan bir qismigina shaharda yashardi. Chex, slovak, xorvat va boshqa xalqlar milliy huquq uchun kurashdi. Ziddiyatlar imperiyani ichidan zaiflashtirdi.",
        "## Rossiya",
        "1861-yilda krepostnoylik bekor qilingach, yer, sud, maktab va harbiy sohada islohotlar o'tkazildi. 1890-yillarda Rossiya yirik beshta sanoat davlati qatoriga kirdi, ammo podsho hokimiyati cheklanmagan edi.",
        "## 1905–1907-yillar inqilobi",
        "Dehqonlar yersizligi, ishchilarning og'ir ahvoli va Yaponiya bilan urushdagi mag'lubiyat inqilobga olib keldi. Davlat Dumasi tuzildi, so'z va yig'ilish erkinligi e'lon qilindi, ish vaqti qisqardi. Lekin asosiy muammolar hal bo'lmadi va 1917-yilda yangi inqilob yuz berdi.",
        "## Madaniyat",
        "Tolstoy, Dostoyevskiy va Chexov asarlari, Chaykovskiy va Rimskiy-Korsakov musiqasi butun dunyoga tanildi. Olim Mendeleyev kimyoviy elementlarning davriy jadvalini yaratdi, Popov esa radioaloqa sohasida kashfiyot qildi.",
    ],
    5: [
        "## AQSHning yuksalishi",
        "1861–1865-yillardagi fuqarolar urushi qulchilikka barham berdi. Keyin g'arbiy yerlar o'zlashtirildi, temiryo'llar qurildi, Yevropa va Osiyodan millionlab muhojir keldi. 1894-yilda AQSH sanoat bo'yicha dunyoda birinchi o'ringa chiqdi.",
        "## Progressiv era",
        "1901-yilda prezident bo'lgan Teodor Ruzvelt yirik monopoliyalarni cheklash va islohotlar zarurligini aytdi. 1912-yilda saylangan Vudro Vilson \"Yangi erkinlik\" dasturini ilgari surdi. Shu davrda oziq-ovqat sifati nazorat qilindi, tabiatni muhofaza qilish uchun milliy bog'lar kengaytirildi.",
        "## Tashqi siyosat",
        "1889-yilda Vashingtonda Panamerika konferensiyasi o'tdi, AQSH butun qit'ada yetakchi bo'lishga intildi. 1898-yilda Ispaniyani yengib, Puerto-Riko, Guam va Filippinni oldi, Kubani nazoratiga o'tkazdi. Gavayi orollari ham qo'shib olindi.",
        "## Lotin Amerikasi",
        "Mintaqa iqtisodiga Angliya, Germaniya va AQSH sarmoyasi kirib keldi. Yirik plantatsiyalar saqlanib qoldi, Braziliyada qulchilik faqat 1888-yilda bekor qilindi. Ko'p davlatda hokimiyat harbiylar yordamida almashar, siyosiy barqarorlik yo'q edi. Eksport bir-ikki mahsulotga bog'liq edi.",
        "## Meksika inqilobi",
        "1910-yilda diktator Diasga qarshi qo'zg'olon boshlandi. Prezident bo'lgan Madero 1913-yilda o'ldirildi, general Uerta hokimiyatni oldi va fuqarolar urushi avj oldi. AQSH qo'shini ham aralashdi. 1917-yilda inqilob g'alaba qozonib, yangi konstitutsiya qabul qilindi.",
    ],
    6: [
        "## Yaponiya: Meydzi",
        "Yaponiya ikki asrdan ortiq chet elliklar uchun deyarli yopiq edi. 1868-yilda syogun hokimiyati ag'darilib, imperator Mutsuxito boshqaruvi tiklandi. Bu davr \"Meydzi\" — ma'rifatli boshqaruv deb ataladi. Feodal yerlar tugatildi, prefekturalar, zamonaviy armiya va maktab tashkil etildi, 1889-yilda konstitutsiya qabul qilindi. Yaponlar G'arb texnikasini o'z an'analari bilan uyg'unlashtirdi. Rossiya bilan 1904–1905-yillardagi urushda g'alaba qozonib, 1910-yilda Koreyani mustamlakaga aylantirdi.",
        "## Xitoy",
        "Afyun urushlaridagi mag'lubiyatdan so'ng hukumat \"o'zini o'zi kuchaytirish\" siyosatini boshladi, lekin chuqur islohot o'tkazmadi. Xitoy G'arb davlatlari va Yaponiyaning yarim mustamlakasi bo'lib qoldi. 1911–1912-yillardagi Sinxay inqilobi manjur Sin sulolasini ag'dardi, respublika e'lon qilindi. Uning yetakchisi Sun Yatsen Gomindan partiyasini tuzdi. Ammo mamlakat tez orada harbiy guruhlar o'rtasida bo'linib ketdi.",
        "## Hindiston",
        "Inglizlar temiryo'l va plantatsiyalarga sarmoya kiritib, katta foyda oldi, hunarmandlar esa xonavayron bo'ldi. Vivekananda milliy g'ururni uyg'otdi. 1885-yilda Hindiston milliy kongressi, 1906-yilda Musulmon ligasi tuzildi. Ular dastlab teng huquq, keyin esa mustaqillik talab qildi.",
        "## Madaniyat",
        "Rabindranat Tagor \"Gitanjali\" she'rlari uchun 1913-yilda Nobel mukofotini oldi. U osiyolik yozuvchilardan birinchi bo'lib shu mukofotga sazovor bo'ldi.",
    ],
    7: [
        "## Inqiroz sabablari",
        "Bir vaqtlar fan va madaniyatda yetakchi bo'lgan islom mamlakatlari XIX asrga kelib G'arbdan texnika va iqtisodda ortda qoldi. Jamiyatda ikki oqim kurashdi: biri eski tartibni saqlamoqchi, ikkinchisi islohot qilmoqchi edi.",
        "## Turkiya: Midhat konstitutsiyasi",
        "Usmoniylar imperiyasi chet el qarziga botdi. 1876-yilda bosh vazir Midhat posho tayyorlagan konstitutsiya qabul qilinib, parlament chaqirildi. Ammo Rossiya bilan urush paytida sulton Abdulhamid II parlamentni tarqatib, yakka o'zi boshqara boshladi.",
        "## Yosh turklar",
        "1908-yilda \"yosh turklar\" deb atalgan zobitlar qo'zg'olon ko'tarib, konstitutsiyani tikladi. 1913-yilda hokimiyat Anvar, Tal'at va Jamol posholar qo'liga o'tdi. Ular 1914-yilda Germaniya bilan ittifoq tuzdi, bu imperiyaning halokatini tezlashtirdi.",
        "## Eron",
        "Qojarlar sulolasi Angliya va Rossiyaga konsessiyalar berib, mamlakatni qaram qildi. Rus zobitlari boshqargan kazaklar brigadasi shohning asosiy tayanchi edi. 1905–1911-yillardagi inqilob natijasida majlis va konstitutsiya paydo bo'ldi, lekin chet davlatlar aralashib, inqilobni bostirdi. 1907-yilda Eron ikki ta'sir doirasiga bo'lindi.",
        "## Xulosa",
        "Temiryo'l, port va sug'orish inshootlari qurildi, biroq foydaning ko'pi chet elliklarga ketdi. Islom mamlakatlarining aksariyati mustamlaka yoki yarim mustamlakaga aylandi. Shunga qaramay, milliy uyg'onish boshlangan edi.",
    ],
    8: [
        "## Qul savdosi oqibatlari",
        "Qariyb to'rt asr davomida yevropaliklar Afrikadan Amerikaga 15 millionga yaqin qul olib ketdi, yo'lda va ovlashda yana millionlab odam halok bo'ldi. Qit'a eng sog'lom aholisidan ayrildi. Qulchilikni oqlash uchun irqchilik mafkurasi yaratildi. 1889–1890-yillardagi Bryussel konferensiyasi qul savdosini taqiqladi.",
        "## Berlin konferensiyasi",
        "1884–1885-yillarda Yevropa davlatlari, AQSH va Turkiya vakillari Berlinda Afrikani bo'lish qoidalarini kelishdi. Afrikaliklarning o'zi taklif etilmadi. Chegaralar xalqlar joylashuvini hisobga olmay chizildi, bu keyin ko'p urushlarga sabab bo'ldi.",
        "## Qit'aning bo'linishi",
        "1876-yilda Afrikaning faqat 10 foizi mustamlaka edi, 1900-yilga kelib esa 90 foizi bosib olindi. Eng ko'p aholi Buyuk Britaniya, keng hududlar Fransiya qo'lida edi. Germaniya, Belgiya, Portugaliya, Italiya va Ispaniya ham ulush oldi. Oltin, olmos, kauchuk va paxta Yevropaga tashildi.",
        "## Qarshilik",
        "Samori, Behanzin, Raboh va boshqa yo'lboshchilar mustamlakachilarga qarshi yillab kurashdi, lekin zamonaviy qurolga dosh berolmadi. Faqat Efiopiya 1896-yilda Adua yonida italyanlarni yengib, mustaqilligini saqlab qoldi. Liberiya ham mustaqil edi.",
        "## Yangi ziyolilar",
        "Mustamlaka maktablarida o'qigan muallim, shifokor va yuristlardan milliy ziyolilar shakllandi. Ular keyinroq mustaqillik harakatining yetakchilariga aylandi.",
    ],
}

TOPICS = [
    topic(1, "Industrial sivilizatsiyaning qaror topishi", TEXT[1], [
        tf("Sanoat to'ntarishi Angliyada boshlangan.", "T", "Keyin boshqa mamlakatlarga yoyilgan."),
        tf("Huquqiy davlatda barcha hokimiyat bir kishi qo'lida bo'ladi.", "F", "Hokimiyat uch tarmoqqa bo'linadi."),
        tf("Aksiyadorlik jamiyatlari yirik korxonaga mablag' to'plagan.", "T", "Ko'p kishining puli birlashtirilgan."),
        tf("Mustamlakachilik sanoat rivoji bilan bog'liq emas edi.", "F", "Xomashyo va bozor kerak edi."),
        mcq("Po'lat eritishning yangi usulini kim yaratgan?", ["Bessemer", "Bell", "Kipling", "Vilson"], "Marten va Tomas ham."),
        mcq("XIX asr oxiri qanday \"davr\" deb ataladi?", ["Po'lat davri", "Tosh davri", "Bronza davri", "Atom davri"], "Temir o'rnini po'lat egalladi."),
        mcq("Sekulyarlik nima?", ["Davlatning dindan alohida bo'lishi", "Yerni bo'lish", "Qul savdosi", "Yakka hokimlik"], "Dunyoviy davlat belgisi."),
        mcq("Avtomobil yaratilishiga nima yo'l ochdi?", ["Ichki yonuv dvigateli", "Bug' qozoni", "Telegraf", "Elektr lampa"], "Benzinda ishlagan."),
    ], terms=[
        ("Industrial sivilizatsiya", "sanoat, bozor va huquqqa asoslangan jamiyat"),
        ("Moliya oligarxiyasi", "bank va sanoatni boshqargan tor guruh"),
        ("Aksiya", "korxonadagi ulushni tasdiqlovchi qog'oz"),
    ], dates=[("1870-yillar", "telefon va elektr lampa ixtirosi")], people=[
        ("Henri Bessemer", "po'lat eritish usulini yaratgan ingliz"),
        ("Pyer Marten", "fransuz metallurgi"),
    ]),

    topic(2, "\"Yanada Buyuk Britaniya\" uchun: yangi iqtisodiy va mafkuraviy tizimning paydo bo'lishi", TEXT[2], [
        tf("Angliya XX asr boshida ham jahon moliya markazi bo'lgan.", "T", "Asosiy banklar Londonda edi."),
        tf("Ingliz-bur urushida burlar g'alaba qozongan.", "F", "1902-yilda ular bo'ysundirilgan."),
        tf("Kanada dominion bo'lgan.", "T", "Avstraliya va Yangi Zelandiya ham."),
        tf("Eduard VII \"ajoyib yakkalanish\" siyosatini boshlagan.", "F", "U bu siyosatdan voz kechgan."),
        mcq("Angliya sanoati nega sekinlashdi?", ["Uskunalar eskirgani uchun", "Aholi kamaygani uchun", "Ko'mir tugagani uchun", "Dengiz yopilgani uchun"], "Yosh davlatlar yangi texnika qo'llagan."),
        mcq("Kapital eksporti nima?", ["Mablag'ni chet elga joylashtirish", "Don sotish", "Ishchi yuborish", "Qurol sotish"], "Ingliz banklarining daromad manbai."),
        mcq("Ingliz-bur urushi qachon bo'lgan?", ["1899–1902", "1861–1865", "1870–1871", "1904–1905"], "Janubiy Afrikada."),
        mcq("\"Oq tanlilar yuki\" muallifi kim?", ["Kipling", "Dikkens", "Tolstoy", "Tven"], "Imperiyani ulug'lagan yozuvchi."),
    ], terms=[
        ("Dominion", "Britaniya imperiyasidagi o'zini boshqaradigan davlat"),
        ("Pax Britannica", "Britaniya hukmron bo'lgan davr"),
        ("Burlar", "Janubiy Afrikadagi golland ko'chmanchilari avlodi"),
    ], dates=[
        ("1899–1902-yillar", "ingliz-bur urushi"),
        ("1901-yil", "qirolicha Viktoriya vafoti"),
    ], people=[
        ("Viktoriya", "64 yil hukmronlik qilgan qirolicha"),
        ("Eduard VII", "Fransiya bilan yaqinlashgan qirol"),
        ("Redyard Kipling", "ingliz yozuvchisi"),
    ]),

    topic(3, "Fransiya va Germaniya: Yevropada yetakchilik uchun kurash", TEXT[3], [
        tf("Parij kommunasi 72 kun yashagan.", "T", "1871-yil 18-mart – 28-may."),
        tf("Germaniya imperiyasi Versal saroyida e'lon qilingan.", "T", "1871-yil yanvarda."),
        tf("Fransiya 1870-yilgi urushda g'olib bo'lgan.", "F", "Napoleon III asir tushgan."),
        tf("1913-yilda Germaniya sanoati dunyoda o'ninchi o'rinda edi.", "F", "Ikkinchi o'rinda."),
        mcq("Germaniyani birlashtirgan kansler kim?", ["Bismark", "Vilgelm II", "Chemberlen", "Midhat"], "Prussiya siyosatchisi."),
        mcq("Fransiyada 1870-yilda nima e'lon qilindi?", ["Uchinchi respublika", "Ikkinchi imperiya", "Birinchi imperiya", "Monarxiya"], "4-sentabrda."),
        mcq("\"Yangi kurs\"ni kim e'lon qildi?", ["Vilgelm II", "Vilgelm I", "Napoleon III", "Eduard VII"], "Mustamlakalarni qayta bo'lish talabi."),
        mcq("Germaniya yuksalishining asosiy sababi nima?", ["Yagona ichki bozor", "Katta mustamlakalar", "Neft konlari", "Qul mehnati"], "Birlashish natijasi."),
    ], terms=[
        ("Kommuna", "o'zini o'zi boshqaradigan jamoa hokimiyati"),
        ("Reyxstag", "Germaniya parlamenti"),
        ("Monopoliya", "bozorni yakka egallagan yirik birlashma"),
    ], dates=[
        ("1870-yil 4-sentabr", "Uchinchi respublika"),
        ("1871-yil yanvar", "Germaniya imperiyasi"),
        ("1871-yil 18-mart – 28-may", "Parij kommunasi"),
    ], people=[
        ("Otto fon Bismark", "Germaniya kansleri"),
        ("Napoleon III", "Fransiya imperatori"),
        ("Vilgelm II", "Germaniya imperatori"),
    ]),

    topic(4, "Sharqiy Yevropa va Rossiya: jamiyatni isloh qilish muammolari", TEXT[4], [
        tf("Avstriya-Vengriya 1867-yilda tuzilgan.", "T", "Ikki hukmron doira kelishuvi bilan."),
        tf("1905–1907-yillar inqilobi podshoni taxtdan ag'dargan.", "F", "Podsho hokimiyatda qolgan."),
        tf("Davlat Dumasi inqilob natijasida tuzilgan.", "T", "Podsho hokimiyati qisman cheklandi."),
        tf("Avstriya-Vengriya Yevropaning eng ilg'or sanoat davlati edi.", "F", "Sanoati sust rivojlangan."),
        mcq("Bosniya va Gersegovinani 1908-yilda kim qo'shib oldi?", ["Avstriya-Vengriya", "Serbiya", "Rossiya", "Italiya"], "Serbiya norozi bo'ldi."),
        mcq("Avstriya-Vengriyani qaysi sulola boshqargan?", ["Gabsburglar", "Romanovlar", "Burbonlar", "Gogensollernlar"], "1918-yilgacha."),
        mcq("Rossiyada krepostnoylik qachon bekor qilindi?", ["1861-yil", "1905-yil", "1878-yil", "1812-yil"], "Aleksandr II davrida."),
        mcq("Kim rus kompozitori?", ["Chaykovskiy", "Chexov", "Dostoyevskiy", "Tolstoy"], "Qolganlari yozuvchi."),
    ], terms=[
        ("Anneksiya", "boshqa davlat yerini zo'rlik bilan qo'shib olish"),
        ("Krepostnoylik", "dehqonning yer egasiga tobeligi"),
        ("Samoderjaviye", "podshoning cheklanmagan hokimiyati"),
    ], dates=[
        ("1861-yil", "krepostnoylik bekor qilindi"),
        ("1905–1907-yillar", "birinchi rus inqilobi"),
        ("1908-yil", "Bosniya anneksiyasi"),
    ], people=[
        ("Aleksandr II", "islohotchi rus imperatori"),
        ("Frans Iosif I", "Avstriya-Vengriya imperatori"),
    ]),

    topic(5, "Ikki xil Amerika: Shimoliy va Janubiy Amerikada taraqqiyot yo'nalishlari", TEXT[5], [
        tf("AQSH 1894-yilda sanoat bo'yicha dunyoda birinchi bo'lgan.", "T", "Barcha davlatlarni quvib o'tgan."),
        tf("Braziliyada qulchilik 1888-yilda bekor qilingan.", "T", "Mintaqada eng kech."),
        tf("AQSH 1898-yilda Ispaniyaga yengilgan.", "F", "G'olib chiqib, Filippinni olgan."),
        tf("Meksika inqilobi 1917-yilda mag'lub bo'lgan.", "F", "G'alaba qozongan."),
        mcq("\"Yangi erkinlik\" dasturi kimniki?", ["Vudro Vilson", "Teodor Ruzvelt", "Madero", "Franklin Ruzvelt"], "1912-yilda saylangan."),
        mcq("Meksikada qaysi diktatorga qarshi inqilob boshlandi?", ["Diasga", "Uertaga", "Maderoga", "Riveraga"], "1910-yilda."),
        mcq("I Panamerika konferensiyasi qayerda o'tdi?", ["Vashingtonda", "Mexikoda", "Rioda", "Gavanada"], "1889-yilda."),
        mcq("\"Tom Soyer\" muallifi kim?", ["Mark Tven", "Uolt Uitmen", "Kipling", "Uinslou Homer"], "AQSH yozuvchisi."),
    ], terms=[
        ("Immigrant", "mamlakatga ko'chib kelgan odam"),
        ("Interventsiya", "boshqa davlat ishlariga qurol bilan aralashish"),
        ("Plantatsiya", "bir ekin yetishtiriladigan yirik xo'jalik"),
    ], dates=[
        ("1861–1865-yillar", "AQSHda fuqarolar urushi"),
        ("1898-yil", "AQSH-Ispaniya urushi"),
        ("1910–1917-yillar", "Meksika inqilobi"),
    ], people=[
        ("Teodor Ruzvelt", "AQSH prezidenti, 1901–1909"),
        ("Vudro Vilson", "AQSH prezidenti, 1913–1921"),
        ("Fransisko Madero", "Meksika prezidenti"),
    ]),

    topic(6, "Yaponiya, Xitoy va Hindiston: islohotlarning osiyocha yo'li", TEXT[6], [
        tf("\"Meydzi\" \"ma'rifatli boshqaruv\" degani.", "T", "Imperator Mutsuxito davri."),
        tf("Sinxay inqilobi Sin sulolasini ag'dargan.", "T", "Xitoy respublika bo'ldi."),
        tf("Yaponiya 1904–1905-yillarda Rossiyaga yengilgan.", "F", "Yaponiya g'olib chiqqan."),
        tf("Hindiston milliy kongressini inglizlar taqiqlagani uchun u tuzilmagan.", "F", "1885-yilda tuzilgan."),
        mcq("Gomindan partiyasini kim tuzgan?", ["Sun Yatsen", "Mutsuxito", "Vivekananda", "Tagor"], "1912-yilda."),
        mcq("Yaponiya Koreyani qachon mustamlaka qildi?", ["1910-yil", "1868-yil", "1889-yil", "1931-yil"], "Rasman qo'shib oldi."),
        mcq("Nobel mukofotini olgan hind shoiri kim?", ["Rabindranat Tagor", "Vivekananda", "Ramakrishna", "Gandi"], "1913-yil."),
        mcq("Meydzi davrida nima bekor qilindi?", ["Feodal yer egaligi", "Maktablar", "Armiya", "Imperator hokimiyati"], "O'rniga prefekturalar tuzildi."),
    ], terms=[
        ("Syogun", "Yaponiyadagi harbiy hukmdor"),
        ("Modernizatsiya", "jamiyatni zamonaviylashtirish"),
        ("Yarim mustamlaka", "rasman mustaqil, amalda qaram davlat"),
    ], dates=[
        ("1868-yil", "Meydzi inqilobi"),
        ("1885-yil", "Hindiston milliy kongressi"),
        ("1911–1912-yillar", "Sinxay inqilobi"),
    ], people=[
        ("Mutsuxito (Meydzi)", "Yaponiya imperatori"),
        ("Sun Yatsen", "Xitoy inqilobi yetakchisi"),
        ("Rabindranat Tagor", "hind shoiri"),
    ]),

    topic(7, "Islom sivilizatsiyasi mamlakatlarida an'anaviylik va islohotchilik o'rtasidagi kurash", TEXT[7], [
        tf("Midhat posho konstitutsiya loyihasini tayyorlagan.", "T", "1876-yilda qabul qilingan."),
        tf("Abdulhamid II parlamentni tarqatgan.", "T", "Yakka o'zi boshqargan."),
        tf("Yosh turklar Antanta bilan ittifoq tuzgan.", "F", "Germaniya bilan."),
        tf("Eron inqilobidan so'ng mamlakat to'liq mustaqil bo'lgan.", "F", "Ta'sir doiralariga bo'lingan."),
        mcq("Yosh turklar inqilobi qachon bo'ldi?", ["1908-yil", "1876-yil", "1920-yil", "1865-yil"], "Konstitutsiya tiklandi."),
        mcq("Eronni XX asr boshida qaysi sulola boshqargan?", ["Qojarlar", "Safaviylar", "Pahlaviylar", "Usmoniylar"], "Chet davlatlarga qaram edi."),
        mcq("1913-yilda Turkiyada hokimiyat kimlarga o'tdi?", ["Anvar, Tal'at, Jamol posholarga", "Abdulhamid II ga", "Midhat poshoga", "Kamol Otaturkka"], "Yosh turklar uchligi."),
        mcq("Majlis nima?", ["Eron parlamenti", "Sulton saroyi", "Harbiy polk", "Soliq turi"], "1906-yilda chaqirilgan."),
    ], terms=[
        ("Konsessiya", "chet ellikka boylikdan foydalanish huquqini berish"),
        ("An'anaviylik", "eski tartibni saqlash tarafdorligi"),
        ("Posho", "Usmoniylar imperiyasidagi oliy unvon"),
    ], dates=[
        ("1876-yil", "Midhat konstitutsiyasi"),
        ("1905–1911-yillar", "Eron inqilobi"),
        ("1908-yil", "yosh turklar inqilobi"),
    ], people=[
        ("Abdulhamid II", "Usmoniylar sultoni"),
        ("Midhat posho", "islohotchi bosh vazir"),
        ("Anvar posho", "yosh turklar yetakchisi"),
    ]),

    topic(8, "Afrika mamlakatlarida mustamlakachilik va taraqqiyot muammolari", TEXT[8], [
        tf("Berlin konferensiyasiga afrikaliklar ham chaqirilgan.", "F", "Ular ishtirok etmagan."),
        tf("1900-yilga kelib Afrikaning katta qismi mustamlaka edi.", "T", "90 foizga yaqini."),
        tf("Qul savdosi Afrikani kuchsizlantirgan.", "T", "Eng sog'lom aholi olib ketilgan."),
        tf("Afrika xalqlari bosqinchilarga qarshilik qilmagan.", "F", "Samori va boshqalar yillab kurashgan."),
        mcq("Berlin konferensiyasi qachon o'tdi?", ["1884–1885", "1889–1890", "1876", "1914"], "Afrikani bo'lish haqida."),
        mcq("Bryussel konferensiyasi nimani taqiqladi?", ["Qul savdosini", "Olmos qazishni", "Temiryo'l qurishni", "Qurolni"], "1889–1890-yillar."),
        mcq("Qarshilik yetakchisi kim?", ["Samori", "Sesil Rods", "Kipling", "Bismark"], "G'arbiy Afrikada kurashgan."),
        mcq("Afrikada eng ko'p aholi qaysi davlat mustamlakalarida yashardi?", ["Buyuk Britaniya", "Italiya", "Ispaniya", "Belgiya"], "Qit'a aholisining yarmiga yaqini."),
    ], terms=[
        ("Irqchilik", "odamlarni irqiga qarab kamsitish"),
        ("Metropoliya", "mustamlakalarga ega davlat"),
        ("Ekspluatatsiya", "birovning mehnatidan nohaq foydalanish"),
    ], dates=[
        ("1884–1885-yillar", "Berlin konferensiyasi"),
        ("1889–1890-yillar", "Bryussel konferensiyasi"),
    ], people=[("Samori", "G'arbiy Afrikadagi ozodlik kurashchisi")]),
]
