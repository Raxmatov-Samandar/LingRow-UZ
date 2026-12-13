"""5-sinf «Tarixdan hikoyalar» — VII bob (28–34-mavzular). Matn o'z so'zlarimiz bilan."""
from helpers import mcq, tf, topic

CHAPTER = "VII bob. Ozodlik uchun kurashgan qahramonlar"

TOPICS = [
    topic(28, "To'maris va Shiroq jasorati", [
        "Miloddan avvalgi VI asr o'rtalarida Eronda ahamoniylar sulolasi asos solgan Fors podsholigi yurtimizni bo'ysundirishni maqsad qildi. Shoh Kir II avval ajdodlarimiz — massagetlar yurtiga hujum qildi. U paytda massagetlarni malika To'maris boshqarardi.",
        "## To'maris",
        "Miloddan avvalgi 530-yilda Kir II Amudaryoni kechib o'tdi. Hal qiluvchi jang oldidan u hiyla bilan To'marisning o'g'li Sparganisni asirga oldi. Nomusiga chiday olmagan Sparganis qo'li yechilgach, soqchining xanjarini olib o'zini halok qildi. Qayg'uga botgan To'maris Kirga maktub yuborib, o'g'lini ochiq jangda emas, hiyla bilan yenggani uchun uni qoralab, yurtiga qaytishni talab qildi. Kir quloq solmadi. To'maris butun qo'shinini to'plab jangga kirdi; dahshatli jangda Kir II halok bo'ldi. Bu urush xalq og'zida doston bo'lib qoldi.",
        "## Shiroq",
        "Ahamoniylar Turonni bosib olish niyatidan qaytmadi. Miloddan avvalgi 519-yilda Doro I saklar yurtiga hujum qildi. Kuchlar teng emasdi va cho'pon Shiroq hiyla bilan dushmanni yengishga qaror qildi. U qabiladoshlaridan o'zining quloq-burnini kesishni so'radi, so'ng Doroning oldiga borib, o'z xalqidan alamzada ekanini va forslarni yaqin yo'ldan boshlab borishini aytdi. Doro ishondi. Shiroq qo'shinni cho'l ichkarisiga olib kirdi; manzil ko'rinmas, oziq-ovqat tugadi. Aldanganini tushungan dushman Shiroqni o'ldirdi, ammo Doro qo'shini sahroda halokatga uchradi va Shiroq vatandoshlarini talondan saqlab qoldi.",
        "Shunga qaramay, harbiy jihatdan kuchli Fors podsholigi oxir-oqibat yurtimizni bo'ysundirib, har yili katta o'lpon to'lashga majbur qildi.",
    ], [
        tf("To'maris massagetlar malikasi bo'lgan.", "T", "Kir II hujumi paytida massagetlarni To'maris boshqargan."),
        tf("Sparganis ochiq jangda halok bo'lgan.", "F", "U hiyla bilan asirga olingan va asirlikda o'zini halok qilgan."),
        tf("Shiroq Doro I qo'shinini cho'lga olib kirib, halokatga uchratgan.", "T", "Forslarning oziq-ovqati tugab, qo'shin sahroda qolgan."),
        tf("To'maris Kir II ustidan g'alabadan keyin Eronni bosib olgan.", "N", "Bunday ma'lumot matnda yo'q."),
        mcq("Kir II Amudaryoni qaysi yili kechib o'tgan?", ["Mil. avv. 530-yilda", "Mil. avv. 519-yilda", "Mil. avv. 329-yilda", "Mil. avv. 558-yilda"], "Mil. avv. 530-yilda."),
        mcq("Doro I qaysi xalq yurtiga hujum qilgan?", ["Saklar", "Massagetlar", "So'g'dlar", "Baqtriyaliklar"], "Mil. avv. 519-yilda saklar yurtiga."),
        mcq("Shiroq Doroni qanday ishontirgan?", ["Quloq-burnini kestirib, xalqidan alamzada bo'lib ko'ringan", "Oltin sovg'a qilgan", "Malikaning maktubini olib kelgan", "O'g'lini garovga bergan"], "Qabiladoshlari uning quloq-burnini kesgan."),
        mcq("Ahamoniylar Eronda qaysi yillarda hukmronlik qilgan?", ["Mil. avv. 558–330-yillar", "Mil. avv. 330–250-yillar", "Milodiy 558–630-yillar", "Mil. avv. 753–509-yillar"], "Ahamoniylar sulolasi: mil. avv. 558–330-yillar."),
    ], terms=[
        ("Ahamoniylar", "qadimgi Eronda mil. avv. 558–330-yillarda hukmronlik qilgan sulola"),
        ("Massagetlar", "Amudaryo bo'ylarida yashagan qadimgi ajdodlarimiz"),
        ("Saklar", "qadimgi ko'chmanchi ajdodlarimiz"),
        ("O'lpon", "soliq"),
    ], dates=[
        ("Mil. avv. 530-yil", "Kir II massagetlarga hujum qildi va halok bo'ldi"),
        ("Mil. avv. 519-yil", "Doro I saklarga hujum qildi; Shiroq jasorati"),
    ], people=[
        ("To'maris", "massagetlar malikasi"),
        ("Shiroq", "saklar qahramoni"),
        ("Kir II", "ahamoniylar shohi"),
        ("Doro I", "ahamoniylar shohi"),
    ]),

    topic(29, "Spitamenning qahramonligi", [
        "Makedoniya hukmdori Aleksandr (mil. avv. 356–323) yurtimizning boyliklarini egallashni rejalashtirdi. Miloddan avvalgi 329-yilda u avval Baqtriyani bosib oldi, so'ng So'g'diyonaga yurish qilib, Marokanda (hozirgi Samarqand)ni egalladi va uni qarorgohiga aylantirdi. Keyin Sirdaryo tomon yo'l oldi.",
        "## Uch yillik kurash",
        "Bosqinchilarga qarshi ozodlik harakati uch yil davom etdi, unga so'g'diyonalik mohir lashkarboshi Spitamen boshchilik qildi. Qo'zg'olonchilar avval Marokandadagi makedon qo'shinini tor-mor qilib, shaharni egalladi. Aleksandr yuborgan katta qo'shinni ham Spitamen yengdi. Shundan so'ng Aleksandrning o'zi katta qo'shin bilan kelib, Marokandani qamal qildi; janglarning birida u yaralandi, ammo yaxshi o'qitilgan qo'shini ustun keldi.",
        "## Hiyla bilan yengilgan qahramon",
        "Aleksandr yurtimizni bo'ysundirish oson emasligini tushundi. Avval Spitamenga So'g'diyona hokimligini taklif qildi, lekin Spitamen Vatanni sotishdan ko'ra o'limni afzal ko'rdi. Xalq uni \"Qoplon\" deb atardi — qoplon terisini kiyib yurgani uchungina emas, qoplondek dovyurak va chaqqonligi uchun ham. Kuch bilan yenga olmagan Aleksandr Vatan xoinlaridan foydalandi va miloddan avvalgi 328-yilda Spitamen hiyla bilan halok etildi. So'g'diyonaliklar uni katta izzat bilan dafn etdi.",
        "Aleksandr yurtimizni bo'ysundirdi, ammo bu unga juda qimmatga tushdi. U yangi urushlarga tayyorlanayotganda bezgakka chalinib, 33 yoshida vafot etdi va uning davlati parchalanib ketdi.",
    ], [
        tf("Aleksandr Marokandani o'z qarorgohiga aylantirgan.", "T", "Mil. avv. 329-yilda."),
        tf("Spitamen Aleksandr taklif qilgan hokimlikni qabul qilgan.", "F", "U Vatanni sotishdan ko'ra o'limni afzal ko'rib, rad etgan."),
        tf("Spitamen boshlagan ozodlik harakati uch yil davom etgan.", "T", "Matnda uch yil deyilgan."),
        tf("Spitamenning qo'shini 50 ming kishidan iborat bo'lgan.", "N", "Qo'shin soni matnda aytilmagan."),
        mcq("Aleksandr yurtimizga qaysi yili bostirib kirgan?", ["Mil. avv. 329-yilda", "Mil. avv. 356-yilda", "Mil. avv. 323-yilda", "Mil. avv. 519-yilda"], "Mil. avv. 329-yilda Baqtriyani bosib olgan."),
        mcq("Xalq Spitamenni qanday atagan?", ["Qoplon", "Sher", "Burgut", "Bo'ri"], "\"Qoplon\" — dovyurakligi va chaqqonligi uchun."),
        mcq("Spitamen qanday halok bo'lgan?", ["Xoinlar yordamida hiyla bilan", "Ochiq jangda Aleksandr qo'lida", "Kasallikdan", "Qamalda ochlikdan"], "Aleksandr Vatan xoinlaridan foydalangan."),
        mcq("Aleksandr necha yoshida vafot etgan?", ["33 yoshida", "45 yoshida", "28 yoshida", "56 yoshida"], "Bezgakka chalinib, 33 yoshida."),
    ], terms=[
        ("Marokanda", "hozirgi Samarqandning qadimgi nomi"),
        ("So'g'diyona", "Zarafshon va Qashqadaryo vohalaridagi qadimgi o'lka"),
        ("Qo'zg'olon", "bosqinchi yoki zolimga qarshi qurolli chiqish"),
    ], dates=[
        ("Mil. avv. 329-yil", "Aleksandr Baqtriya va Marokandani egalladi"),
        ("Mil. avv. 328-yil", "Spitamen hiyla bilan halok etildi"),
        ("Mil. avv. 323-yil", "Aleksandr vafot etdi"),
    ], people=[
        ("Spitamen", "so'g'diyonalik lashkarboshi, ozodlik kurashi rahbari"),
        ("Makedoniyalik Aleksandr", "Makedoniya hukmdori, bosqinchi"),
    ]),

    topic(30, "Arablarga qarshi xalq ozodlik kurashi", [
        "VIII asrda yurtimizni Arab xalifaligi bosib olishga kirishdi; yurishlarga tajribali sarkarda Qutayba ibn Muslim boshchilik qildi. O'sha paytda yurtimizda yagona qudratli davlat yo'q edi, bu arablarga qo'l keldi. 715-yilga kelib ular bu yerda hukmronlik o'rnatdi va o'lkani Movarounnahr (\"daryoning narigi tomoni\") deb atadi.",
        "## Qo'zg'olon sabablari",
        "Arablar mahalliy aholidan olinadigan soliqlarni oshirdi, eng yaxshi yerlarni ko'chirib keltirilgan arablarga berdi, yurt boyliklari talandi. Adolatsizlik va zulm keskin norozilik uyg'otdi va 769-yilda Muqanna boshchiligida qo'zg'olon ko'tarildi.",
        "## Oq kiyimlilar",
        "Muqannaning asl ismi Hoshim ibn Hakim edi; u doim yuzini niqob bilan berkitib yurgan. Qo'zg'olonchilar arablardan ajralib turish uchun oq kiyim kiygani sababli harakat \"Oq kiyimlilar qo'zg'oloni\" nomi bilan tarixga kirdi. Qo'zg'olon 783-yilgacha davom etib, bosqinchilarni tahlikaga soldi.",
        "## Mag'lubiyat va uning sabablari",
        "Harbiy jihatdan ustun arablar qo'zg'olonchilarni birin-ketin yengdi, Qashqadaryo vohasidagi asosiy tayanch — Som qal'asini qamal qilib egalladi. Chorasiz qolgan Muqanna o'zini yonib turgan tandirga otib halok bo'ldi. Arablarning g'alabasi sababi — ular davlat ta'minotidagi, yaxshi o'qitilgan doimiy qo'shinga ega edi; Muqanna qo'shini esa maxsus harbiy ta'lim ko'rmagan edi. Shunday bo'lsa-da, qo'zg'olon bosqinchilik ildiziga zarba berdi va xalq kuchi birlikda ekanini ko'rsatdi.",
    ], [
        tf("Arablar yurtimizni Movarounnahr deb atagan.", "T", "\"Daryoning narigi tomoni\" degani."),
        tf("Muqanna qo'zg'oloni 715-yilda boshlangan.", "F", "715-yilda arablar hukmronlik o'rnatgan; qo'zg'olon 769-yilda boshlangan."),
        tf("Qo'zg'olonchilar oq kiyim kiygani uchun \"Oq kiyimlilar\" deb atalgan.", "T", "Arablardan ajralib turish uchun."),
        tf("Muqanna qo'zg'olonidan keyin arablar soliqlarni kamaytirgan.", "N", "Bu haqda matnda ma'lumot yo'q."),
        mcq("Arab yurishlariga qaysi sarkarda boshchilik qilgan?", ["Qutayba ibn Muslim", "Hoshim ibn Hakim", "Chingizxon", "Kir II"], "Qutayba ibn Muslim."),
        mcq("Muqannaning asl ismi nima edi?", ["Hoshim ibn Hakim", "Qutayba ibn Muslim", "Najmiddin Kubro", "Muhammadali"], "Hoshim ibn Hakim."),
        mcq("Qo'zg'olonchilarning asosiy tayanchi bo'lgan qal'a qaysi?", ["Som qal'asi", "Valiyon qal'asi", "Ko'zaliqir", "Marokanda"], "Qashqadaryo vohasidagi Som qal'asi."),
        mcq("Muqanna qo'zg'oloni qaysi yilgacha davom etgan?", ["783-yilgacha", "769-yilgacha", "715-yilgacha", "819-yilgacha"], "769–783-yillar."),
    ], terms=[
        ("Movarounnahr", "arablar bergan nom — \"daryoning narigi tomoni\""),
        ("Xalifalik", "arab davlati"),
        ("Oq kiyimlilar", "Muqanna qo'zg'oloni ishtirokchilari"),
    ], dates=[
        ("715-yil", "Arablar yurtimizda hukmronlik o'rnatdi"),
        ("769–783-yillar", "Muqanna qo'zg'oloni"),
    ], people=[
        ("Muqanna (Hoshim ibn Hakim)", "\"Oq kiyimlilar\" qo'zg'oloni rahbari"),
        ("Qutayba ibn Muslim", "arab sarkardasi"),
    ]),

    topic(31, "Jaloliddin Manguberdi — milliy qahramon", [
        "1206-yilda Mo'g'ulistonda Temuchin \"Yakka mo'g'ul ulusi\" davlatini tuzdi va Chingizxon unvonini oldi. U qudratli qo'shin tuzib, qisqa vaqtda ulkan hududlarni bosib oldi va Xorazmshohlar davlati chegarasiga yetib keldi. Xorazmshohlar hukmdori Alouddin Muhammad edi.",
        "## Mo'g'ullar bosqini",
        "1219-yilda Chingizxon Xorazmshohlarga qarshi yurish boshladi. Alouddin Muhammad xato qildi: kuchlarni birlashtirish o'rniga har bir shahar o'zini o'zi himoya qilsin deb buyurdi. Shaharlar mardonavor kurashsa-da, birin-ketin vayron qilindi. Poytaxt Urganch alloma Najmiddin Kubro boshchiligida \"Yo Vatan, yo sharafli o'lim\" shiori bilan qarshilik ko'rsatdi; ko'cha janglari yetti oy davom etdi. Oxiri shahar taslim bo'ldi, Najmiddin Kubro mardlarcha halok bo'ldi, Urganch xarobaga aylandi.",
        "## Jaloliddinning g'alabalari",
        "Og'ir kasal Alouddin Muhammad vafotidan oldin katta o'g'li Jaloliddin Manguberdini (1198–1231) taxt vorisi qildi. 1221-yilda Jaloliddin Valiyon qal'asini qamal qilgan mo'g'ullarni tor-mor qildi — bu ularga qarshi birinchi yirik g'alaba edi. Chingizxon yuborgan 45 ming kishilik qo'shinni u G'azna yonidagi Parvonda yengdi: lashkarni otdan tushirib, avval kamondan o'qqa tutib, so'ng yalpi hujumga o'tdi.",
        "## Sind jangi",
        "1221-yil 24–26-noyabrda Sind daryosi bo'yida Chingizxonning o'zi bilan hal qiluvchi jang bo'ldi. Jang taqdirini Chingizxon pistirmaga qo'ygan saralangan qo'shin hal qildi. Jaloliddin oz sonli jangchilari bilan daryoni suzib o'tdi; uning jasoratiga Chingizxon ham qoyil qolgan. Jaloliddin 1231-yilgacha kurashni to'xtatmadi va o'sha yil avgustda hozirgi Turkiya hududida halok bo'ldi. 1999-yilda uning 800 yilligi nishonlandi, Xorazmda haykal o'rnatildi, 2000-yilda \"Jaloliddin Manguberdi\" ordeni ta'sis etildi.",
    ], [
        tf("Chingizxonning asl ismi Temuchin bo'lgan.", "T", "1206-yilda davlat tuzib, Chingizxon unvonini olgan."),
        tf("Alouddin Muhammad barcha qo'shinni bir joyga birlashtirgan.", "F", "U har bir shahar o'zini o'zi himoya qilsin deb buyurib, xato qilgan."),
        tf("Urganchda ko'cha janglari yetti oy davom etgan.", "T", "Najmiddin Kubro boshchiligida."),
        tf("Jaloliddin Sind jangidan keyin Chingizxon bilan sulh tuzgan.", "N", "Matnda sulh haqida gap yo'q; aksincha, u 1231-yilgacha kurashgan."),
        mcq("Parvon jangida Jaloliddin qanday usul qo'llagan?", ["Lashkarni otdan tushirib, avval kamondan o'qqa tutgan", "Daryo suvini burib yuborgan", "Tunda yashirincha hujum qilgan", "Fillar bilan hujum qilgan"], "Otdan tushirib, o'qqa tutib, yalpi hujumga o'tgan."),
        mcq("Sind jangi qachon bo'lgan?", ["1221-yil 24–26-noyabr", "1219-yil kuzi", "1231-yil avgust", "1206-yil bahori"], "1221-yil 24–26-noyabr."),
        mcq("Urganch mudofaasiga kim boshchilik qilgan?", ["Najmiddin Kubro", "Jaloliddin Manguberdi", "Alouddin Muhammad", "Temur Malik"], "Alloma Najmiddin Kubro."),
        mcq("\"Jaloliddin Manguberdi\" ordeni qachon ta'sis etilgan?", ["2000-yilda", "1999-yilda", "1991-yilda", "1996-yilda"], "2000-yilda; 800 yillik — 1999-yilda."),
    ], terms=[
        ("Ulus", "davlat, mulk"),
        ("Valiyon", "hozirgi Afg'onistondagi qadimgi shahar"),
        ("Parvon", "Afg'onistondagi shaharcha"),
        ("Pistirma", "dushmanga kutilmaganda zarba berish uchun yashirin turgan qo'shin"),
    ], dates=[
        ("1206-yil", "Chingizxon davlati tuzildi"),
        ("1219-yil", "Mo'g'ullar Xorazmshohlarga hujum boshladi"),
        ("1221-yil 24–26-noyabr", "Sind jangi"),
        ("1231-yil", "Jaloliddin Manguberdi halok bo'ldi"),
    ], people=[
        ("Jaloliddin Manguberdi", "Xorazmshoh, milliy qahramon"),
        ("Alouddin Muhammad", "Xorazmshohlar hukmdori"),
        ("Najmiddin Kubro", "alloma, Urganch himoyachisi"),
        ("Chingizxon", "mo'g'ul hukmdori"),
    ]),

    topic(32, "Sohibqiron Amir Temur", [
        "Amir Temur 1336-yil 9-aprelda hozirgi Qashqadaryo viloyati Yakkabog' tumanidagi Xoja Ilg'or qishlog'ida tug'ilgan. Otasi Amir Tarag'ay Bahodir barlos urug'idan, Kesh viloyatining nufuzli amirlaridan bo'lgan; onasi Takina Mohbegim buxorolik ilmli xonadon qizi edi. Yoshligi Shahrisabzda o'tgan; yetti yoshidan o'qigan, chavandozlik, ov va kamondan otishni o'rgangan. 17 yoshida otasining butun mulkini mustaqil boshqara boshlagan.",
        "## Davlat asoschisi",
        "Temur tug'ilgan paytda yurtimiz Chingizxonning o'g'li Chig'atoy nomi bilan ataluvchi ulus tarkibida edi, unda hokimiyat uchun kurash kuchaygan edi. Temur avval viloyat amirlariga xizmat qilib, janglarda jasorati bilan tanildi, so'ng Vatanni mo'g'ullardan ozod qilishni maqsad qildi. Ozodlik kurashi sakkiz yil davom etdi va mo'g'ullar Movarounnahrdan quvildi. 1370-yil 9-aprelda 34 yoshli Amir Temur Movarounnahr hukmdori deb e'lon qilindi, poytaxt Samarqand bo'ldi.",
        "## Yevropa xaloskori",
        "Oltin O'rda hukmdori To'xtamishxon xavf sola boshlagach, 1395-yilda Temur uning qo'shinini tor-mor qildi. Bu Oltin O'rdani zaiflashtirdi va Rusning mo'g'ullar zulmidan qutulishini tezlashtirdi. 1402-yilda Anqara yonidagi jangda Temur Yevropaga tahdid solayotgan Usmonli sulton Boyazidni yengdi. Yevropa davlatlari minnatdorlik maktublari yubordi, Fransiya va Ispaniya qirollari elchi jo'natdi. G'arbiy Yevropada XV asrdayoq unga \"Yevropa xaloskoriga\" degan yozuvli yodgorlik o'rnatilgan.",
        "Temur davrida ilm-fan ham gullab-yashnadi. YUNESKO qarori bilan 1996-yilda uning tavalludining 660 yilligi xalqaro miqyosda nishonlandi. Toshkent, Samarqand va Shahrisabzda haykallari o'rnatilgan, \"Amir Temur\" ordeni ta'sis etilgan.",
    ], [
        tf("Amir Temur 1336-yilda tug'ilgan.", "T", "1336-yil 9-aprelda, Xoja Ilg'or qishlog'ida."),
        tf("Temur 1370-yilda Buxoroni poytaxt qilgan.", "F", "Poytaxt Samarqand etib belgilangan."),
        tf("Anqara jangida Temur Usmonli sulton Boyazidni yengan.", "T", "1402-yilda."),
        tf("Temur To'xtamishxon bilan uch marta jang qilgan.", "N", "Matnda faqat 1395-yildagi g'alaba aytilgan."),
        mcq("Temur qaysi yili Movarounnahr hukmdori deb e'lon qilingan?", ["1370-yilda", "1336-yilda", "1395-yilda", "1402-yilda"], "1370-yil 9-aprelda."),
        mcq("Temur 1395-yilda kimni yengdi?", ["To'xtamishxonni", "Boyazidni", "Chingizxonni", "Alouddin Muhammadni"], "Oltin O'rda hukmdori To'xtamishxonni."),
        mcq("Mo'g'ullarga qarshi ozodlik kurashi necha yil davom etgan?", ["8 yil", "3 yil", "17 yil", "34 yil"], "Sakkiz yil."),
        mcq("Amir Temur tavalludining 660 yilligi qachon nishonlangan?", ["1996-yilda", "1994-yilda", "2000-yilda", "1991-yilda"], "1996-yilda, YUNESKO qarori bilan."),
    ], terms=[
        ("Sohibqiron", "baxtli yulduz ostida tug'ilgan, ulug' hukmdor unvoni"),
        ("Chig'atoy ulusi", "Chingizxonning o'g'li Chig'atoyga tegishli davlat"),
        ("Oltin O'rda", "mo'g'ullar tuzgan davlat"),
        ("Anqara", "hozirgi Turkiya poytaxti"),
    ], dates=[
        ("1336-yil 9-aprel", "Amir Temur tug'ildi"),
        ("1370-yil 9-aprel", "Temur Movarounnahr hukmdori deb e'lon qilindi"),
        ("1395-yil", "To'xtamishxon tor-mor etildi"),
        ("1402-yil", "Anqara jangi"),
    ], people=[
        ("Amir Temur", "Sohibqiron, buyuk davlat asoschisi"),
        ("To'xtamishxon", "Oltin O'rda hukmdori"),
        ("Boyazid", "Usmonlilar sultoni"),
    ]),

    topic(33, "Qaramlikka tushish", [
        "Yurtimizning boyliklari Rossiya podshosi Pyotr I ni ham o'ziga tortgan edi. Uning amalga oshmagan rejalarini avlodlari XIX asrda amalga oshirdi. Bunda O'rta Osiyo xonliklarining iqtisodiy qoloqligi, zamonaviy qo'shinning yo'qligi va ular o'rtasidagi o'zaro nizolar Rossiyaga qo'l keldi. 1864-yilda imperator Aleksandr II xonliklarga qarshi harbiy harakat boshlashni buyurdi va 1885-yilga kelib O'rta Osiyo to'la bo'ysundirildi.",
        "## Milliy ozodlik kurashi",
        "Mustamlakachilar boyliklarni taladi, og'ir soliq va majburiyatlar joriy etdi, eng unumdor yerlarni Rossiyadan ko'chirib kelinganlarga berdi, qadriyatlarimizni oyoqosti qildi. 1898-yilda Andijonda Muhammadali Eshon boshchiligida qo'zg'olon ko'tarildi. U shafqatsizlarcha bostirildi, rahbarlar osib o'ldirildi, yuzlab kishi surgun qilindi.",
        "## Yangi mustamlakachilik",
        "1917-yil fevralida Rossiyada Romanovlar sulolasi hokimiyati qulab, 7-noyabrda hokimiyatni kommunistlar egalladi. Ular xalqlarga mustaqillik bermadi: 1917-yilda Qo'qonda tuzilgan milliy hukumatimiz ag'darildi. Madaminbek, Shermuhammadbek kabi qo'mondonlar boshchiligida ozodlik kurashi bir necha yil davom etdi, ammo kuchlar teng emasdi; kurashchilar haqoratlanib \"bosmachilar\" deb atala boshladi. Sovet hukumati ziyolilarni qatag'on qildi: Behbudiy, Munavvar qori, Fitrat, Cho'lpon, Abdulla Qodiriy, Usmon Nosir, shuningdek davlat rahbarlari Fayzulla Xo'jayev va Akmal Ikromov qurbon bo'ldi. Rossiya va sovet Rossiyasiga qaramlik salkam 130 yil davom etdi.",
        "## Fayzulla Xo'jayev",
        "1896-yilda Buxoroda tug'ilgan Fayzulla Xo'jayev Moskvada tahsil olgan, 1912-yilda \"Yosh buxoroliklar\" partiyasiga a'zo bo'lgan va boyligining bir qismini jadid maktablariga sarflagan. 1920-yil 2-sentabrda Buxoro amiri ag'darilib, Buxoro Xalq Sovet Respublikasi tuzildi va Xo'jayev uning hukumatini boshqardi. 1925-yildan O'zbekiston SSRda Bosh vazir lavozimida ishlagan.",
    ], [
        tf("O'rta Osiyo 1885-yilga kelib Rossiyaga to'la bo'ysundirilgan.", "T", "1864-yilda boshlangan harbiy harakatlar 1885-yilda tugagan."),
        tf("Andijon qo'zg'oloni 1917-yilda bo'lgan.", "F", "Andijon qo'zg'oloni 1898-yilda Muhammadali Eshon boshchiligida bo'lgan."),
        tf("Qaramlik salkam 130 yil davom etgan.", "T", "Rossiya imperiyasi va sovet Rossiyasiga qaramlik."),
        tf("Madaminbek Toshkentda hukumat tuzgan.", "N", "Matnda bunday ma'lumot yo'q; milliy hukumat Qo'qonda tuzilgan."),
        mcq("Xonliklarga qarshi harbiy harakatni qaysi imperator boshlagan?", ["Aleksandr II", "Pyotr I", "Nikolay II", "Aleksandr I"], "1864-yilda Aleksandr II buyrug'i bilan."),
        mcq("1917-yilda milliy hukumatimiz qaysi shaharda tuzilgan?", ["Qo'qonda", "Toshkentda", "Buxoroda", "Samarqandda"], "Qo'qonda."),
        mcq("Buxoro amiri qachon taxtdan ag'darilgan?", ["1920-yil 2-sentabr", "1917-yil 7-noyabr", "1925-yil 1-yanvar", "1898-yil 18-may"], "1920-yil 2-sentabr."),
        mcq("Fayzulla Xo'jayev qaysi partiyaga a'zo bo'lgan?", ["\"Yosh buxoroliklar\"", "\"Turon\"", "\"Oq kiyimlilar\"", "\"Usuli jadid\""], "1912-yilda \"Yosh buxoroliklar\" partiyasiga."),
    ], terms=[
        ("Mustamlaka", "boshqa davlat bosib olgan va boshqaradigan mamlakat"),
        ("Qatag'on", "erkin fikrlovchilarni quvg'in qilish, yo'q qilish"),
        ("Kommunistlar", "xususiy mulksiz jamiyat tarafdorlari"),
    ], dates=[
        ("1864-yil", "Rossiya xonliklarga qarshi yurish boshladi"),
        ("1885-yil", "O'rta Osiyo to'la bo'ysundirildi"),
        ("1898-yil", "Andijon qo'zg'oloni"),
        ("1920-yil 2-sentabr", "Buxoro amiri ag'darildi"),
    ], people=[
        ("Muhammadali Eshon", "1898-yilgi Andijon qo'zg'oloni rahbari"),
        ("Fayzulla Xo'jayev", "davlat arbobi"),
        ("Madaminbek", "ozodlik kurashi qo'mondoni"),
    ]),

    topic(34, "O'zbek xalqining otashqalb farzandi", [
        "Sharof Rashidov 1959–1983-yillarda O'zbekistonga rahbarlik qilgan davlat arbobi. 2017-yilda Prezident Shavkat Mirziyoyev qarori bilan uning tavalludining 100 yilligi nishonlandi, Jizzaxda haykali va yodgorlik majmuasi barpo etildi.",
        "## Hayot yo'li",
        "Sharof Rashidov 1917-yil 6-oktabrda Jizzaxda oddiy dehqon oilasida tug'ilgan; otasini hamqishloqlari \"to'g'ri so'z\" deb atashgan. U Jizzax pedagogika texnikumini tugatib, qishloq maktabida o'qituvchi bo'lgan, keyin o'qish bilan birga gazetada ishlagan. 1941-yilda Ikkinchi jahon urushiga ketgan va Moskva uchun janglardagi jasorati uchun \"Qizil Yulduz\" ordeni bilan taqdirlangan. Og'ir yaradorlikdan so'ng vatanga qaytib, gazetalarda rahbar bo'lgan, so'ng respublika qonunchilik hokimiyatini boshqargan; 1959-yildan respublika rahbari bo'lgan.",
        "## Yutuqlar va xatolar",
        "Uning davrida ming-minglab gektar yer o'zlashtirildi, sanoat mahsulotlari 58 mamlakatga eksport qilindi, olimlarimiz jahonga tanildi, aholi farovonligi oshdi. Ammo O'zbekiston asosan paxtaga moslashtirildi: paxta 1956-yildagi 2,8 mln tonnadan 1982-yilda 6 mln tonnaga yetkazildi. Majburiy mehnat avj oldi, o'quvchi va talabalar oylab paxta terdi, paxta bozor narxidan uch baravar arzon sotib olindi. Moskva belgilagan haddan tashqari reja qo'shib yozishga olib keldi va bu \"paxta ishi\" nomi bilan tarixda qoldi.",
        "## Bolg'a va sandon orasida",
        "O'zbekiston o'shanda mustaqil emas edi: Rashidov Moskvaga qaram respublikaning cheklangan huquqli rahbari bo'lib, xalq manfaatini o'ylab ham, unga zid buyruqlarni bajarishga majbur ham edi. Shunga qaramay, u respublikani O'rta Osiyoning eng rivojlangan respublikasiga aylantirdi. Vafotidan keyin unga qarshi targ'ibot uyushtirilib, 1987-yilda hatto jasadi boshqa qabristonga ko'chirilgan. Mustaqillik yillarida uning nomi tiklandi; 1992-yilda 75 yilligi nishonlandi.",
    ], [
        tf("Sharof Rashidov Jizzaxda tug'ilgan.", "T", "1917-yil 6-oktabrda Jizzaxda."),
        tf("Rashidov urushda \"Oltin Yulduz\" medali bilan taqdirlangan.", "F", "U Moskva uchun janglarda \"Qizil Yulduz\" ordeni bilan taqdirlangan."),
        tf("Qo'shib yozish \"paxta ishi\" nomi bilan tarixda qolgan.", "T", "Moskvaning haddan tashqari rejasi sabab."),
        tf("Rashidov Jizzaxda yangi universitet qurdirgan.", "N", "Bunday ma'lumot matnda berilmagan."),
        mcq("Sharof Rashidov qaysi yillarda O'zbekistonga rahbarlik qilgan?", ["1959–1983", "1941–1959", "1983–1991", "1925–1937"], "1959–1983-yillar."),
        mcq("1982-yilda O'zbekistonda qancha paxta tayyorlangan?", ["6 mln tonna", "2,8 mln tonna", "3 mln tonna", "10 mln tonna"], "6 mln tonna (1956-yilda 2,8 mln)."),
        mcq("Rashidov davrida sanoat mahsuloti nechta mamlakatga eksport qilingan?", ["58 ta", "15 ta", "100 dan ortiq", "8 ta"], "58 ta mamlakatga."),
        mcq("Rashidov tavalludining 100 yilligi qaysi yili nishonlangan?", ["2017-yilda", "1992-yilda", "2007-yilda", "1987-yilda"], "2017-yilda."),
    ], terms=[
        ("Qo'shib yozish", "ishlab chiqarilmagan mahsulotni hisobotga yozib ko'rsatish"),
        ("Eksport", "mahsulotni chet elga sotish"),
        ("Majburiy mehnat", "odamlarni ixtiyorisiz ishlatish"),
    ], dates=[
        ("1917-yil 6-oktabr", "Sharof Rashidov tug'ildi"),
        ("1959–1983-yillar", "Rashidov respublikaga rahbarlik qildi"),
        ("2017-yil", "Rashidov tavalludining 100 yilligi nishonlandi"),
    ], people=[
        ("Sharof Rashidov", "O'zbekiston rahbari (1959–1983)"),
    ]),
]
