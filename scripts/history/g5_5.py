"""5-sinf «Tarixdan hikoyalar» — VII bob (28–34-mavzular). Matn o'z so'zlarimiz bilan."""
from helpers import mcq, tf, topic
from t5_5 import TEXT

CHAPTER = "VII bob. Ozodlik uchun kurashgan qahramonlar"

TOPICS = [
    topic(28, "To'maris va Shiroq jasorati", TEXT[28], [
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

    topic(29, "Spitamenning qahramonligi", TEXT[29], [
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

    topic(30, "Arablarga qarshi xalq ozodlik kurashi", TEXT[30], [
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

    topic(31, "Jaloliddin Manguberdi — milliy qahramon", TEXT[31], [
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

    topic(32, "Sohibqiron Amir Temur", TEXT[32], [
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

    topic(33, "Qaramlikka tushish", TEXT[33], [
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

    topic(34, "O'zbek xalqining otashqalb farzandi", TEXT[34], [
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
