"""5-sinf «Tarixdan hikoyalar» — IX–X boblar (39–44-mavzular). Matn o'z so'zlarimiz bilan."""
from helpers import mcq, tf, topic

CH9 = "IX bob. Insoniyat tarixidagi jahon urushlari"
CH10 = "X bob. Jahonda tinchlik va hamkorlik uchun kurash"

CH9_TOPICS = [
    topic(39, "Birinchi jahon urushi", [
        "Jahon urushlari eng dahshatli urushlar bo'ldi, chunki ularda dunyoning ko'plab davlatlari qatnashdi va qirg'in ham shunga yarasha katta bo'ldi. Insoniyat ikki jahon urushini boshidan kechirgan; birinchisi 1914–1918-yillarda bo'ldi.",
        "## Urush sabablari",
        "1914-yilgacha qudratli davlatlar kuchsiz mamlakatlarni bosib olib, mustamlakaga aylantirib bo'lgan edi. Eng yirik mustamlakachilar Buyuk Britaniya, Fransiya va Rossiya imperiyasi edi. Mustamlakasi kamroq bo'lgan Germaniya dunyoni qayta bo'lishni talab qildi; Avstriya-Vengriya va Italiya uni qo'llab-quvvatladi. Natijada ikki dushman ittifoq tuzildi: Germaniya, Avstriya-Vengriya va Italiya — \"Uchlar ittifoqi\", Buyuk Britaniya, Fransiya va Rossiya — \"Antanta\". Dunyoni qayta bo'lib olishga urinish urushning asosiy sababi bo'ldi.",
        "## Urushning borishi",
        "Urush 1914-yil yozida Avstriya-Vengriyaning Serbiyaga hujumi bilan boshlandi; ketma-ket urush e'lonlari butun Yevropani qamrab oldi va oxiri 38 davlat urushga tortildi. \"Antanta\" katta va'dalar bilan Italiyani o'z tomoniga og'dirdi. Urushda yangi qurollar — suvosti kemalari, xlorli gaz va tanklar ishlatildi. Nemis suvosti kemalari hatto 2000 dan ortiq yo'lovchili \"Luzitaniya\" kemasini cho'ktirdi.",
        "## Natijalar",
        "Urush 1918-yil kuzida Germaniya va ittifoqchilarining mag'lubiyati bilan tugadi. Germaniya, Avstriya-Vengriya va Usmonli imperiyalari parchalandi, nemis imperatori chet elga qochdi. Rossiyada 1917-yilda Romanovlar hokimiyati qulagan edi. 1917-yilda urushga qo'shilgan AQSh qurol sotib va qarz berib boyidi va yetakchi davlatga aylandi. Urushda 10 million kishi halok bo'ldi, 20 million kishi yarador va mayib bo'lib qoldi.",
    ], [
        tf("Birinchi jahon urushi 1914–1918-yillarda bo'lgan.", "T", "To'rt yildan ortiq davom etgan."),
        tf("Rossiya \"Uchlar ittifoqi\" a'zosi bo'lgan.", "F", "Rossiya Buyuk Britaniya va Fransiya bilan birga \"Antanta\"da bo'lgan."),
        tf("Urushda suvosti kemalari, xlorli gaz va tanklar qo'llanilgan.", "T", "Bular o'sha davr uchun mutlaqo yangi qurollar edi."),
        tf("\"Luzitaniya\" kemasining barcha yo'lovchilari qutqarilgan.", "F", "Hujum oqibatida yo'lovchilarning ko'pchiligi halok bo'lgan."),
        mcq("Urush qanday voqea bilan boshlangan?", ["Avstriya-Vengriyaning Serbiyaga hujumi", "Germaniyaning Polshaga hujumi", "Yaponiyaning AQShga hujumi", "Rossiyaning Fransiyaga hujumi"], "1914-yil yozida."),
        mcq("Urush oxiriga borib nechta davlatni qamrab olgan?", ["38 ta", "60 dan ortiq", "12 ta", "100 ta"], "38 davlat."),
        mcq("Urushdan eng ko'p boyib chiqqan davlat qaysi?", ["AQSh", "Germaniya", "Rossiya", "Avstriya-Vengriya"], "AQSh qurol sotib, qarz berib boyidi."),
        mcq("Birinchi jahon urushida necha kishi halok bo'lgan?", ["10 million", "60 million", "1 million", "38 million"], "10 million halok, 20 million yarador."),
    ], terms=[
        ("Mustamlakachi davlat", "boshqa davlat hududlarini zo'rlik bilan bosib olgan davlat"),
        ("Antanta", "Buyuk Britaniya, Fransiya va Rossiya ittifoqi"),
        ("Uchlar ittifoqi", "Germaniya, Avstriya-Vengriya va Italiya ittifoqi"),
    ], dates=[
        ("1914-yil yozi", "Birinchi jahon urushi boshlandi"),
        ("1917-yil", "AQSh urushga qo'shildi; Rossiyada Romanovlar hokimiyati qulagan"),
        ("1918-yil kuzi", "Urush tugadi"),
    ]),

    topic(40, "Ikkinchi jahon urushi", [
        "1933-yilda Germaniyada nemislarni boshqa xalqlardan ustun deb hisoblovchilar hokimiyatga keldi; ularning yo'lboshchisi Adolf Gitler yakka hukmronlik o'rnatdi. U Birinchi jahon urushidagi mag'lubiyat uchun o'ch olish, Yevropani bo'ysundirib, dunyoda hukmron bo'lishni maqsad qildi, Italiya va Yaponiya bilan ittifoq tuzdi.",
        "## Urushning boshlanishi",
        "1939-yil 1-sentabrda Germaniya Polshaga hujum qildi. Buyuk Britaniya va Fransiya Germaniyaga urush e'lon qildi — Ikkinchi jahon urushi boshlandi. Ular Polshani himoya qilish uchun qat'iy choralar ko'rmadi va Polsha 17 kunda taslim bo'ldi. Germaniya qisqa vaqtda deyarli butun G'arbiy Yevropani, 1940-yilda Fransiyani ham bosib oldi. Kuchli floti va havo kuchlari bor Buyuk Britaniyani esa yenga olmadi.",
        "## Burilish",
        "1941-yil 22-iyunda Gitler Sovet Ittifoqiga hujum qildi; dekabrda Yaponiya Tinch okeanida AQShga qarshi urush boshladi. Nemis qo'shini Moskvaga yaqinlashdi, ammo qattiq qarshilikka uchrab, tezkor g'alaba rejasi barbod bo'ldi. Tarkibida o'zbekistonlik jangchilar ham bo'lgan sovet qo'shini dushmanni chekinishga majbur qildi. SSSR, AQSh va Buyuk Britaniya Gitlerga qarshi ittifoq tuzdi. Italiya taslim bo'ldi, 1944-yilda nemislar sovet hududidan quvib chiqarildi.",
        "## Urush yakuni",
        "1945-yilda Gitler o'z joniga qasd qildi, 8-mayda Germaniya so'zsiz taslim bo'ldi; 9-may \"G'alaba kuni\" deb e'lon qilindi. 2-sentabrda Yaponiya ham taslim bo'ldi. Olti yil davom etgan urushda 60 dan ortiq davlat qatnashdi, 60 milliondan ortiq kishi halok bo'ldi, 90 milliondan ko'p kishi yarador bo'ldi. Fashistlarning o'lim lagerlarida 16 million kishi qiynab o'ldirildi. 1946-yilda omon qolgan asosiy jinoyatchilar xalqaro sudda jazolandi.",
    ], [
        tf("Ikkinchi jahon urushi Germaniyaning Polshaga hujumi bilan boshlangan.", "T", "1939-yil 1-sentabrda."),
        tf("Germaniya Buyuk Britaniyani bosib olgan.", "F", "Britaniyaning kuchli floti va havo kuchlari tufayli uni bosib ololmagan."),
        tf("Ikkinchi jahon urushi olti yil davom etgan.", "T", "1939–1945-yillar."),
        tf("Gitler Germaniyasi Turkiya bilan ittifoq tuzgan.", "N", "Matnda faqat Italiya va Yaponiya bilan ittifoq aytilgan."),
        mcq("Germaniya Sovet Ittifoqiga qachon hujum qilgan?", ["1941-yil 22-iyun", "1939-yil 1-sentabr", "1945-yil 8-may", "1940-yil 22-iyun"], "1941-yil 22-iyun."),
        mcq("Polsha necha kunda taslim bo'lgan?", ["17 kunda", "6 kunda", "45 kunda", "100 kunda"], "17 kunda."),
        mcq("Urush qachon to'liq tugagan?", ["1945-yil 2-sentabr — Yaponiya taslim bo'lgach", "1945-yil 8-may", "1944-yil dekabr", "1946-yil"], "8-mayda Germaniya, 2-sentabrda Yaponiya taslim bo'lgan."),
        mcq("Ikkinchi jahon urushida necha kishi halok bo'lgan?", ["60 milliondan ortiq", "10 million", "16 million", "90 million"], "60 mln dan ortiq halok, 90 mln dan ortiq yarador."),
    ], terms=[
        ("Fashizm", "bir millatni boshqalardan ustun qo'yuvchi zo'ravon tuzum"),
        ("So'zsiz taslim", "hech qanday shartsiz yengilganini tan olish"),
        ("O'lim lageri", "fashistlar odamlarni ommaviy o'ldirgan qamoqxona"),
    ], dates=[
        ("1933-yil", "Gitler Germaniyada hokimiyatga keldi"),
        ("1939-yil 1-sentabr", "Ikkinchi jahon urushi boshlandi"),
        ("1941-yil 22-iyun", "Germaniya SSSRga hujum qildi"),
        ("1945-yil 8-may", "Germaniya taslim bo'ldi"),
        ("1945-yil 2-sentabr", "Yaponiya taslim bo'ldi"),
    ], people=[
        ("Adolf Gitler", "fashistlar Germaniyasi yo'lboshchisi"),
    ]),

    topic(41, "O'zbekistonning buyuk g'alabaga qo'shgan hissasi", [
        "Ikkinchi jahon urushi yillarida O'zbekiston Sovet Ittifoqi tarkibida edi va urushga tortildi. Respublika frontni qurol, o'q-dori, oziq-ovqat va kiyim bilan ta'minladi; urushda 1,5 milliondan ortiq o'zbekistonlik qatnashdi.",
        "## Mehnat jasorati",
        "Dushman bosib olishi mumkin bo'lgan hududlardan yuzdan ortiq zavod O'zbekistonga ko'chirildi va qisqa muddatda qayta ishga tushirildi; yana 280 ta yangi korxona qurildi. Respublika frontga 2100 samolyot va 1700 dan ortiq samolyot motori yetkazib berdi. Erkaklar frontga ketgach, qishloqda ularning o'rnini ayollar va bolalar egalladi: urush yillarida 4 million tonnadan ortiq paxta va 5 million tonnadan ortiq don yetishtirildi. Aholi mudofaa jamg'armasiga 650 million so'mdan ziyod pul va 55 kg ga yaqin oltin topshirdi; bu mablag'ga tank, samolyot va bronepoyezdlar yasaldi.",
        "## Bag'rikenglik",
        "Urush hududlaridan bir milliondan ortiq kishi O'zbekistonga ko'chirildi, ulardan 200 mingi yetim bolalar edi. O'zbek oilalari ularni uyiga olib, nonini baham ko'rdi; 5,5 mingdan ortiq bola o'zbek xonadonlarida farzandlikka olindi. Toshkentlik Shomahmudovlar oilasi turli millatga mansub 13 bolani asrab, voyaga yetkazdi.",
        "## Frontdagi jasorat",
        "O'zbekistonlik jangchilarning 280 nafari \"Sovet Ittifoqi Qahramoni\" unvoniga, 82 nafari uch darajali \"Slava\" ordeniga sazovor bo'ldi. Urushda 500 mingdan ortiq o'zbekistonlik halok bo'ldi, 60 mingdan ortig'i nogiron bo'lib qaytdi. Halok bo'lganlar orasida toshkentlik general-mayor Sobir Rahimov ham bor: u diviziyaga qo'mondonlik qilgan va 1945-yil 26-martda, urush tugashiga 45 kun qolganda, Polsha uchun janglarda halok bo'lgan.",
    ], [
        tf("Urushda O'zbekistondan 1,5 milliondan ortiq jangchi qatnashgan.", "T", "1 million 500 mingdan ortiq."),
        tf("O'zbekistonga ko'chirilganlarning hammasi kattalar bo'lgan.", "F", "Ulardan 200 mingi yetim bolalar edi."),
        tf("Shomahmudovlar oilasi 13 nafar bolani farzandlikka olgan.", "T", "Turli millatga mansub bolalarni."),
        tf("Sobir Rahimov urushdan keyin Toshkent shahri rahbari bo'lgan.", "F", "U 1945-yil 26-martda jangda halok bo'lgan."),
        mcq("O'zbekiston frontga nechta samolyot yetkazib bergan?", ["2100 ta", "280 ta", "1700 ta", "650 ta"], "2100 samolyot va 1700 dan ortiq motor."),
        mcq("Nechta o'zbekistonlik \"Sovet Ittifoqi Qahramoni\" bo'lgan?", ["280 nafar", "82 nafar", "13 nafar", "500 nafar"], "280 nafar."),
        mcq("Aholi mudofaa jamg'armasiga qancha oltin topshirgan?", ["55 kg ga yaqin", "650 kg", "5 tonna", "13 kg"], "55 kg ga yaqin tilla."),
        mcq("Urushda qancha o'zbekistonlik halok bo'lgan?", ["500 mingdan ortiq", "60 ming", "1,5 million", "200 ming"], "500 mingdan ortiq."),
    ], terms=[
        ("Front", "urush harakatlari bo'layotgan hudud"),
        ("Mudofaa jamg'armasi", "urush ehtiyojlari uchun to'plangan mablag'"),
        ("Bronepoyezd", "zirhli, qurollangan poyezd"),
    ], dates=[
        ("1941–1945-yillar", "O'zbekiston frontni ta'minladi"),
        ("1945-yil 26-mart", "General Sobir Rahimov halok bo'ldi"),
    ], people=[
        ("Sobir Rahimov", "general-mayor, Sovet Ittifoqi Qahramoni"),
        ("Shomahmudovlar oilasi", "13 yetimni asrab olgan toshkentlik oila"),
    ]),

    topic(42, "Bir yodgorlik tarixi", [
        "Urush yillarida dushman bosib olishi mumkin bo'lgan hududlardan bir milliondan ortiq kishi, shu jumladan 200 ming bola O'zbekistonga keltirildi. O'zbek xalqi ularni o'z farzandidek kutib oldi.",
        "## Kitobdagi bir hikoya",
        "Yozuvchi Rahmat Fayziyning \"Hazrati inson\" kitobida shunday voqea bor. Toshkent vokzaliga yetim bolalar olib kelinganda, maydon odamlar bilan to'lib ketadi. Mahkam aka va Bahriniso opa ham bitta bolani asrab olish niyatida keladi. Odamlar orasida turli millatdagi bolalarni bag'riga olish qarindoshga, do'stga mehr ko'rsatish bilan barobar ekani haqida gap boradi. Mahkam aka bolalar uyida Vitya ismli sepkilli bolani tanlab, uyiga olib ketadi. Vitya yo'lda poyezd bombardimon qilinib, do'sti halok bo'lganini aytib beradi. Uyda Bahriniso opa uni yuvintirib, ovqatlantiradi. Bola ularni \"dada\" va \"oyi\" deb atashga ruxsat so'raydi va uni hech qachon haydamasliklariga ishonch hosil qilgach, ularning bag'riga otiladi.",
        "Bu hikoya urush yetimlari hayotidan bir sahifa, xolos. Mahkam aka va Bahriniso opaga o'xshagan saxovatli insonlar juda ko'p bo'lgan, hech bir bola mehrdan chetda qolmagan.",
        "## \"Xalqlar do'stligi\" yodgorligi",
        "Toshkentdagi \"Xalqlar do'stligi\" maydonida o'zbek xalqining insonparvarligi ramzi bo'lgan yodgorlik o'rnatilgan. U 1942-yilda O'zbekistonga keltirilgan 13 yetimni farzandlikka olgan Shomahmudovlar oilasi sharafiga bunyod etilgan. Oila boshlig'i Shoahmad Shomahmudov (1890–1970) va uning rafiqasi Bahriniso Akramova (1903–1987) temirchilik artelida ishlagan. Ular bolalarga o'z familiyasini va o'zbekcha ismlar berib, turli millat farzandlarini bir oila qilib tarbiyalagan.",
    ], [
        tf("O'zbekistonga 200 ming bola ko'chirib keltirilgan.", "T", "Bir milliondan ortiq ko'chirilganlar orasida."),
        tf("\"Hazrati inson\" kitobini Abdulla Qodiriy yozgan.", "F", "Kitob muallifi — yozuvchi Rahmat Fayziy."),
        tf("Shomahmudovlar oilasi temirchilik artelida ishlagan.", "T", "Shoahmad Shomahmudov va Bahriniso Akramova."),
        tf("Vitya keyinchalik mashhur olim bo'lgan.", "N", "Vityaning keyingi hayoti haqida matnda ma'lumot yo'q."),
        mcq("Hikoyada Mahkam aka qaysi bolani asrab olgan?", ["Vitya", "Seryoja", "Vova", "Shuhrat"], "Sepkilli bola Vitya."),
        mcq("\"Xalqlar do'stligi\" yodgorligi kimlar sharafiga qurilgan?", ["Shomahmudovlar oilasi", "Sobir Rahimov", "Yo'ldosh Oxunboboyev", "Rahmat Fayziy"], "13 yetimni asragan Shomahmudovlar oilasi."),
        mcq("Shomahmudovlar asrab olgan bolalar qaysi yili keltirilgan?", ["1942-yilda", "1945-yilda", "1939-yilda", "1950-yilda"], "1942-yilda."),
        mcq("Shomahmudovlar asrab olgan bolalarga nima berishgan?", ["O'z familiyasi va o'zbekcha ism", "Faqat yotoqxona", "Harbiy unvon", "Yangi pasport va pul"], "O'z familiyasini va o'zbekcha ismlar berishgan."),
    ], terms=[
        ("Bag'rikenglik", "boshqalarni mehr bilan qabul qilish fazilati"),
        ("Artel", "hamkorlikdagi hunarmandlar birlashmasi"),
        ("Saxovat", "saxiylik, himmat"),
    ], dates=[
        ("1942-yil", "Shomahmudovlar 13 yetimni farzandlikka oldi"),
    ], people=[
        ("Shoahmad Shomahmudov", "13 yetimni asrab olgan temirchi (1890–1970)"),
        ("Bahriniso Akramova", "uning rafiqasi (1903–1987)"),
        ("Rahmat Fayziy", "yozuvchi, \"Hazrati inson\" muallifi"),
    ]),
]

CH10_TOPICS = [
    topic(43, "Birlashgan Millatlar Tashkiloti (BMT)", [
        "1945-yil avgustida, urush hali tugamagan paytda, AQSh o'z kuchini namoyish etish uchun Yaponiyaning Xirosima (6-avgust) va Nagasaki (9-avgust) shaharlariga atom bombasi tashladi. Atom bombasining zarb to'lqini binolarni ag'daradi, nurlanishi (radiatsiya) havo, suv va tuproqni uzoq yillar zaharlaydi, minglab odamlar halok bo'ladi.",
        "## Sadako hikoyasi",
        "Xirosima yaqinida yashagan Sadako Sasaki portlash paytida ikki yoshda edi. Tanasi kuymagan bo'lsa ham, to'qqiz yildan so'ng u nurlanish tufayli qon saratoniga chalindi. Yaponlar qog'ozdan ming dona turna yasagan bemor tuzaladi, deb ishonardi. Sadako turna yasashga kirishdi, ammo 644 tasini yasab ulgurdi. Sinfdoshlari qolgan 356 tasini yasab, uni turnalar bilan birga dafn etdi. Yapon bolalari uch yil pul yig'ib, Xirosimadagi Tinchlik xiyobonida \"Bolalar tinchlik haykali\"ni o'rnatdi.",
        "## BMTning tuzilishi",
        "Yangi urush avvalgisidan ham dahshatli bo'lishi mumkinligini tushungan davlat arboblari tinchlikni saqlovchi xalqaro tashkilot tuzishga ahd qildi. 1945-yil 24-oktabrda Birlashgan Millatlar Tashkiloti tuzildi. Uning maqsadlari: dunyoda tinchlikni ta'minlash, xalqlar do'stligini rivojlantirish, ocharchilik, kasallik va savodsizlikka qarshi birga kurashish, ekologik halokatning oldini olish, inson huquqlarini hurmat qilish.",
        "BMT qarorgohi Nyu-York shahrida, unga Bosh kotib rahbarlik qiladi. Tinchlikka xavf solgan vaziyatni BMT muhokama qilib, choralar ko'radi. Bugun 200 ga yaqin davlat BMT a'zosi. O'zbekiston 1992-yil 2-martda BMTga qabul qilinib, xalqaro hamjamiyatning teng huquqli a'zosiga aylandi.",
    ], [
        tf("Atom bombasi Xirosima va Nagasaki shaharlariga tashlangan.", "T", "1945-yil 6- va 9-avgustda."),
        tf("Sadako 1000 dona turnaning hammasini o'zi yasab ulgurgan.", "F", "U 644 tasini yasagan; qolgan 356 tasini sinfdoshlari yasagan."),
        tf("BMT qarorgohi Nyu-Yorkda joylashgan.", "T", "AQShning Nyu-York shahrida."),
        tf("BMTning birinchi Bosh kotibi yapon bo'lgan.", "N", "Bosh kotiblar haqida matnda ma'lumot yo'q."),
        mcq("BMT qachon tuzilgan?", ["1945-yil 24-oktabr", "1945-yil 9-may", "1946-yil 2-mart", "1992-yil 2-mart"], "1945-yil 24-oktabr."),
        mcq("O'zbekiston BMTga qachon qabul qilingan?", ["1992-yil 2-mart", "1991-yil 1-sentabr", "1945-yil 24-oktabr", "1994-yil"], "1992-yil 2-mart."),
        mcq("Sadako nima sababdan kasallangan?", ["Atom bombasi nurlanishidan", "Ochlikdan", "Yuqumli kasallikdan", "Jarohatdan"], "Nurlanish asorati — qon saratoni."),
        mcq("Quyidagilardan qaysi biri BMT maqsadlariga kirmaydi?", ["Yangi mustamlakalar tashkil etish", "Tinchlikni ta'minlash", "Savodsizlikka qarshi kurash", "Inson huquqlarini hurmat qilish"], "BMT tinchlik va hamkorlik uchun tuzilgan."),
    ], terms=[
        ("Atom bombasi", "eng dahshatli ommaviy qirg'in quroli"),
        ("Radiatsiya", "atom portlashidan tarqaladigan zararli nur"),
        ("Bosh kotib", "BMT rahbari"),
    ], dates=[
        ("1945-yil 6- va 9-avgust", "Xirosima va Nagasakiga atom bombasi tashlandi"),
        ("1945-yil 24-oktabr", "BMT tuzildi"),
        ("1992-yil 2-mart", "O'zbekiston BMTga qabul qilindi"),
    ], people=[
        ("Sadako Sasaki", "atom bombasi qurboni bo'lgan yapon qizchasi"),
    ]),

    topic(44, "BMT va dunyo bolalari", [
        "BMT dunyo bolalari haqida ham g'amxo'rlik qiladi. Urushning bolalarga solgan fojialarini yengillatish uchun 1946-yilda Bolalarga yordam ko'rsatish xalqaro jamg'armasi — YUNISEF tuzildi. U avval urushdan eng ko'p jabr ko'rgan Yevropa bolalariga, keyin Osiyo, Afrika va Janubiy Amerika bolalariga yordam bera boshladi. 1965-yilda YUNISEF Nobel tinchlik mukofoti bilan taqdirlandi.",
        "## YUNISEF ishi",
        "Ko'p mamlakatlarda bolalar o'limi yuqori, millionlab bolalar to'yib ovqatlanmaydi, 130 milliondan ortiq bola maktabga bormaydi. Shuning uchun YUNISEF bolalarni xavfli kasalliklarga qarshi emlaydi, toza ichimlik suvi bilan ta'minlaydi, ochlik va savodsizlikka qarshi kurashadi, ko'zi ojiz bo'lib qolishga olib keluvchi A vitamini tanqisligining oldini oladi. U har yili 3 million bolaning hayotini saqlab qoladi. Tashkilotga 140 dan ortiq davlat a'zo, O'zbekiston 1994-yilda qo'shilgan.",
        "## Bola huquqlari",
        "1989-yilda BMT \"Bola huquqlari to'g'risida\"gi konvensiyani qabul qildi: 18 yoshgacha bo'lgan har kim bola hisoblanadi; davlatlar bolalarning yashashi, sog'lom o'sishi va ta'lim olishini ta'minlashi shart; bolalarni arzon ishchi kuchi sifatida ishlatish va askarlikka olish taqiqlanadi. O'zbekiston ham konvensiyaga qo'shilgan va 2007-yilda \"Bola huquqlarining kafolatlari to'g'risida\"gi qonunni qabul qilgan.",
        "## Tabrik xatlari",
        "YUNISEF mablag'i a'zo davlatlar badali, xayriya va tabrik ochiqxatlari sotuvidan yig'iladi. Bu an'ana 1949-yilda boshlangan: yordam olgan chexiyalik yetti yoshli Yitka Samkova jamg'armaga minnatdorlik bildirib rangli rasm chizgan. Rasmlar xodimlarga shunchalik yoqqanki, ular asosida ochiqxatlar chiqarib, butun dunyoda sota boshlashgan.",
    ], [
        tf("YUNISEF 1946-yilda tuzilgan.", "T", "Bolalarga yordam ko'rsatish xalqaro jamg'armasi sifatida."),
        tf("Konvensiyaga ko'ra 16 yoshgacha bo'lganlar bola hisoblanadi.", "F", "18 yoshgacha bo'lgan fuqarolar bola hisoblanadi."),
        tf("YUNISEF 1965-yilda Nobel mukofotini olgan.", "T", "Dunyo bolalariga ko'rsatgan yordami uchun."),
        tf("Yitka Samkova keyinchalik YUNISEF rahbari bo'lgan.", "N", "Bu haqda matnda ma'lumot yo'q."),
        mcq("O'zbekiston YUNISEFga qachon a'zo bo'lgan?", ["1994-yilda", "1992-yilda", "1989-yilda", "2007-yilda"], "1994-yilda."),
        mcq("\"Bola huquqlari to'g'risida\"gi konvensiya qachon qabul qilingan?", ["1989-yilda", "1946-yilda", "1965-yilda", "2007-yilda"], "1989-yilda BMT tomonidan."),
        mcq("YUNISEF har yili nechta bolaning hayotini saqlab qoladi?", ["3 million", "130 million", "140 ming", "1 million"], "Yiliga 3 million bola."),
        mcq("Tabrik ochiqxatlari an'anasi kimning rasmlaridan boshlangan?", ["Yitka Samkova", "Sadako Sasaki", "Tidzuko", "Bahriniso Akramova"], "Chexiyalik 7 yoshli Yitka Samkova."),
    ], terms=[
        ("Vaksina", "kasallikdan himoyalanish uchun emlashda ishlatiladigan dori"),
        ("Jamg'arma", "muayyan maqsadda yordam beruvchi tashkilot"),
        ("Konvensiya", "maxsus masala bo'yicha xalqaro shartnoma"),
    ], dates=[
        ("1946-yil", "YUNISEF tuzildi"),
        ("1949-yil", "Tabrik ochiqxatlari an'anasi boshlandi"),
        ("1965-yil", "YUNISEF Nobel mukofotini oldi"),
        ("1989-yil", "Bola huquqlari konvensiyasi qabul qilindi"),
    ], people=[
        ("Yitka Samkova", "chexiyalik qizcha, ilk YUNISEF ochiqxatlari rasmlari muallifi"),
    ]),
]

CHAPTERS = [(CH9, CH9_TOPICS), (CH10, CH10_TOPICS)]
