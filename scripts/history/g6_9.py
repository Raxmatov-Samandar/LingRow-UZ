"""6-sinf «Qadimgi dunyo tarixi» — IV bo'lim, antik davlatlar (37–42-§). Matn o'z so'zlarimiz bilan."""
from helpers import mcq, tf, topic

CHAPTER = "IV bo'lim. Mil. avv. VI – mil. III asrlarda O'rta Osiyo"

TEXT = {
    37: [
        "## O'rta Osiyo Salavkiylar davlati tarkibida",
        "Mil. avv. 323-yil 13-iyunda Makedoniyalik Aleksandr vafot etdi va uning davlati eng yaqin lashkarboshilari boshqargan uch qismga — Makedoniya, Misr va Suriyaga bo'linib ketdi. Uzoq o'zaro urushlardan so'ng mil. avv. 312-yilda lashkarboshilardan biri Salavk Bobil (Suriya davlati) hukmdori bo'ldi. Salavkiylar davlatiga Mesopotamiya, Eron, Parfiya, Baqtriya, Sug'diyona va Marg'iyona kirgan. Salavk O'rta Osiyo viloyatlarini satrapiyalarga bo'ldi, mudofaa va qo'shin ishlari sobiq lashkarboshilardan tayinlangan strateglarga topshirildi. U o'g'li Antioxni sharqiy viloyatlar — Parfiya, Marg'iyona, Baqtriya va Sug'diyonaga noib qildi; otasi vafotidan keyin Antiox butun davlatni 20 yilga yaqin boshqardi.",
        "Antiox Salavk va Spitamanning qizi Apamaning o'g'li edi. Malika Apama sharafiga hozirgi Suriya hududidagi Apameya shahri nomlangan. Antiox bolaligida onasidan Sug'diyona haqidagi hikoyalarni eshitgan: ona tomonidan Sug'd uning ajdodlari yurti edi. Spitama nomi Sug'diyonadagi eng qadimgi qavmlardan biriga tegishli bo'lib, zardushtiylik asoschisi Zaratushtra qavmining nomi ham shunday; uning ildizi avesto tilidagi \"Spentamana\" — \"Muqaddas ruh\" so'ziga borib taqaladi.",
        "Asta-sekin Sug'diyona, Baqtriya va Marg'iyonada tinch hayot tiklandi: yangi qal'a va shaharlar qurildi, savdo, dehqonchilik va hunarmandchilik rivojlandi. Baqtra, Maroqanda, Marg'iyona Antioxiyasi (Marv) va Termiz yirik shahar va madaniyat markazlariga aylandi. Savdo yo'llaridagi qal'alar muhim ahamiyatga ega edi. Termiz yaqinida, Amudaryoning o'ng qirg'og'idagi Kampirtepa qal'asi Aleksandr yurishlari davrida daryodan o'tish joyida qurilgan, ichida karvonlar uchun g'alla ombori bo'lgan. Boysun tog'laridagi tosh devorli Uzundara qal'asida Baqtriya va Sug'diyonani bog'lagan tog' yo'lini qo'riqlagan yunon-makedon garnizoni turgan; u yerdan sopol qozon, suvdon, xumlar va salavkiylar hamda yunon-baqtriya davriga oid kumush va mis tangalar topilgan.",
        "## Yunon-Baqtriya davlati",
        "Mil. avv. 250-yilda Baqtriya Salavkiylardan ajralib chiqdi: antik tarixchilar yozishicha, bir necha Baqtriya shahrining hukmdori Diodot o'zini podsho deb e'lon qildi va shundan Yunon-Baqtriya davlati tarixi boshlandi. O'sha yili Salavkiylardan ajralgan Parfiya Baqtriyaning raqibiga aylandi. Yunon-Baqtriya podsholigi tarkibiga Baqtriyadan tashqari Sug'diyona va Marg'iyona ham kirgan. Diodotdan keyin hokimiyat Yevtidemga o'tdi, uning o'g'li Demetriy davrida esa davlat eng katta hududga erishib, Hindistonning bir qismi ham qo'shib olindi.",
        "Parfiyada Mitridat I hokimiyatga kelgach, Baqtriyaga harbiy tazyiq kuchaydi; tinimsiz urushlar davlatni zaiflashtirdi. Bundan foydalangan ko'chmanchi yuechji qabilalari mil. avv. 140–130-yillar oralig'ida Yunon-Baqtriya davlatini bosib oldi. Davlat 120 yilcha yashagan va bu davrda hunarmandchilik va savdo rivojlanib, shaharlar qurilgan, hukmdorlar tasviri tushirilgan tangalar zarb qilingan. Dajladagi Salavkiyadan Baqtriyagacha yo'l qurib bitkazilgach, Sharq mamlakatlari bilan savdo jonlandi, Baqtriya orqali Xitoydan Hindistonga Buyuk ipak yo'lining janubiy tarmog'i o'tdi.",
    ],
    38: [
        "## Xorazm davlati",
        "Mil. avv. IV asrda Xorazm Ahamoniylardan ajralib, mustaqil davlatga aylandi va Makedoniyalik Aleksandr davrida ham mustaqil qoldi. Yunon tarixchisi Arrian yozishicha, o'sha paytda Xorazmda Farasman podsholik qilgan. Mil. avv. IV–III asrlarda Xorazm shaharsozlik va me'morchilik rivojlangan markazga aylandi: chegaralarda va savdo yo'llarida qal'alar qurildi, Xiva, Jonbosqal'a, Bozorqal'a kabi shaharlarda ulug'vor binolar barpo etildi. Shaharlar burjli mustahkam devorlar bilan o'ralgan, markaziy ko'cha shaharni ikkiga bo'lgan, undan yon ko'chalar tarmoqlangan, markaziy maydonda saroy va ibodatxonalar joylashgan.",
        "## Xo'jalik va hunarmandchilik",
        "Xorazm xo'jaligining asosini sun'iy sug'orishga tayangan dehqonchilik va chorvachilik tashkil etgan. Shahar va qo'rg'onlarni dala, bog' va tokzorlar o'rab turgan, Amudaryodan uzunligi 40–50 kilometrga yetadigan kanallar chiqarilgan. Bug'doy, arpa va tariq ekilgan, alohida qal'alarda katta g'alla omborlari bo'lgan. Kulolchilik, temir va mis asboblar, qurol-yarog' va zargarlik buyumlari ishlab chiqarilgan. Xorazmliklar Sug'diyona, Marg'iyona, Baqtriya va dasht ko'chmanchilari bilan savdo qilgan, o'lkadan muhim karvon yo'llari o'tgan. Mil. avv. I asr va milodiy dastlabki asrlarda Xorazmda kumush va mis tangalar zarb qilingan.",
        "## San'at, yozuv va din",
        "Xorazm saroy va ibodatxonalari devoriy suratlar va haykallar bilan bezatilgan. Amudaryoning o'ng qirg'og'idagi Oqchaxonqal'a (mil. avv. II–I asrlar) ibodatxonasi yo'laklari odamlar, otlar va otliqlar tasvirlari bilan qoplangan; ayniqsa ko'pchiligi qush shaklidagi toj kiygan 30 ta qahramon portreti ajralib turadi. Milodiy II–III asrlarda Xorazm hukmdorlari qarorgohi — Tuproqqal'a qurildi. Uning saroy xonalari ma'budlar, shohlar, jangchilar, musiqachilar va hayvonlar tasvirlari bilan bezatilgan, zallardan birida 115 ta bo'yalgan loy haykal turgan.",
        "O'rta Osiyodagi eng qadimgi yozuv Xorazmdan topilgan: masalan, Oybo'yirqal'a (mil. avv. V–IV asrlar) yodgorligidagi xum sirtidagi bitik. Keyinchalik qora siyoh bilan sopol, suyak, yog'och taxtacha va charmga yozilgan. Aramey alifbosiga asoslangan qadimgi Xorazm yozuvi 20 harfdan iborat bo'lgan. Dehqonchilik va qurilish ehtiyojlari tufayli astronomiya, geometriya va matematika rivojlangan, ibodatxonalar qoshidagi maktablarda savod va hisob o'rgatilgan. Mil. avv. III asrda qurilgan Qo'yqirilganqal'a ibodatxonasidan kohinlar osmon jismlarini kuzatgan: ular Amudaryo suvi ko'tariladigan vaqtni, ekish va hosil yig'ish muddatlarini aniqlagan.",
        "Xorazmda zardushtiylik keng tarqalgan: O'rta Osiyodagi eng qadimgi ossuariylar (suyakdonlar) shu yerdan topilgan. Xorazmliklar yer, suv va olovni muqaddas bilgan; suv va hosildorlik ma'budasi Anaxitani aks ettirgan ko'plab sopol haykalchalar topilgan. Milodiy I asrda ishlab chiqilgan mahalliy taqvimdan xorazmliklar VIII asrgacha foydalangan.",
    ],
    40: [
        "## Qang' davlati",
        "Xitoy manbalarida Qang'yuy deb atalgan Qang' (Qang'xa) davlatiga mil. avv. III asrda saklar asos solgan. Arxeologlar Toshkent vohasining Oqqo'rg'on tumanidagi Qanqa shahar-qal'asi saklarning poytaxti Qang'diz (Xitoy manbalarida Bityan) bo'lganini aniqlagan. Davlat o'rta Sirdaryo bo'yidagi yerlarni egallagan va mil. avv. II asr oxirida qudratli birlashmaga aylanib, hukmdorlari o'z tangalarini zarb qilgan. Muhim madaniy markaz Toshkent vohasi edi: bu yerda bug'doy, arpa va sholi ekilgan, tog'lardan temir, mis, qalay va kumush keltirilib, kulolchilik, qurolsozlik, to'qimachilik va zargarlik rivojlangan.",
        "Qang'liklar olov va quyoshga sig'ingan: mil. avv. II asrda Shoshtepada quyosh ramzi bo'lgan doira shaklidagi olov ibodatxonasi qurilgan. Dashtlarda ko'chmanchilar qo'y-echki, tuya va yilqi boqib, charmdan poyabzal, jundan kiyim va gilam tayyorlagan; dehqonlar bilan mahsulot ayirboshlagan. Qang' hududidan Buyuk ipak yo'lining shimoliy tarmog'i o'tgani savdo va iqtisodni rivojlantirdi. Milodiy III asrga kelib Qang' mayda mulklarga bo'linib ketdi.",
        "## Davan davlati",
        "Davan (Xitoy manbalaridagi nomi) taxminan mil. avv. III asrda Farg'ona vodiysida paydo bo'lgan. U haqdagi ma'lumotlar asosan Xitoy manbalarida saqlangan. Xitoy elchisi Chjan Szyan Davanda 70 ta katta-kichik shahar va bir necha yuz ming aholi borligini, davanliklar mehmondo'st va ochiqko'ngil ekanini yozgan. Davan Xitoy va G'arb o'rtasidagi savdoda muhim o'rin tutgan; ayniqsa Farg'onaning zotdor, baquvvat va chopqir otlari Xitoy hukmdorlarini qiziqtirgan, ular bu otlarni \"samoviy\" deb atagan.",
        "## \"Samoviy otlar\" uchun urush",
        "Rivoyatga ko'ra, Davan atrofidagi tog'larda qo'lga o'rgatib bo'lmaydigan yovvoyi otlar yashagan; zotdor biyalarni o'sha tog'larga qo'yib yuborib, \"samoviy otlar\" naslini olishgan. Ularni \"qanotli otlar\" ham deyishgan, chopganda badanidan qon tomchilariga o'xshash ter chiqqan. Xitoy imperatori bu otlarni olish uchun Che Lin ismli elchini sovg'alar va oltin ot haykali bilan Davanga yubordi, lekin Davan hukmdori otlarni berishni rad etdi va bu urushga sabab bo'ldi.",
        "Xitoyning birinchi yurishi mag'lubiyat bilan tugadi. Ikkinchi yurishda 60 ming kishilik qo'shin poytaxt Ershini qamal qilib, shaharga suv yo'lini to'sdi va qamalning 40-kunida tashqi devorni buzdi. Davan hukmdori qal'aga berkinib, sulh so'radi va otlar berishga rozi bo'ldi. Qang'dan yordam kelishidan cho'chigan xitoyliklar shaharga kirmay, tovon sifatida otlarni olib qaytdi; to'rt yillik urush shu bilan tugadi.",
        "Mil. avv. II–I asrlarda Davan ko'p aholili, yaxshi qurollangan qo'shinga ega rivojlangan davlat bo'lgan: g'alla va sholi ekilgan, bog'dorchilik va uzumchilik yuksalgan. Xitoyliklar Davandagi beda va uzumdan hayratlanib, urug'ini o'z yurtiga olib ketgan; anor va o'rikning Xitoyga tarqalishi ham Davan bilan bog'lanadi. Farg'ona vodiysida Sho'rabashot, Axsikent, Uchqo'rg'on kabi shahar xarobalari o'rganilgan. Davan milodiy III asrda barham topgan.",
    ],
    41: [
        "## Kushon davlatining tashkil topishi",
        "Mil. avv. 140–130-yillar oralig'ida ko'chmanchi yuechji qabilalari Yunon-Baqtriya davlatini bosib olib, Baqtriyaga o'rnashdi. Milodiy I asrda ular orasida Kushon xonadoni yuksalib, Kushon davlatiga asos solindi. Yuechji mulklarini birlashtirgan birinchi kushon hukmdori Kudzula Kadfiz bo'lib, uning davrida Afg'oniston va Kashmir qo'shib olindi. Vima Kadfiz davrida davlat yanada kengaydi, Kanishka davrida esa Hindiston, Afg'oniston va O'zbekiston janubigacha cho'zilgan ulkan imperiyaga aylandi va Rim, Parfiya, Xitoy kabi buyuk davlatlar qatoridan joy oldi. Tinimsiz urushlar oqibatida Kushon davlati milodiy III asrda parchalanib ketdi.",
        "Vima Kadfiz davrida hukmdor nomi yozilgan tangalar zarb qilina boshlandi va pul islohoti o'tkazildi; tangalar oltin, kumush va misdan bo'lgan. Kanishka davrida davlat taraqqiyot cho'qqisiga chiqdi: yangi shaharlar qurildi, Hindiston, Xitoy va Rim bilan savdo va elchilik aloqalari o'rnatildi.",
        "## Xo'jalikning rivojlanishi",
        "Kushon xo'jaligining asosini sug'orma dehqonchilik, savdo va hunarmandchilik tashkil etgan. Bug'doy, arpa va sholi yetishtirilgan, suv tegirmoni va suv chiqaradigan chig'irdan keng foydalanilgan. Xolchayon, Dalvarzintepa, qadimiy Termiz, Zartepa, Kampirtepa kabi yodgorliklardagi topilmalar hunarmandchilikning yuksak darajasini tasdiqlaydi.",
        "## Kushon davlati yozuvi",
        "Madaniy va savdo aloqalari tufayli alohida harflarga asoslangan, o'rganish oson bo'lgan aramey yozuvi keng tarqaldi; qadimiy Termizdan aramey asosidagi kushon-baqtriya yozuvi namunalari topilgan. Burchakli va aylana harfli kushon shaklli yozuvi ham bo'lgan. Surxko'tal (Afg'onistonning Qunduz shahri yaqinida) va Kampirtepadan yunon alifbosidagi kushon bitiklari topilgan. Quyi Amudaryo, Zarafshon va Qashqadaryo vohalarida aramey asosidagi xorazmiy va sug'diy yozuvlar tarqalgan.",
        "## Diniy e'tiqod",
        "Kushon davlati tashkil topayotganda Baqtriya va Sug'diyona aholisi zardushtiylikka e'tiqod qilgan. Shimoliy Hindiston qo'shib olingach, buddaviylik kirib keldi: Eski Termiz, Ayritom va Dalvarzintepada katta buddaviylik ibodatxonalari bo'lgan va aynan Surxon vohasi orqali bu din O'rta Osiyoga tarqalgan. Buddaviylik zardushtiylik bilan birga milodiy VIII asrgacha saqlangan.",
        "## Me'morchilik va san'at",
        "Dalvarzintepa va Eski Termiz kabi shaharlar xom g'ishtli mustahkam devorlar bilan o'ralgan, ichida hukmdor qarorgohi, hunarmandlar mahallalari, saroy va ibodatxonalar bo'lgan. Xolchayondagi hukmdorlar saroyi, Eski Termiz (Qoratepa, Fayoztepa) va Dalvarzintepa ibodatxonalarida shahzodalar, a'yonlar, jangchilar tasvirlari, Budda haykallari, Ayritomda esa do'mbira va ud chalayotgan musiqachilar tasvirlari topilgan. Kandakorlik rivojlangan, Dalvarzintepadan fil suyagidan yasalgan shaxmat donalari chiqqan. Kushon san'atida mahalliy an'analar, Qadimgi Sharq va yunon (ellinistik) uslublari uyg'unlashgan.",
    ],
    42: [
        "## Buyuk ipak yo'lining vujudga kelishi va tarmoqlari",
        "XVI asrgacha Sharq va G'arb o'rtasidagi savdo va madaniy aloqalarda Buyuk ipak yo'li muhim o'rin tutgan. U mil. avv. II asrda vujudga kelgan, \"Ipak yo'li\" nomini esa 1877-yilda nemis geografi F. Rixtgofen bergan. Undan oldin ham O'rta Osiyo va Qadimgi Sharqda savdo uchun turli yo'llar bo'lgan, Ipak yo'li ularni yanada rivojlantirdi. Uzunligi 12 ming kilometr bo'lib, Sariq dengiz qirg'og'idan O'rta Yer dengizi sohillarigacha cho'zilgan va yo'lida ko'plab qadimiy shaharlar joylashgan.",
        "Sug'diyonadan Xitoyga jun matolar, gilamlar, zeb-ziynat va qimmatbaho toshlar, Baqtriyadan tuyalar, Farg'onadan zotli otlar, Badaxshondan lojuvard olib borilgan; Hindistondan paxta matolari va chigit kelgan, Xitoydan guruch keltirilgan; O'rta Osiyodan Xitoyga uzum, yong'oq, anor kabi mahsulotlar yetkazilgan.",
        "## Buyuk ipak yo'li Chjan Szyan tavsifida",
        "Xitoy imperatori U-Di Xitoy shimolini vayron qilgan ko'chmanchi hunlarga qarshi ittifoqchi izlash uchun elchi Chjan Szyanni yubordi. Elchi hunlarga asir tushib, o'n yilcha tutqunlikda qoldi, keyin qochib, Markaziy Tyanshan dovonlari orqali Issiqko'lga, Norin daryosi bo'ylab Farg'ona vodiysiga keldi va bu yerdagi ko'plab shaharlarni ko'rib hayratlandi. U Oloy vodiysi orqali vataniga qaytib, imperatorga ko'rganlarini so'zlab berdi va o'zi bilan Farg'ona otini hamda beda urug'ini olib keldi. Imperator saroyi yaqinida beda ektirdi, keyin u butun Shimoliy Xitoyga tarqaldi. Chjan Szyan yurgan yo'l bo'ylab Xitoyni Markaziy va G'arbiy Osiyo bilan bog'lagan Buyuk ipak yo'li o'tadigan bo'ldi.",
        "## Buyuk ipak yo'lining ahamiyati",
        "Buyuk ipak yo'li Sharq va G'arb xalqlari o'rtasidagi savdo va madaniy aloqalarni kengaytirdi; uning tarixi hamkorlik, madaniyatlarning o'zaro boyishi, tinchlik va taraqqiyot tarixidir. O'rta Osiyo bu yo'lning asosiy yo'nalishlari kesishgan chorrahada joylashgan: bu yerga turli mamlakatlardan savdogar, hunarmand, olim va san'atkorlar kelib, yuksak taraqqiy etgan o'lkani kashf etgan.",
    ],
}

TOPICS = [
    topic(37, "Salavkiylar davlati va Yunon-Baqtriya podsholigi", TEXT[37], [
        tf("Makedoniyalik Aleksandr mil. avv. 323-yilda vafot etgan.", "T", "13-iyunda."),
        tf("Antiox Spitamanning o'g'li bo'lgan.", "F", "Antiox Spitamanning nevarasi — qizi Apamaning o'g'li."),
        tf("Yunon-Baqtriya davlatini yuechji qabilalari bosib olgan.", "T", "Mil. avv. 140–130-yillar oralig'ida."),
        tf("Diodot 40 yil podsholik qilgan.", "N", "Diodotning hukmronlik muddati aytilmagan."),
        mcq("Salavk qachon Bobil hukmdori bo'lgan?", ["Mil. avv. 312-yilda", "Mil. avv. 323-yilda", "Mil. avv. 250-yilda", "Mil. avv. 329-yilda"], "Mil. avv. 312-yilda."),
        mcq("Baqtriya Salavkiylardan qachon ajralib chiqqan?", ["Mil. avv. 250-yilda", "Mil. avv. 312-yilda", "Mil. avv. 140-yilda", "Mil. avv. 323-yilda"], "Mil. avv. 250-yilda."),
        mcq("Qaysi podsho davrida Yunon-Baqtriya eng katta hududga erishgan?", ["Demetriy", "Diodot", "Yevtidem", "Antiox"], "Yevtidemning o'g'li Demetriy davrida."),
        mcq("Boysun tog'larida yunon-makedon garnizoni turgan qal'a qaysi?", ["Uzundara", "Kampirtepa", "Tuproqqal'a", "Qanqa"], "Uzundara qal'asi."),
    ], terms=[
        ("Noib", "hukmdor nomidan viloyatni boshqaruvchi"),
        ("Strateg", "Salavkiylarda mudofaa va qo'shin ishlari boshlig'i"),
        ("Garnizon", "qal'ada joylashgan qo'shin"),
    ], dates=[
        ("Mil. avv. 323-yil", "Aleksandr vafot etdi"),
        ("Mil. avv. 312-yil", "Salavk Bobil hukmdori bo'ldi"),
        ("Mil. avv. 250-yil", "Yunon-Baqtriya davlati tashkil topdi"),
        ("Mil. avv. 140–130-yillar", "yuechjilar Yunon-Baqtriyani bosib oldi"),
    ], people=[
        ("Salavk", "Salavkiylar davlati asoschisi"),
        ("Antiox", "Salavk va Apamaning o'g'li"),
        ("Diodot", "Yunon-Baqtriya davlati asoschisi"),
        ("Demetriy", "Yunon-Baqtriya podshosi"),
    ]),

    topic(38, "Qadimgi Xorazm", TEXT[38], [
        tf("Xorazm mil. avv. IV asrda Ahamoniylardan ajralib chiqqan.", "T", "Aleksandr davrida ham mustaqil bo'lgan."),
        tf("Qadimgi Xorazm yozuvi yunon alifbosiga asoslangan.", "F", "U aramey alifbosiga asoslangan, 20 harfdan iborat."),
        tf("Tuproqqal'a Xorazm hukmdorlarining qarorgohi bo'lgan.", "T", "Milodiy II–III asrlarda qurilgan."),
        tf("Farasman Xorazmni 30 yil boshqargan.", "N", "Uning hukmronlik muddati aytilmagan."),
        mcq("Arrian yozishicha, Aleksandr davrida Xorazmda kim podsholik qilgan?", ["Farasman", "Spitaman", "Diodot", "Kanishka"], "Farasman."),
        mcq("O'rta Osiyodagi eng qadimgi yozuv namunasi topilgan yodgorlik qaysi?", ["Oybo'yirqal'a", "Tuproqqal'a", "Oqchaxonqal'a", "Jonbosqal'a"], "Oybo'yirqal'a (mil. avv. V–IV asrlar)."),
        mcq("Kohinlar osmon jismlarini kuzatgan qal'a qaysi?", ["Qo'yqirilganqal'a", "Bozorqal'a", "Xiva", "Uzundara"], "Qo'yqirilganqal'a."),
        mcq("Xorazmliklar qaysi ma'budani suv va hosildorlik homiysi deb bilgan?", ["Anaxita", "Afina", "Isida", "Artemida"], "Anaxita."),
    ], terms=[
        ("Ossuariy", "suyakdon — zardushtiylik dafn idishi"),
        ("Kohin", "ibodatxona xizmatchisi"),
        ("Burj", "qal'a devoridagi minora"),
    ], dates=[
        ("Mil. avv. IV asr", "Xorazm mustaqil davlatga aylandi"),
        ("Mil. avv. III asr", "Qo'yqirilganqal'a qurildi"),
        ("Milodiy II–III asrlar", "Tuproqqal'a bunyod etildi"),
    ], people=[
        ("Farasman", "Aleksandr davridagi Xorazm podshosi"),
    ]),

    topic(40, "Qadimgi Qang' va Davan davlatlari", TEXT[40], [
        tf("Qang' davlatiga saklar asos solgan.", "T", "Mil. avv. III asrda."),
        tf("Davan davlati Toshkent vohasida joylashgan.", "F", "Davan Farg'ona vodiysida bo'lgan; Toshkent vohasi — Qang' hududi."),
        tf("Qang'liklar olov va quyoshga sig'ingan.", "T", "Shoshtepada doira shaklidagi olov ibodatxonasi bo'lgan."),
        tf("Chjan Szyan Davanda bir yil yashagan.", "N", "Uning Davanda qancha qolgani aytilmagan."),
        mcq("Qang'ning poytaxti qanday atalgan?", ["Qang'diz", "Ershi", "Baqtra", "Maroqanda"], "Qang'diz (Xitoy manbalarida Bityan)."),
        mcq("Davanning poytaxti qaysi?", ["Ershi", "Qang'diz", "Termiz", "Axsikent"], "Ershi."),
        mcq("Xitoyliklar Farg'ona otlarini qanday atagan?", ["Samoviy otlar", "Oltin otlar", "Tog' otlari", "Dengiz otlari"], "\"Samoviy otlar\"."),
        mcq("Xitoyning Davanga ikkinchi yurishida qo'shin soni qancha edi?", ["60 ming", "6 ming", "600 ming", "16 ming"], "60 ming."),
    ], terms=[
        ("Tovon", "mag'lub tomon to'laydigan to'lov"),
        ("Tamg'a", "urug' yoki davlat belgisi"),
    ], dates=[
        ("Mil. avv. III asr", "Qang' va Davan davlatlari paydo bo'ldi"),
        ("Milodiy III asr", "Qang' parchalandi, Davan barham topdi"),
    ], people=[
        ("Chjan Szyan", "Davanga kelgan Xitoy elchisi"),
        ("Che Lin", "otlar uchun Davanga yuborilgan Xitoy elchisi"),
    ]),

    topic(41, "Kushon davlati", TEXT[41], [
        tf("Kushon davlati milodiy I asrda tashkil topgan.", "T", "Yuechjilar orasida Kushon xonadoni yuksalgan."),
        tf("Hukmdor nomi yozilgan tangalar Kanishka davrida zarb qilina boshlagan.", "F", "Bu Vima Kadfiz davrida boshlangan."),
        tf("Buddaviylik O'rta Osiyoga Surxon vohasi orqali tarqalgan.", "T", "Eski Termiz, Ayritom, Dalvarzintepada ibodatxonalar bo'lgan."),
        tf("Kanishka Rimga shaxsan tashrif buyurgan.", "N", "Matnda faqat Rim bilan savdo va elchilik aloqalari aytiladi."),
        mcq("Birinchi kushon hukmdori kim?", ["Kudzula Kadfiz", "Vima Kadfiz", "Kanishka", "Demetriy"], "Kudzula Kadfiz."),
        mcq("Kushon davlati qaysi hukmdor davrida taraqqiyot cho'qqisiga chiqqan?", ["Kanishka", "Kudzula Kadfiz", "Diodot", "Farasman"], "Kanishka davrida."),
        mcq("Dalvarzintepadan fil suyagidan yasalgan qanday buyum topilgan?", ["Shaxmat donalari", "Toj", "Qilich", "Tanga"], "Shaxmat donalari."),
        mcq("Kushon davlati qachon parchalangan?", ["Milodiy III asrda", "Milodiy I asrda", "Mil. avv. II asrda", "Milodiy VIII asrda"], "Milodiy III asrda."),
    ], terms=[
        ("Chig'ir", "suv chiqaradigan moslama"),
        ("Buddaviylik", "Hindistondan kelgan din"),
        ("Kandakorlik", "naqsh o'yish san'ati"),
    ], dates=[
        ("Milodiy I asr", "Kushon davlati tashkil topdi"),
        ("Milodiy III asr", "Kushon davlati parchalandi"),
    ], people=[
        ("Kudzula Kadfiz", "birinchi kushon hukmdori"),
        ("Vima Kadfiz", "pul islohoti o'tkazgan kushon hukmdori"),
        ("Kanishka", "Kushon davlati yuksalgan davr hukmdori"),
    ]),

    topic(42, "Buyuk ipak yo'li", TEXT[42], [
        tf("Buyuk ipak yo'li mil. avv. II asrda vujudga kelgan.", "T", "Shunday."),
        tf("\"Ipak yo'li\" nomini Chjan Szyan bergan.", "F", "Bu nomni 1877-yilda nemis geografi F. Rixtgofen bergan."),
        tf("Chjan Szyan Xitoyga beda urug'ini olib kelgan.", "T", "Imperator U-Di saroyi yaqinida beda ektirgan."),
        tf("Ipak yo'lida bir yilda 1000 ta karvon o'tgan.", "N", "Karvonlar soni matnda aytilmagan."),
        mcq("Buyuk ipak yo'lining uzunligi qancha bo'lgan?", ["12 ming km", "1200 km", "5 ming km", "40 ming km"], "12 ming kilometr."),
        mcq("Badaxshondan qaysi tosh olib borilgan?", ["Lojuvard", "Olmos", "Nefrit", "Marmar"], "Lojuvard."),
        mcq("Chjan Szyanni elchi qilib yuborgan Xitoy imperatori kim?", ["U-Di", "Sin Shixuandi", "Che Lin", "Kanishka"], "Imperator U-Di."),
        mcq("Farg'onadan Ipak yo'li orqali asosan nima olib borilgan?", ["Zotli otlar", "Guruch", "Paxta matolari", "Ipak"], "Zotli otlar."),
    ], terms=[
        ("Buyuk ipak yo'li", "Sharq va G'arbni bog'lagan karvon yo'llari tarmog'i"),
        ("Lojuvard", "ko'k qimmatbaho tosh"),
        ("Karvon", "yuk ortilgan tuya va otlar qatori"),
    ], dates=[
        ("Mil. avv. II asr", "Buyuk ipak yo'li vujudga keldi"),
        ("1877-yil", "Rixtgofen \"Ipak yo'li\" nomini berdi"),
    ], people=[
        ("Chjan Szyan", "Farg'onaga kelgan Xitoy elchisi"),
        ("F. Rixtgofen", "nemis geografi"),
    ]),
]
