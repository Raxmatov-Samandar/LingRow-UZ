"""5-sinf «Tarixdan hikoyalar» — V bob (17–22-mavzular). Matn o'z so'zlarimiz bilan."""
from helpers import mcq, tf, topic

CHAPTER = "V bob. Savdo va aloqa"

TOPICS = [
    topic(17, "Tangalar — tarix guvohi", [
        "Pul ming yillar davomida ayirboshlash vositasi bo'lib xizmat qilib kelmoqda, ammo u har doim bo'lmagan. Dastlab odamlar kerakli narsalarning hammasini o'zlari ishlab chiqargan. Chorvachilik va hunarmandchilik dehqonchilikdan ajralib chiqqach, mahsulotlarni ayirboshlash boshlandi. Savdo kengaygan sari pulga ehtiyoj tug'ildi va mis, kumush, oltindan yasalgan ilk pul — tanga paydo bo'ldi. \"Tanga\" so'zi turkiy \"tamg'a\"dan olingan.",
        "## Ilk tangalar",
        "Arxeologlar aniqlashicha, tanga birinchi marta miloddan avvalgi VIII–VII asrlarda Osiyodagi Lidiya davlatida zarb etilgan. Lidiyaning oltin tangasi \"starter\" deb atalgan; uning bir tomonida lidiyaliklar muqaddas sanagan tulki — bosh xudo Bassareyning ramzi tasvirlangan. Eron podshosi Doro I davrida mashhur \"darik\" tangasi chiqarilgan, har biri 8,4 gramm sof oltindan yasalgan.",
        "## Tanga nimani so'zlab beradi?",
        "Birinchidan, tanganing metali uni zarb etgan davlatning yer osti boyliklari haqida xabar beradi. Ikkinchidan, og'irligi va zarb usuli o'sha davr hunarmandchiligi sifatini ko'rsatadi. Uchinchidan, tangada davlat nomi, hukmdor ismi va hukmronlik yillari yozilgan bo'ladi. To'rtinchidan, tanga qaysi mamlakatlarda topilganiga qarab davlatning savdo aloqalarini aniqlash mumkin.",
        "## O'zbekiston tangalari",
        "O'zbekistonning pul birligi — so'm 1994-yil 1-iyuldan muomalaga kiritilgan. 10, 25 va 50 so'mlik tangalarning bir tomonida qiymati, ikkinchi tomonida \"O'zbekiston Respublikasi\" yozuvi va davlat gerbi tasvirlangan. Yubiley tangalari ham chiqarilgan: 1996-yilda Amir Temur tavalludining 660 yilligiga, 2009-yilda Toshkentning 2200 yilligiga bag'ishlangan 100 so'mlik tangalar.",
    ], [
        tf("Ilk tangalar Lidiya davlatida zarb etilgan.", "T", "Mil. avv. VIII–VII asrlarda Lidiyada."),
        tf("\"Darik\" tangasi kumushdan yasalgan.", "F", "Darik — 8,4 gramm sof oltindan."),
        tf("So'm 1994-yil 1-iyuldan muomalaga kiritilgan.", "T", "O'zbekiston milliy valyutasi shu kuni joriy etilgan."),
        tf("Lidiya tangalari Samarqand atrofida ham ko'plab topilgan.", "N", "Bunday ma'lumot matnda yo'q."),
        mcq("\"Tanga\" so'zi qaysi so'zdan olingan?", ["Turkiy \"tamg'a\" so'zidan", "Arabcha \"dinor\" so'zidan", "Forscha \"darik\" so'zidan", "Yunoncha \"starter\" so'zidan"], "Tanga — turkiy \"tamg'a\"dan."),
        mcq("Lidiya tangasida qaysi hayvon tasvirlangan?", ["Tulki", "Sher", "Burgut", "Ot"], "Tulki — bosh xudo Bassareyning ramzi."),
        mcq("Tanga topilgan joyiga qarab nimani aniqlash mumkin?", ["Davlatning savdo aloqalarini", "Hukmdorning bo'yini", "Xalq tilini", "Ob-havoni"], "Tanga qaysi mamlakatlarda topilsa, shular bilan savdo bo'lgan."),
        mcq("2009-yilda chiqarilgan 100 so'mlik tanga nimaga bag'ishlangan?", ["Toshkentning 2200 yilligiga", "Amir Temurning 660 yilligiga", "Mustaqillikning 18 yilligiga", "Samarqandning 2750 yilligiga"], "2009-yil — Toshkentning 2200 yilligi."),
    ], terms=[
        ("Tanga", "ramzlar tushirilgan, ma'lum og'irlik va qiymatdagi metall pul"),
        ("Starter", "Lidiyaning oltin tangasi"),
        ("Darik", "Doro I davridagi oltin tanga"),
        ("Yubiley", "voqea yoki shaxsning yoshini tantanali nishonlash"),
    ], dates=[
        ("Mil. avv. VIII–VII asrlar", "Lidiyada ilk tangalar"),
        ("1994-yil 1-iyul", "So'm muomalaga kiritildi"),
    ], people=[
        ("Doro I", "Eron podshosi, \"darik\" tangasini joriy etgan"),
    ]),

    topic(18, "Savdo yo'llari", [
        "Savdo har doim odamlar hayotida va davlat iqtisodida muhim o'rin tutgan. Shu sababli qadimda ham katta savdo yo'llari ochilgan. Hududidan karvonlar o'tadigan mamlakatlar yo'l bo'yida savdogarlar uchun qulayliklar yaratgan, ularning va mollarining xavfsizligini ta'minlagan.",
        "## La'l yo'li va Shoh yo'li",
        "Eng qadimgi karvon yo'llaridan biri — \"La'l yo'li\", u miloddan avvalgi 3–2-ming yilliklarda ochilgan. Nomi bu yo'ldan qimmatbaho la'l (lojuvard) toshi tashilganidan kelib chiqqan. Yo'l Pomirdan boshlanib, Eron, Mesopotamiya va Misrgacha borgan; la'l buyumlari hatto Misr ehromlaridan topilgan. \"Shoh yo'li\"ga Eron shohi Doro I asos solgan. Uning bir tarmog'i O'rtayer dengizi bo'yidagi shaharlarni Eron bilan, ikkinchisi Eron va Baqtriya orqali Oltoy va Hindiston bilan bog'lagan.",
        "## Buyuk Ipak yo'li",
        "Uzunligi 12 000 km bo'lgan Buyuk Ipak yo'li miloddan avvalgi II asrda ochilgan. U Xitoydagi Sian shahridan boshlangan. Bir yo'nalish Samarqandgacha kelib, u yerda ikkiga bo'lingan: biri Eron orqali O'rtayer dengizigacha, ikkinchisi Shimoliy Kavkaz orqali Qora dengizgacha borgan. Boshqa yo'nalish Pomir va Tyan-Shan orqali Afg'oniston va Hindistonga olib chiqqan.",
        "\"Buyuk\" so'zi yo'lning juda uzunligi va ko'plab xalqlar taqdiriga ta'sirini, \"Ipak\" esa asosan ipak savdosiga xizmat qilganini bildiradi. O'sha paytda Yevropa ipakni bilmagan; ajdodlarimiz va xitoyliklar to'qigan ipak matolar yevropaliklarni hayratga solgan, ba'zan ipak o'rami pul o'rnida ham ishlatilgan. Hukmdorlar yo'l bo'yida bekat va karvonsaroylar qurdirgan, savdogarlar to'lagan boj xazinaga katta daromad keltirgan. Buyuk Ipak yo'li o'n yetti asr davomida xalqlarga xizmat qilgan va faqat savdo emas, madaniy aloqalar yo'li ham bo'lgan.",
    ], [
        tf("La'l yo'li Pomirdan boshlangan.", "T", "Pomirdan Eron, Mesopotamiya, Misrgacha."),
        tf("Buyuk Ipak yo'li miloddan keyingi II asrda ochilgan.", "F", "U miloddan avvalgi II asrda ochilgan."),
        tf("Buyuk Ipak yo'li faqat savdo uchun xizmat qilgan.", "F", "U madaniy va davlatlararo aloqalar yo'li ham bo'lgan."),
        tf("Buyuk Ipak yo'lida eng ko'p ot va tuyalar sotilgan.", "N", "Matnda asosiy mahsulot sifatida ipak aytilgan, ot-tuya savdosi haqida gap yo'q."),
        mcq("Buyuk Ipak yo'lining uzunligi qancha bo'lgan?", ["12 000 km", "1 200 km", "120 000 km", "5 000 km"], "12 000 km."),
        mcq("\"Shoh yo'li\"ga kim asos solgan?", ["Eron shohi Doro I", "Makedoniyalik Aleksandr", "Sin Shi Xuandi", "Navuxodonosor II"], "Doro I."),
        mcq("Buyuk Ipak yo'li qaysi shahardan boshlangan?", ["Sian", "Samarqand", "Bobil", "Memfis"], "Xitoydagi Sian shahridan."),
        mcq("Buyuk Ipak yo'li necha asr xizmat qilgan?", ["17 asr", "7 asr", "27 asr", "3 asr"], "O'n yetti asr davomida."),
    ], terms=[
        ("La'l (lojuvard)", "qimmatbaho ko'k tosh"),
        ("Karvonsaroy", "savdo yo'li bo'yidagi mehmonxona va omborxona"),
        ("Boj", "savdogarlardan olinadigan yig'im"),
    ], dates=[
        ("Mil. avv. 3–2-ming yilliklar", "La'l yo'li ochildi"),
        ("Mil. avv. II asr", "Buyuk Ipak yo'li ochildi"),
    ], people=[
        ("Doro I", "Eron shohi, \"Shoh yo'li\" asoschisi"),
    ]),

    topic(19, "Yangi dengiz savdo yo'llarining ochilishi", [
        "XV asr oxiri — XVI asr boshida Yevropada yangi dengiz yo'llariga katta ehtiyoj tug'ildi. Birinchidan, tovar ishlab chiqarish tez o'sib, xomashyoga talab oshdi, Yevropaning o'zida esa xomashyo yetishmasdi. Ikkinchidan, yevropaliklar boshqa o'lkalarning oltin-kumushi va boyliklariga intilardi. Buyuk Ipak yo'li va O'rtayer dengizi orqali o'tadigan yo'llar esa Yevropaning raqibi — Usmonlilar davlati (Turkiya) nazoratida edi.",
        "## Yevropaliklarning imkoniyatlari",
        "Yevropada mustahkam kemalar va zamonaviy qurollar bor edi, dengizchilar kompas va astrolyabiyadan foydalanishni bilardi. Yangi yo'llar ochishda Portugaliya va Ispaniya dengizchilari tashabbuskor bo'ldi.",
        "## Amerikaning kashf etilishi",
        "Ispaniya qirolligi xizmatidagi admiral Xristofor Kolumb Atlantika okeani orqali Hindistonga yo'l ochishni maqsad qildi. 1492-yil yozida uning 3 kemasi yo'lga chiqdi va oktabrda quruqlikka yetib keldi. Kolumb Hindistonga keldim deb o'yladi, aslida u yangi qit'a — Amerikani kashf etgan edi. 1492-yil 12-oktabr Amerika kashf etilgan sana sifatida tarixga kirdi, ochilgan yerlar Ispaniya mulkiga aylandi.",
        "## Keyingi kashfiyotlar va jahon savdosi",
        "1498-yilda portugal sayyohi Vasko da Gama Hindistonga dengiz yo'lini ochdi. Keyinchalik Avstraliya (Janubiy Yer) ham kashf etildi. Avval noma'lum bo'lgan yerlarni topish geografik kashfiyotlar deyiladi. Ular tufayli jahon savdosi vujudga keldi. Muhim dengiz yo'llari ustida joylashgan Angliya jahon savdosida yetakchilikka erishdi, London esa yirik port shaharga aylandi.",
    ], [
        tf("Kolumb Ispaniya qirolligi xizmatida bo'lgan.", "T", "Ochilgan yerlar Ispaniya mulkiga aylangan."),
        tf("Kolumb o'zi kashf etgan yerni Amerika ekanini darhol bilgan.", "F", "U Hindistonga yetib keldim deb o'ylagan."),
        tf("O'rtayer dengizi yo'llari Usmonlilar nazoratida bo'lgan.", "T", "Shu sabab bu yo'llar yevropaliklar uchun xatarli edi."),
        tf("Kolumbning kemalarida 300 dan ortiq dengizchi bo'lgan.", "N", "Dengizchilar soni matnda aytilmagan."),
        mcq("Amerika qachon kashf etilgan?", ["1492-yil 12-oktabr", "1498-yil 20-may", "1453-yil 29-may", "1519-yil 20-sentabr"], "1492-yil 12-oktabr."),
        mcq("Hindistonga dengiz yo'lini kim ochgan?", ["Vasko da Gama", "Xristofor Kolumb", "Martin Bexaym", "Jak Iv Kusto"], "1498-yilda portugal sayyohi Vasko da Gama."),
        mcq("Kolumb ekspeditsiyasida nechta kema bo'lgan?", ["3 ta", "5 ta", "1 ta", "12 ta"], "Uchta kema."),
        mcq("Geografik kashfiyotlardan keyin jahon savdosida qaysi davlat yetakchilikka erishgan?", ["Angliya", "Usmonlilar davlati", "Xitoy", "Misr"], "Muhim dengiz yo'llari ustidagi Angliya."),
    ], terms=[
        ("Geografik kashfiyot", "avval noma'lum bo'lgan yerlarni izlab topish"),
        ("Admiral", "harbiy dengiz floti qo'mondonining oliy unvoni"),
        ("Astrolyabiya", "joy, vaqt va yulduzlar holatini aniqlash asbobi"),
        ("Kompas", "mili doim shimolni ko'rsatadigan asbob"),
        ("Port", "kema to'xtaydigan, yuk ortiladigan jihozlangan qirg'oq"),
    ], dates=[
        ("1492-yil 12-oktabr", "Amerika kashf etildi"),
        ("1498-yil", "Vasko da Gama Hindistonga dengiz yo'lini ochdi"),
    ], people=[
        ("Xristofor Kolumb", "admiral, Amerikani kashf etgan"),
        ("Vasko da Gama", "portugal sayyohi"),
    ]),

    topic(20, "Ishlab chiqarish texnikasining paydo bo'lishi", [
        "Ishlab chiqarish texnikasi (mashina) — inson mehnatini yengillashtiradigan va unumdorlikni ko'p marta oshiradigan qurollar. Uning oddiy qurollardan farqi shundaki, u qo'l mehnatini keskin kamaytiradi yoki butunlay almashtiradi. Motiga, omoch, plug, charxpalak, urchuq, charx, to'quv dastgohi va shamol tegirmoni — shunday texnika sari qo'yilgan ilk qadamlar edi.",
        "## Nima uchun Angliyada?",
        "Sanoat — texnika yordamida xomashyodan tayyor mahsulot chiqaradigan soha. Sanoatda texnika XVIII asrda birinchi bo'lib Angliyada keng qo'llanila boshladi. Angliyada ishlab chiqarish tez o'sardi, katta harbiy va savdo floti bor edi, tovarlar chet elga ko'plab sotilardi. Bosib olingan o'lkalar xomashyo berardi. Natijada ingliz sarmoyadorlari fabrikalar qurib, ilg'or texnika o'rnatishga yetarli mablag' to'pladi.",
        "## To'qimachilikdagi ixtirolar",
        "Ixtirolar to'qimachilikdan boshlandi. 1733-yilda Jon Key to'quv dastgohini takomillashtirdi: endi o'rmak oyoq bilan bosiladigan qurilma yordamida o'tkazilar, unumdorlik ikki baravar oshdi. Jeyms Xargrivs bir vaqtda 15–18 yigirgich ishlaydigan mexanik urchuq yaratib, uni qizining nomi bilan \"Jenni\" deb atadi. Edmund Kartrayt mexanik to'quv texnikasini ixtiro qildi — u unumdorlikni 40 baravar oshirdi.",
        "## Bug' mashinasi",
        "Benzin va gaz hali ishlatilmagan davrda Jeyms Uatt bug' bilan harakatlanadigan dvigatel — bug' mashinasini yaratdi. Bug' suvni qaynatib olinadi. Endi yigiruv va to'quv mashinalari shu dvigatel bilan ishlay boshladi. Bug' mashinasi keyinchalik transport uchun dvigatellar yaratilishiga turtki berdi. XVIII asrdagi bu ixtirolar Angliyani dunyoning eng rivojlangan davlatiga aylantirdi.",
    ], [
        tf("Sanoatda texnika birinchi bo'lib Angliyada keng qo'llanilgan.", "T", "XVIII asrda Angliyada."),
        tf("\"Jenni\" mexanik urchug'ini Jeyms Uatt ixtiro qilgan.", "F", "\"Jenni\"ni Jeyms Xargrivs yaratgan; Uatt — bug' mashinasini."),
        tf("Ixtirolar dastlab to'qimachilik sohasida boshlangan.", "T", "Sifatli matoga talab oshgani sabab."),
        tf("Jon Key o'z ixtirosi uchun qirol mukofotini olgan.", "N", "Mukofot haqida matnda gap yo'q."),
        mcq("Edmund Kartrayt ixtirosi unumdorlikni necha baravar oshirgan?", ["40 baravar", "2 baravar", "15 baravar", "100 baravar"], "Mexanik to'quv texnikasi — 40 baravar."),
        mcq("Jon Key qaysi yili to'quv dastgohini ixtiro qilgan?", ["1733-yilda", "1807-yilda", "1876-yilda", "1492-yilda"], "1733-yilda."),
        mcq("Jeyms Uatt yaratgan dvigatel nima bilan harakatlangan?", ["Bug' bilan", "Benzin bilan", "Gaz bilan", "Elektr bilan"], "Benzin va gaz hali ishlatilmagani uchun — bug' bilan."),
        mcq("Xargrivs o'z ixtirosini kimning nomi bilan atagan?", ["Qizining", "Onasining", "Qirolichaning", "Shahrining"], "Qizining nomi bilan — \"Jenni\"."),
    ], terms=[
        ("Ishlab chiqarish texnikasi", "mehnatni yengillashtiradigan va unumdorlikni oshiradigan mashina"),
        ("Sanoat", "texnika yordamida xomashyodan tayyor mahsulot chiqaradigan soha"),
        ("Fabrika", "uskunalar bilan mahsulot ishlab chiqaradigan korxona"),
        ("Bug'", "suvning gaz holati"),
    ], dates=[
        ("XVIII asr", "Angliyada sanoat texnikasi joriy etildi"),
        ("1733-yil", "Jon Key to'quv dastgohini yaratdi"),
    ], people=[
        ("Jon Key", "to'quv dastgohi ixtirochisi"),
        ("Jeyms Xargrivs", "\"Jenni\" mexanik urchug'i muallifi"),
        ("Edmund Kartrayt", "mexanik to'quv texnikasi ixtirochisi"),
        ("Jeyms Uatt", "bug' mashinasini yaratgan ixtirochi"),
    ]),

    topic(21, "Transport vositalarining ixtiro etilishi", [
        "Ixtirochilar bug' mashinasini boshqa sohalarda ham qo'llashga intildi. 1807-yilda amerikalik mexanik Robert Fulton eshkakli charxlari bo'lgan, bug' bilan yuradigan birinchi paroxodni qurdi. Uning uzunligi 40,5 metr, eni 5,5 metr bo'lib, soatiga 8 km tezlikda suzgan. Yelkanli kemalar faqat shamol bo'lsa suzardi, paroxod esa shamolga qarshi ham yura olardi.",
        "## Okean orqali",
        "Paroxodlar takomillashib, tez orada birinchi marta Atlantika okeanini 26 kunda kesib o'tib, Yevropadan Amerikaga yetib bordi. Kolumb esa yelkanli kemalarda bu yo'lni 70 kunda bosib o'tgan edi.",
        "## Parovoz va temiryo'llar",
        "1814-yilda ingliz ixtirochisi Jorj Stefenson soatiga 10 km yuradigan va 8 ta vagonni torta oladigan birinchi parovozni yaratdi. U birinchi parovozini \"Blyuxer\", takomillashganini esa \"Raketa\" deb atagan. 1825-yilda Stefenson temiryo'l qurdi, to'rt yildan so'ng Manchester va Liverpul orasida yangi yo'l yotqizdi. Keyinroq Londonni Istanbul bilan bog'lagan birinchi xalqaro temiryo'l qurildi.",
        "## Samolyot",
        "Darslikda ko'rsatilishicha, 1885-yilda rus olimi Aleksandr Mojayskiy ikkita bug' dvigatelli samolyot yaratgan. 1902-yilda amerikalik aka-uka Uilber va Orvill Raytlar yonilg'i bilan ishlaydigan samolyot yaratdi. 1903-yilda ular 3 metr balandlikda birinchi parvozni amalga oshirdi: u 12 soniya davom etib, 30 metr masofani bosib o'tdi. Bu ham uchib, ham qo'ngan birinchi haqiqiy parvoz edi. 1913-yilda Igor Sikorskiy to'rt dvigatelli \"Rus pahlavoni\" samolyotini yaratdi. Bugun samolyotlar, jumladan \"O'zbekiston havo yo'llari\" samolyotlari millionlab yo'lovchi va yuk tashiydi.",
    ], [
        tf("Birinchi paroxodni Robert Fulton qurgan.", "T", "1807-yilda amerikalik mexanik R. Fulton."),
        tf("Paroxod Atlantika okeanini Kolumbdan sekinroq kesib o'tgan.", "F", "Paroxod — 26 kunda, Kolumb — 70 kunda."),
        tf("Raytlarning birinchi parvozi 12 soniya davom etgan.", "T", "3 metr balandlikda, 30 metr masofa."),
        tf("Stefenson parovozi Toshkentga ham olib kelingan.", "N", "Bu haqda matnda ma'lumot yo'q."),
        mcq("Birinchi parovozni kim yaratgan?", ["Jorj Stefenson", "Robert Fulton", "Jeyms Uatt", "Igor Sikorskiy"], "1814-yilda Jorj Stefenson."),
        mcq("Manchester va Liverpul orasidagi temiryo'l qaysi davlatda?", ["Angliyada", "AQShda", "Fransiyada", "Rossiyada"], "Ikkala shahar ham Angliyada."),
        mcq("Aka-uka Raytlar birinchi parvozni qachon amalga oshirgan?", ["1903-yilda", "1885-yilda", "1913-yilda", "1807-yilda"], "1903-yilda."),
        mcq("Fulton paroxodi soatiga qancha tezlikda suzgan?", ["8 km", "80 km", "10 km", "60 km"], "Dastlab soatiga 8 km."),
    ], terms=[
        ("Paroxod", "bug' dvigatelli kema"),
        ("Parovoz", "bug' dvigatelli, vagon tortadigan mashina"),
        ("Vagon", "temiryo'lda yuk va yo'lovchi tashiydigan g'ildirakli qurilma"),
        ("Konstruktor", "mashina va inshoot loyihasini tuzuvchi mutaxassis"),
    ], dates=[
        ("1807-yil", "R. Fulton birinchi paroxodni qurdi"),
        ("1814-yil", "J. Stefenson birinchi parovozni yaratdi"),
        ("1903-yil", "Raytlarning birinchi parvozi"),
    ], people=[
        ("Robert Fulton", "amerikalik mexanik, paroxod yaratuvchisi"),
        ("Jorj Stefenson", "ingliz ixtirochisi, parovoz va temiryo'l quruvchisi"),
        ("Uilber va Orvill Raytlar", "amerikalik aka-uka, samolyot yaratuvchilari"),
    ]),

    topic(22, "Aloqa vositalarining ixtiro etilishi", [
        "Telegraf — xabarni uzoq masofaga yozuv shaklida tez uzatadigan qurilma. 1837-yilda amerikalik olim Semyuel Morze shunday qurilma va unga maxsus alifbo yaratdi. \"Morze alifbosi\"da harflar o'rniga nuqta va tire ishlatiladi. Bu alifbo ko'p yillar xizmat qildi va hozir ham dengizda halokat xabarini berishda qo'llaniladi.",
        "## SOS signali",
        "Halokatga uchragan kema Morze alifbosida \"uchta nuqta, uchta tire, uchta nuqta\" — SOS signalini yuboradi. Uni qabul qilgan kema yoki qirg'oqdagi qutqaruvchilar darhol yordamga shoshiladi. Xalqaro qoidaga ko'ra, halokat xabarlarini eshitish uchun har 5 daqiqada \"radiosukunat\" vaqti belgilangan. Bugungi qulay aloqa vositalaridan yana biri — faks: u matn, jadval va rasmlarni telefon tarmog'i orqali asl ko'rinishida yetkazadi.",
        "## Telefon",
        "Bugun deyarli har bir oilada uyali telefon bor. Uning o'tmishdoshi — simli telefonni 1876-yilda Angliyada tug'ilib, Amerikada yashagan Aleksandr Bell yaratgan. Keyin boshqa ixtirochilar uni takomillashtirgan.",
        "## Radio",
        "Darslikka ko'ra, dunyoda birinchi radioni rus olimi Aleksandr Popov 1895-yilda ixtiro qilgan va o'sha yili 7-mayda Peterburgda namoyish etgan. U xabarni avval 250 metrga, keyin 45 km ga, nihoyat 150 km ga uzatishga erishgan. Radioga sim kerak emas; radioto'lqinlar soniyasiga 300 ming km tezlikda tarqaladi. Televizor ko'rsatuvlari ham radioto'lqinlar orqali keladi, samolyotlar va kosmik raketalar bilan aloqa ham radio orqali ushlab turiladi.",
    ], [
        tf("Morze alifbosida harflar nuqta va tire bilan ifodalanadi.", "T", "Harflar o'rniga nuqta va tire."),
        tf("Telefonni 1837-yilda Semyuel Morze ixtiro qilgan.", "F", "Morze 1837-yilda telegrafni yaratgan; telefonni 1876-yilda Aleksandr Bell yaratgan."),
        tf("Radioto'lqinlar soniyasiga 300 ming km tezlikda tarqaladi.", "T", "Matnda shunday deyilgan."),
        tf("Birinchi faks apparati Yaponiyada yaratilgan.", "N", "Faks qayerda yaratilgani matnda aytilmagan."),
        mcq("SOS signali Morze alifbosida qanday beriladi?", ["Uch nuqta, uch tire, uch nuqta", "Uch tire, uch nuqta, uch tire", "Bitta nuqta va bitta tire", "Olti nuqta"], "··· — — — ···"),
        mcq("Halokat xabarini eshitish uchun \"radiosukunat\" qancha vaqtda bir belgilangan?", ["Har 5 daqiqada", "Har soatda", "Har 30 soniyada", "Kuniga bir marta"], "Har 5 daqiqada."),
        mcq("Popov radiosini qaysi shaharda namoyish qilgan?", ["Peterburgda", "Moskvada", "Londonda", "Nyu-Yorkda"], "1895-yil 7-mayda Peterburgda."),
        mcq("Aleksandr Bell qaysi qurilmani yaratgan?", ["Telefonni", "Telegrafni", "Radioni", "Faksni"], "1876-yilda simli telefonni."),
    ], terms=[
        ("Telegraf", "xabarni yozuv shaklida uzoqqa tez uzatuvchi qurilma"),
        ("Faks", "matn va rasm tasvirini telefon tarmog'i orqali uzatish"),
        ("Radio", "xabarni radioto'lqinlar orqali simsiz uzatuvchi qurilma"),
        ("SOS", "dengizdagi halokat signali"),
    ], dates=[
        ("1837-yil", "S. Morze telegraf va maxsus alifbo yaratdi"),
        ("1876-yil", "A. Bell telefonni yaratdi"),
        ("1895-yil 7-may", "A. Popov radioni namoyish etdi"),
    ], people=[
        ("Semyuel Morze", "amerikalik olim, telegraf va Morze alifbosi muallifi"),
        ("Aleksandr Bell", "telefon ixtirochisi"),
        ("Aleksandr Popov", "rus olimi, radio ixtirochisi"),
    ]),
]
