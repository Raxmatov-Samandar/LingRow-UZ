"""11-sinf «Jahon tarixi» (2018) — 15–20-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Rajiv Gandi 1991-yilda o'ldirilganda sobiq bosh vazir edi (darslikda «bosh vazir»).
- Hindistonda 2000-yilda tuzilgan uch shtat (Chhattisgarh, Uttarakhand, Jharkhand) turli hududlarda joylashgan (darslikda «shimoli-g'arb»).
- Vyetnamda islohotlar — «Doy moy» 1986-yilda boshlangan (darslikda 1991).
- Xitoyda «bitta oila — bitta farzand» siyosati 2016-yildan bekor qilingan.
- Yaponiyada 2009–2012-yillarda hokimiyatda Demokratik partiya bo'lgan (darslikda LDP uzluksiz deyilgan).
- Turkiyada prezidentni xalq saylashi haqidagi referendum 2007-yilda o'tgan; Demokratik so'l partiya 1999-yilda g'olib chiqqan (darslikda 2000).
"""
from helpers import mcq, tf, topic

CHAPTER = "2-bob. 1991–2017-yillarda dunyo mamlakatlari"

TEXT = {
    15: [
        "## Modernizatsiya qiyinchiliklari",
        "Osiyo, Afrika va Lotin Amerikasi davlatlari eski an'anaviy jamiyatdan zamonaviyga o'tishga intildi. SSSR tarqalgach, undan yordam olgan Vyetnam, Kuba, Angola va boshqalar og'ir ahvolda qoldi. Aholi tez ko'paydi, oziq-ovqat va ish yetishmadi. Boylar bilan kambag'allar orasidagi farq katta bo'lib qoldi.",
        "## Janubiy Osiyo",
        "Hindiston, Pokiston, Indoneziya va Tailand ehtiyotkorlik bilan islohot qildi. Davlat muhim sohalarga mablag' ajratdi, chet el sarmoyasini jalb qildi. Katta zamonaviy shaharlar va ilmiy markazlar paydo bo'ldi. Ammo ko'p kattalar o'qish va yozishni bilmas edi.",
        "## Musulmon mamlakatlari",
        "1979-yilgi Eron inqilobi ko'p davlatlarga ta'sir qildi. Ba'zi mutaassib guruhlar maqsadiga terror bilan yetishni tanladi. Usoma bin Lodin tuzgan tashkilot dunyoda hujumlar uyushtirdi. Islom dinining o'zi esa tinchlikka chaqiradi, shuning uchun uni terrorchilardan ajratish muhim.",
        "## Iroq va Liviyadan keyin",
        "Iroq va Liviyada hokimiyat tashqi harbiy kuch aralashuvi bilan ag'darildi. Bo'shliqdan terrorchi guruhlar foydalandi. Iroq, Suriya va Liviya urush ichida qoldi.",
        "## Lotin Amerikasi",
        "XX asr oxirida bu yerda harbiy diktaturalar o'rniga saylangan hukumatlar keldi. 1990-yillardagi neoliberal islohotlar ko'p odamni qashshoqlashtirdi. Shundan keyin qator davlatlarda so'l kuchlar saylovda yutdi. Bu jarayon \"so'l burilish\" deb ataldi.",
    ],
    16: [
        "## Islohotlarning davomi",
        "Xitoyda hokimiyatni yagona Kommunistik partiya boshqaradi. 1989-yilda Tyananmen maydonidagi talabalar namoyishi kuch bilan bostirildi. 1992-yilda Den Syaopin janubiy viloyatlarga borib, iqtisodiy islohotlar to'xtamasligini aytdi. Undan keyin mamlakatni Szyan Szemin, Xu Szintao va 2012-yildan Si Szinpin boshqardi.",
        "## Iqtisodiy sakrash",
        "Jamoa xo'jaliklari tugatildi, dehqonlar hosilini bozorda sota boshladi. Dengiz bo'yida maxsus iqtisodiy zonalar ishladi, chet el korxonalari keldi. 2001-yilda Xitoy Jahon savdo tashkilotiga a'zo bo'ldi va \"dunyo fabrikasi\"ga aylandi.",
        "## Xitoy orzusi",
        "Si Szinpin \"Xitoy orzusi\" g'oyasini ilgari surdi. Unga ko'ra, 2021-yilga kelib aholi o'rtacha farovonlikka erishishi, 2049-yilga kelib Xitoy eng rivojlangan davlatlar qatoriga kirishi kerak.",
        "## Muammolar",
        "Uzoq yillar \"bitta oila — bitta farzand\" siyosati yuritildi. Natijada aholi qariy boshladi va bu cheklov 2016-yildan bekor qilindi. Og'ir sanoat havo va suvni ifloslantirdi. Shahar bilan qishloq, sharq bilan g'arb rivojlanishi orasidagi farq katta.",
        "## Tashqi siyosat",
        "Xitoy BMT Xavfsizlik Kengashining doimiy a'zosi. AQSh uning asosiy savdo hamkori, lekin ular Osiyo-Tinch okean mintaqasida raqobat qiladi. 2017-yil noyabrda Donald Tramp Pekinga keldi va 250 milliard dollarlik savdo kelishuvlari e'lon qilindi. Xitoy Osiyo va Afrikada ta'sirini oshirmoqda.",
    ],
    17: [
        "## 1990-yillar",
        "Yaponiya robot, televizor va avtomobil ishlab chiqarishda dunyo yetakchisi edi. Sanoat robotlarining uchdan ikki qismi shu yerda yasalgan. 1990-yillarda o'sish sekinlashdi, 1997–1998-yillardagi \"Osiyo inqirozi\" ham zarar yetkazdi. Hukumatlar tez-tez almashdi.",
        "## Olti islohot",
        "1996-yilda Ryutaro Xasimoto bosh vazir bo'ldi. U soliq, ta'lim, ijtimoiy ta'minot va boshqaruvni o'z ichiga olgan oltita islohotni e'lon qildi. Terrorchi \"Aum Sinrikyo\" sektasi 1995-yilda Tokio metrosida zaharli gaz tarqatgan edi. Uning faoliyatiga chek qo'yildi.",
        "## XXI asrda iqtisodiyot",
        "Yaponiya kemasozlik, po'lat va avtomobil ishlab chiqarishda oldingi qatorda. Yalpi mahsulot bo'yicha AQSh va Xitoydan keyin uchinchi o'rinda turgan. Yapon kompaniyalari ko'p davlatda zavod ochgan.",
        "## 2011-yilgi falokat",
        "2011-yil 11-martda kuchli zilzila va sunami bo'ldi. Minglab odam halok bo'ldi, 300 mingdan ortiq kishi uysiz qoldi. Fukusima-1 atom stansiyasidan radioaktiv moddalar tarqaldi.",
        "## Siyosat",
        "Uzoq yillar Liberal-demokratik partiya hukmronlik qildi. 2001–2006-yillarda Dzyunitiro Koidzumi, 2012-yildan Sindzo Abe hukumatni boshqardi. AQSh Yaponiyaning eng yaqin ittifoqchisi. Xitoy bilan munosabatlar esa Tayvan va boshqa masalalar tufayli murakkab. Shimoliy Koreyaning raketa sinovlari ham mamlakatni xavotirga soldi.",
    ],
    18: [
        "## Vyetnam",
        "Vyetnam 1986-yilda bozor islohotlarini boshladi, 1991-yilgi partiya syezdi bu yo'lni tasdiqladi. Tadbirkorlikka ruxsat berildi, dehqonlar yerdan uzoq muddat foydalanadigan bo'ldi. Iqtisodiyot yiliga 9 foizgacha o'sdi. Mamlakat dunyodagi eng katta sholi eksportchilaridan biriga aylandi.",
        "## Kambodja va Laos",
        "1991-yilda Parijda Kambodja bo'yicha tinchlik kelishuvi imzolandi, BMT saylov o'tkazishga yordam berdi. Mamlakat uzoq vaqt juda kambag'al bo'ldi. Laos ham bozorga o'tdi va 1999-yilda o'zini guruch bilan ta'minladi. Ikkalasi ASEAN tashkilotiga kirdi.",
        "## Malayziya va Indoneziya",
        "Mahatxir Muhammad davrida Malayziya tez sanoatlashdi. Indoneziyaga \"Osiyo inqirozi\" qattiq ta'sir qildi, 1998-yilda Suxarto iste'foga chiqdi. 2001-yilda Megavati Sukarnoputri, 2014-yilda Joko Vidodo prezident bo'ldi.",
        "## Filippin",
        "1992-yilda Fidel Ramos prezident bo'ldi. Janubdagi qurolli guruhlar tinchlik bermadi. 2016-yilda saylangan Rodrigo Duterte narkotik savdosiga qarshi shafqatsiz kurash boshladi. Minglab odam sudsiz o'ldirildi va bu dunyoda tanqid qilindi. U asosan qashshoq mahallalarga zarba berdi.",
        "## Osiyo yo'lbarslari",
        "Janubiy Koreya, Tayvan, Singapur va Gonkong qisqa vaqtda boy sanoat hududlariga aylandi. Ularda kema, avtomobil, elektronika va kompyuter ishlab chiqarish rivojlandi. Turmush darajasi keskin oshdi. Bu hududlar ta'limga ham ko'p mablag' ajratdi.",
    ],
    19: [
        "## Islohotlarning boshlanishi",
        "1991-yilda sobiq bosh vazir Rajiv Gandi terrorchi tomonidan o'ldirildi. Iqtisodiyot og'ir ahvolda edi. Narasimxa Rao hukumati bozor islohotlarini boshladi: rupiya qadrini tushirdi, soliqlarni o'zgartirdi, davlat aralashuvini kamaytirdi. Iqtisodiyot tez o'sa boshladi, mamlakat g'alla eksport qildi.",
        "## Dasturchilar mamlakati",
        "Hindiston kompyuter dasturlarini sotishdan katta foyda oldi. Malakali dasturchilar soni bo'yicha dunyoda AQShdan keyin ikkinchi o'ringa chiqdi. Bangalor shahri bu sohaning markaziga aylandi.",
        "## Vajpai va Singx",
        "1998-yilda Atal Bixari Vajpai bosh vazir bo'ldi. Shu yili Hindiston yadro qurolini sinadi. Hukumat ko'p sohalarda davlat yakkahokimligini bekor qildi. Ammo ishsizlik oshdi va 2004-yilgi saylovda Hindiston milliy kongressi yutdi. Manmoxan Singx kambag'allarga yordam berishni va'da qildi. Yangi yo'llar va aloqa tarmoqlari qurildi.",
        "## Ijtimoiy muammolar",
        "2017-yilda aholi 1,3 milliarddan oshdi. Yuz millionlab odam qashshoqlikda yashaydi, savodsizlar ham ko'p. Turli millat va dinlar o'rtasida kelishmovchiliklar bor. Kashmir masalasi hal bo'lmagan.",
        "## Katta maqsadlar",
        "2014-yildan bosh vazir Narendra Modi islohotlarni davom ettirmoqda. Hindiston BMT Xavfsizlik Kengashining doimiy a'zosi bo'lishni istaydi. Uning eng katta yutug'i — shuncha katta va xilma-xil mamlakatda demokratik saylovlar saqlanib qolgani.",
    ],
    20: [
        "## Armiya va din",
        "1989-yilda islohotchi Turg'ut O'zol prezident bo'ldi. Uning vafotidan keyin, 1993-yilda Sulaymon Demirel saylandi. Armiya Otaturkdan qolgan dunyoviy davlatni himoya qilishni o'z burchi deb bilardi. Shunga qaramay, diniy partiyalar kuchaydi. 1995-yilgi saylovda Najmiddin Erbakanning \"Refah\" partiyasi eng ko'p ovoz oldi.",
        "## Kurdlar masalasi",
        "Kurd ishchi partiyasi hukumatga qarshi qurolli kurash olib bordi. 1999-yilda uning rahbari Abdulla O'jalan qo'lga olindi. Shundan keyin janglar bir muddat susaydi.",
        "## Erdo'g'an davri",
        "2002-yilda Adolat va taraqqiyot partiyasi saylovda yutdi. 2003-yilda Rejep Tayyip Erdo'g'an bosh vazir bo'ldi. 2014-yilda u prezident etib saylandi. Bu xalq prezidentni to'g'ridan to'g'ri tanlagan birinchi saylov edi.",
        "## Iqtisodiyot",
        "Turkiya sifatli sanoat mahsulotlarini Yevropaga sota boshladi. 2000-yillar boshida inqiroz bo'lib, lira qadrsizlandi. Keyin iqtisodiyot yana tez o'sdi. Turkiya G-20 a'zosi.",
        "## 2015–2017-yillar",
        "2015-yil noyabrda Turkiya Rossiyaning harbiy samolyotini urib tushirdi va munosabatlar buzildi. 2016-yil iyulda harbiylarning bir qismi davlat to'ntarishiga urindi. Aholi ko'chaga chiqdi, isyon bostirildi. Shundan keyin o'n minglab odam hibsga olindi, gazetalar yopildi. 2017-yil apreldagi referendum prezidentlik boshqaruvini ma'qulladi. Rossiya bilan aloqalar tiklandi.",
    ],
}

TOPICS = [
    topic(15, "Osiyo, Afrika va Lotin Amerikasi: rivojlanish yo'nalishlari", TEXT[15], [
        tf("SSSR tarqalgach, undan yordam olgan davlatlar qiyin ahvolda qolgan.", "T", "Masalan, Kuba va Angola."),
        tf("Janubiy Osiyoda barcha kattalar savodli edi.", "F", "Ko'pchilik o'qish va yozishni bilmagan."),
        tf("Lotin Amerikasida XX asr oxirida saylangan hukumatlar ko'paygan.", "T", "Harbiy diktaturalar tugagan."),
        tf("Terrorchilik islom dinining talabi hisoblanadi.", "F", "Islom tinchlikka chaqiradi."),
        mcq("\"So'l burilish\" qaysi mintaqaga tegishli?", ["Lotin Amerikasi", "Janubiy Osiyo", "Sharqiy Yevropa", "Shimoliy Afrika"], "So'l kuchlar saylovda yutgan."),
        mcq("Aholining tez ko'payishi qanday muammo hisoblanadi?", ["Demografik", "Ekologik", "Diplomatik", "Texnik"], "Ish va oziq-ovqat yetishmaydi."),
        mcq("Eron inqilobi qachon bo'lgan?", ["1979-yil", "1991-yil", "2001-yil", "2011-yil"], "Musulmon mamlakatlariga katta ta'sir qilgan."),
        mcq("Neoliberal islohotning asosiy g'oyasi nima?", ["Davlat iqtisodiyotga kamroq aralashsin", "Hamma korxona davlatniki bo'lsin", "Savdo taqiqlansin", "Pul bekor qilinsin"], "Bozor o'zini o'zi tartibga soladi, deb hisoblanadi."),
    ], terms=[
        ("Modernizatsiya", "jamiyat va iqtisodiyotni zamonaviylashtirish"),
        ("Fundamentalizm", "dinning dastlabki qoidalariga qat'iy qaytishni talab qiladigan oqim"),
        ("Neoliberalizm", "davlat aralashuvini kamaytirishni yoqlaydigan qarash"),
    ], dates=[
        ("1979-yil", "Erondagi islom inqilobi"),
        ("1990-yillar", "Lotin Amerikasidagi neoliberal islohotlar"),
    ], people=[("Usoma bin Lodin", "\"Al-Qoida\" terrorchi tashkiloti rahbari")]),

    topic(16, "1991–2017-yillarda Xitoy Xalq Respublikasi", TEXT[16], [
        tf("Xitoy Jahon savdo tashkilotiga 2001-yilda kirgan.", "T", "Eksport keskin oshdi."),
        tf("Den Syaopin 1992-yilda islohotlarni to'xtatishni talab qilgan.", "F", "Aksincha, davom ettirishni yoqlagan."),
        tf("Si Szinpin 2012-yildan partiyaga rahbarlik qiladi.", "T", "\"Xitoy orzusi\" g'oyasi muallifi."),
        tf("Xitoyda ekologik muammo yo'q.", "F", "Havo va suv ifloslangan."),
        mcq("\"Dunyo fabrikasi\" deb qaysi davlat atalgan?", ["Xitoy", "Yaponiya", "Hindiston", "Vyetnam"], "Juda ko'p tovar ishlab chiqaradi."),
        mcq("Aholining qarishiga qaysi siyosat sabab bo'ldi?", ["Bitta oila — bitta farzand", "Ochiq eshiklar", "Olti islohot", "Maxsus zonalar"], "2016-yildan bekor qilingan."),
        mcq("1989-yilda qaysi maydonda namoyish bostirildi?", ["Tyananmen", "Qizil maydon", "Taksim", "Tahrir"], "Pekinda."),
        mcq("Xitoyning asosiy savdo hamkori qaysi davlat?", ["AQSh", "Mongoliya", "Braziliya", "Eron"], "Shu bilan birga raqobat ham kuchli."),
    ], terms=[
        ("Maxsus iqtisodiy zona", "chet el sarmoyasi uchun qulaylik berilgan hudud"),
        ("Urbanizatsiya", "shaharlarning o'sishi va shahar aholisining ko'payishi"),
        ("Syezd", "partiyaning oliy yig'ini"),
    ], dates=[
        ("1992-yil", "Den Syaopinning janubga safari"),
        ("2001-yil", "Jahon savdo tashkilotiga a'zolik"),
        ("2012-yil", "Si Szinpin rahbarligi boshlandi"),
    ], people=[
        ("Den Syaopin", "Xitoy islohotlarining asoschisi"),
        ("Si Szinpin", "Xitoy rahbari"),
    ]),

    topic(17, "1991–2017-yillarda Yaponiya", TEXT[17], [
        tf("2011-yilgi falokatda Fukusima-1 stansiyasi shikastlangan.", "T", "Radiatsiya tarqalgan."),
        tf("Yaponiya 1990-yillarda robotlarni deyarli ishlab chiqarmagan.", "F", "Dunyodagi sanoat robotlarining ko'pini ishlab chiqargan."),
        tf("AQSh Yaponiyaning eng yaqin ittifoqchisi.", "T", "Ikkinchi jahon urushidan keyin."),
        tf("\"Aum Sinrikyo\" siyosiy partiya edi va saylovda yutgan.", "F", "Terror uyushtirgan sekta edi."),
        mcq("Olti islohotni kim e'lon qildi?", ["Ryutaro Xasimoto", "Sindzo Abe", "Yosiro Mori", "Keydzo Obuti"], "1996-yilda bosh vazir bo'lgan."),
        mcq("2012-yildan hukumatni kim boshqardi?", ["Sindzo Abe", "Dzyunitiro Koidzumi", "Tosiki Kayfu", "Ryutaro Xasimoto"], "Liberal-demokratik partiya yetakchisi."),
        mcq("Yaponiyaning Xitoy bilan munosabatini qaysi masala murakkablashtirgan?", ["Tayvan", "Kashmir", "Qrim", "Kosovo"], "Yaponiya AQShni qo'llagan."),
        mcq("1997–1998-yillarda nima Yaponiyaga zarar yetkazdi?", ["Osiyo inqirozi", "Neft urushi", "Fuqarolar urushi", "Qurg'oqchilik"], "Eksport bozorlari qisqardi."),
    ], terms=[
        ("Sunami", "zilziladan keyin paydo bo'ladigan ulkan to'lqin"),
        ("Sekta", "tor va mutaassib qarashli yopiq diniy guruh"),
        ("Detsentralizatsiya", "vakolatlarni markazdan joylarga o'tkazish"),
    ], dates=[
        ("1995-yil", "Tokio metrosidagi gaz hujumi"),
        ("1996-yil yanvar", "Ryutaro Xasimoto hukumati"),
        ("2011-yil 11-mart", "zilzila, sunami va Fukusima halokati"),
    ], people=[
        ("Dzyunitiro Koidzumi", "bosh vazir, 2001–2006"),
        ("Sindzo Abe", "2012-yildan bosh vazir"),
    ]),

    topic(18, "1991–2017-yillarda Janubi-Sharqiy Osiyo", TEXT[18], [
        tf("Vyetnam dunyodagi katta sholi eksportchilaridan biri.", "T", "Bozor islohotlari yordam bergan."),
        tf("Suxarto 2014-yilda Indoneziya prezidenti bo'lgan.", "F", "U 1998-yilda iste'foga chiqqan."),
        tf("Singapur \"Osiyo yo'lbarslari\"dan biri.", "T", "Janubiy Koreya, Tayvan va Gonkong bilan birga."),
        tf("Duterte kampaniyasi dunyoda bir ovozdan maqtalgan.", "F", "Sudsiz o'ldirishlar tanqid qilingan."),
        mcq("Malayziyaning tez sanoatlashuvi kim bilan bog'liq?", ["Mahatxir Muhammad", "Fidel Ramos", "Joko Vidodo", "Suxarto"], "Uzoq yillar bosh vazir bo'lgan."),
        mcq("Kambodja bo'yicha kelishuv qaysi shaharda imzolandi?", ["Parij", "Tokio", "Pekin", "Jakarta"], "1991-yil oktabr."),
        mcq("Rodrigo Duterte qaysi davlat prezidenti bo'lgan?", ["Filippin", "Indoneziya", "Laos", "Tailand"], "2016-yilda saylangan."),
        mcq("ASEAN nima?", ["Janubi-Sharqiy Osiyo davlatlari tashkiloti", "Harbiy samolyot", "Vyetnam partiyasi", "Xalqaro bank"], "Kambodja va Laos ham a'zo."),
    ], terms=[
        ("ASEAN", "Janubi-Sharqiy Osiyo davlatlari assotsiatsiyasi"),
        ("Yangi industrial davlatlar", "qisqa vaqtda sanoati rivojlangan mamlakatlar"),
        ("Osiyo inqirozi", "1997–1998-yillardagi moliyaviy inqiroz"),
    ], dates=[
        ("1991-yil", "Kambodja bo'yicha Parij kelishuvi"),
        ("1998-yil", "Suxarto iste'fosi"),
        ("2016-yil", "Rodrigo Duterte saylandi"),
    ], people=[
        ("Mahatxir Muhammad", "Malayziya bosh vaziri"),
        ("Joko Vidodo", "2014-yilda saylangan Indoneziya prezidenti"),
        ("Megavati Sukarnoputri", "Indoneziya prezidenti, 2001–2004"),
    ]),

    topic(19, "1991–2017-yillarda Hindiston", TEXT[19], [
        tf("Bozor islohotlarini Narasimxa Rao hukumati boshlagan.", "T", "1991-yildan."),
        tf("Hindiston kompyuter dasturlarini faqat chetdan sotib oladi.", "F", "Ularni ko'plab eksport qiladi."),
        tf("Hindiston 1998-yilda yadro qurolini sinagan.", "T", "Vajpai hukumati davrida."),
        tf("Hindistonda qashshoqlik muammosi to'liq hal qilingan.", "F", "Yuz millionlab odam hali ham kambag'al."),
        mcq("2014-yildan Hindiston bosh vaziri kim?", ["Narendra Modi", "Manmoxan Singx", "Rajiv Gandi", "Atal Bixari Vajpai"], "Islohotlarni davom ettirgan."),
        mcq("Hindiston qaysi organning doimiy a'zosi bo'lishni istaydi?", ["BMT Xavfsizlik Kengashi", "Yevropa parlamenti", "NATO Kengashi", "ASEAN kotibiyati"], "Uning asosiy tashqi maqsadlaridan biri."),
        mcq("Hindiston va Pokiston o'rtasidagi hal bo'lmagan hudud qaysi?", ["Kashmir", "Panjob", "Assam", "Goa"], "Ko'p mojarolarga sabab bo'lgan."),
        mcq("Devalvatsiya nima?", ["Milliy valuta qadrini rasman tushirish", "Soliqni oshirish", "Korxonani yopish", "Yangi pul chiqarish"], "1991-yilda rupiya bilan shunday qilingan."),
    ], terms=[
        ("Devalvatsiya", "milliy valuta kursini rasman pasaytirish"),
        ("Separatizm", "hududni davlatdan ajratishga intilish"),
        ("Monopoliya", "bir soha ustidan yakka hukmronlik"),
    ], dates=[
        ("1991-yil", "Rajiv Gandi o'ldirildi; islohotlar boshlandi"),
        ("1998-yil", "Vajpai hukumati va yadro sinovlari"),
        ("2014-yil", "Narendra Modi bosh vazir bo'ldi"),
    ], people=[
        ("Narasimxa Rao", "bosh vazir, 1991–1996"),
        ("Atal Bixari Vajpai", "bosh vazir, 1998–2004"),
        ("Manmoxan Singx", "bosh vazir, 2004–2014"),
    ]),

    topic(20, "1991–2017-yillarda Turkiya Respublikasi", TEXT[20], [
        tf("Turkiyada armiya dunyoviy davlatni himoya qilishni o'z burchi deb bilgan.", "T", "Bu Otaturkdan qolgan an'ana."),
        tf("2016-yilgi davlat to'ntarishiga urinish g'alaba qozongan.", "F", "Isyon bostirilgan."),
        tf("2014-yilda prezidentni birinchi marta xalq saylagan.", "T", "Undan oldin parlament saylardi."),
        tf("Turkiya G-20 a'zosi emas.", "F", "U G-20 ga kiradi."),
        mcq("Adolat va taraqqiyot partiyasi qaysi yilgi saylovda birinchi marta yutdi?", ["2002-yil", "1989-yil", "1995-yil", "2014-yil"], "Bir yildan keyin Erdo'g'an bosh vazir bo'ldi."),
        mcq("Kurd ishchi partiyasi rahbari kim edi?", ["Abdulla O'jalan", "Najmiddin Erbakan", "Abdulloh Gul", "Turg'ut O'zol"], "1999-yilda qo'lga olingan."),
        mcq("2015-yilda Turkiya va Rossiya munosabati nega buzildi?", ["Rossiya samolyoti urib tushirilgani uchun", "Savdo to'xtagani uchun", "Turkiya NATOdan chiqqani uchun", "Saylov bekor qilingani uchun"], "Suriya chegarasi yaqinida."),
        mcq("2017-yil apreldagi referendum nimani ma'qulladi?", ["Prezidentlik boshqaruvini", "Yevroga o'tishni", "Armiyani tarqatishni", "Yangi poytaxtni"], "Bosh vazir lavozimi keyin tugatildi."),
    ], terms=[
        ("Dunyoviy davlat", "din davlat ishlaridan ajratilgan mamlakat"),
        ("Davlat to'ntarishi", "hokimiyatni kuch bilan noqonuniy egallash"),
        ("Lira", "Turkiyaning milliy valutasi"),
    ], dates=[
        ("1993-yil", "Sulaymon Demirel prezident bo'ldi"),
        ("2002-yil", "Adolat va taraqqiyot partiyasi g'alabasi"),
        ("2016-yil iyul", "davlat to'ntarishiga urinish"),
        ("2017-yil aprel", "boshqaruv tizimi bo'yicha referendum"),
    ], people=[
        ("Turg'ut O'zol", "islohotchi prezident, 1989–1993"),
        ("Rejep Tayyip Erdo'g'an", "2003-yildan bosh vazir, 2014-yildan prezident"),
    ]),
]
