"""10-sinf «Jahon tarixi» (2017, Sh. Ergashev, B. Xodjayev, J. Abdullayev) — 18–23-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Nikson impichment xavfi ostida o'zi iste'foga chiqqan (1974).
- Qo'sh 19–20-mavzu ikkiga ajratildi; MDH haqidagi bitim Belovej o'rmonida imzolangan (darslikda Minsk).
- Yaponiyaning urushdagi qurbonlari 3 millionga yaqin (darslikda 6,5 million).
"""
from helpers import mcq, tf, topic

CHAPTER = "3-bo'lim. 1946–1991-yillarda dunyo mamlakatlari"

TEXT = {
    18: [
        "## Dunyo yetakchisi",
        "Ikkinchi jahon urushi AQSH hududiga deyarli yetib bormadi. Mamlakat G'arb dunyosining iqtisodiy va harbiy yetakchisiga aylandi. Harbiy zavodlar tinch mahsulot chiqara boshladi. 1960-yillarda Kennedi va Jonson davrida elektronika, kimyo va energetika tez o'sdi.",
        "## Makkartizm",
        "\"Sovuq urush\" boshlangach, senator Jozef Makkarti davlat idoralaridan \"kommunistlarni\" qidirdi. Ko'p begunoh kishi ishidan haydaldi. Bu ta'qib makkartizm deb ataldi va 1950-yillar o'rtasida qoralandi.",
        "## Teng huquq uchun kurash",
        "Janubiy shtatlarda qora tanlilar maktab, avtobus va oshxonalarda ajratilardi. Ruhoniy Martin Lyuter King zo'ravonliksiz harakatga rahbarlik qildi. 1964-yilda irqiy kamsitishni taqiqlovchi qonun qabul qilindi. 1963-yilda prezident Kennedi, 1968-yilda King o'ldirildi.",
        "## Inqiroz va \"Reyganomika\"",
        "1965–1973-yillarda AQSH Vyetnamda urush qildi. Urushga qarshi namoyishlar kuchaydi. 1974-yilda Uotergeyt janjali sababli prezident Nikson iste'foga chiqdi. 1980-yilda saylangan Ronald Reygan soliqlarni kamaytirdi, xususiy tadbirkorlikni qo'lladi. Inflatsiya pasaydi, iqtisodiyot jonlandi, lekin davlat qarzi oshdi.",
        "## SSSR bilan munosabat",
        "AQSH SSSRga qarshi ko'plab harbiy ittifoqlar tuzdi. 1985-yildan Gorbachyov bilan muzokaralar boshlandi. 1991-yilda strategik qurollarni qisqartirish shartnomasi imzolandi. O'sha yili SSSR tarqaldi va AQSH yagona qudratli davlat bo'lib qoldi.",
    ],
    19: [
        "## Urush jarohatlari",
        "SSSR urushda 27 millionga yaqin fuqarosini yo'qotdi. Yuzlab shahar va minglab qishloq vayron bo'ldi. Mamlakat G'arb yordamini rad etib, o'z kuchi bilan tiklandi. 1950-yilga kelib sanoat urushgacha bo'lgan darajadan oshdi. Ammo mablag' asosan og'ir sanoatga ketdi, qishloq juda qashshoq yashadi.",
        "## Kuchaygan nazorat",
        "Stalin hokimiyati yanada qattiqlashdi. Olimlar, yozuvchilar va shifokorlarga qarshi yangi ta'qiblar boshlandi. 1949-yilda SSSR atom bombasini sinab, yadro davlatiga aylandi.",
        "## \"Iliqlik\" davri",
        "1953-yil 5-martda Stalin vafot etdi. Hokimiyat uchun kurashda Nikita Xrushchev yutdi. 1956-yil fevralda partiyaning XX syezdida u Stalin shaxsiga sig'inishni qoraladi. Millionlab qatag'on qurbonlari oqlandi, adabiyot va matbuot biroz erkinlashdi.",
        "## Xrushchev islohotlari",
        "Maosh oshirildi, ko'p oila yangi kvartiraga ko'chdi. Qozog'iston va Sibirda qo'riq yerlar ochildi. Kolxozchilarning daromadi ko'paydi. Biroq 1950-yillar oxiridan qishloq xo'jaligi yana sustlashdi va SSSR chetdan g'alla sotib ola boshladi. 1962-yilda Novocherkasskda ishchilar namoyishi o'qqa tutildi. Pasport olgan qishloq aholisi shaharga ko'cha boshladi.",
        "## Xrushchevning ketishi",
        "1957-yilda birinchi sun'iy yo'ldosh, 1961-yilda birinchi kosmonavt uchirildi. Shunga qaramay, shoshqaloq islohotlar partiya amaldorlarini norozi qildi. 1964-yil oktabrda Xrushchev barcha lavozimlaridan chetlatildi.",
    ],
    20: [
        "## \"Turg'unlik\" davri",
        "1964-yilda SSSRga Leonid Brejnev rahbar bo'ldi. Dastlabki yillarda iqtisodiyot o'sdi. 1970-yillar o'rtasidan esa rivojlanish to'xtab qoldi. Mamlakat neft va gaz sotib kun ko'rdi. Do'konlarda mol yetishmas, poraxo'rlik ko'payardi. Erkin fikrlovchilar ta'qib qilinardi.",
        "## Keksa rahbarlar",
        "1982-yilda Brejnev vafot etdi. Undan keyingi Andropov va Chernenko keksa va kasal edi. 1979-yildan davom etayotgan Afg'oniston urushi ham mamlakatni holdan toydirdi.",
        "## Qayta qurish",
        "1985-yil martda Mixail Gorbachyov hokimiyatga keldi. U iqtisodiyotni jonlantirish, oshkoralik va demokratiya yo'lini e'lon qildi. Matbuot o'tmishdagi jinoyatlar haqida ochiq yoza boshladi. AQSH bilan munosabat yaxshilandi, sovet qo'shini 1989-yilda Afg'onistondan chiqarildi. Ammo iqtisodiyot yomonlashdi, respublikalarda mustaqillik harakati kuchaydi.",
        "## Avgust voqealari",
        "1991-yil 19-avgustda bir guruh yuqori rahbar favqulodda holat e'lon qilib, hokimiyatni egallashga urindi. Moskvada minglab kishi Boris Yelsin atrofida birlashib, qarshilik ko'rsatdi. Uch kunda isyon yengildi. Kommunistik partiya faoliyati to'xtatildi.",
        "## SSSRning tarqalishi",
        "Avgustdan keyin respublikalar birin-ketin mustaqillik e'lon qildi. 8-dekabrda Rossiya, Ukraina va Belarus rahbarlari Belovej o'rmonida SSSR tugaganini va Mustaqil Davlatlar Hamdo'stligi tuzilganini ma'lum qildi. 25-dekabrda Gorbachyov iste'foga chiqdi.",
    ],
    21: [
        "## Britaniyada islohotlar",
        "Urushdan keyin leyboristlar saylovda yutdi. Ular bepul sog'liqni saqlash tizimini yaratdi, ko'mir va temiryo'lni davlatga o'tkazdi. Mamlakat Marshall rejasidan foydalandi, 1949-yilda NATOga kirdi. Hindistondan boshlab mustamlakalar birin-ketin ajraldi.",
        "## Margaret Tetcher",
        "1970-yillarda inflatsiya va ish tashlashlar kuchaydi. 1979-yilda Margaret Tetcher mamlakatning birinchi ayol bosh vaziri bo'ldi. U soliqlarni kamaytirdi, davlat korxonalarini xususiylashtirdi, kasaba uyushmalarining ta'sirini chekladi. 1982-yilda Folklend orollari uchun Argentina bilan urushda g'alaba qozondi. 1990-yilda iste'foga chiqdi.",
        "## Fransiya: To'rtinchi respublika",
        "1946-yilda Fransiya yangi konstitutsiya qabul qildi. Iqtisodiyot tiklandi, ammo hukumatlar tez-tez almashardi. Hindixitoy va Jazoirdagi mustamlaka urushlari mamlakatni inqirozga olib keldi.",
        "## De Goll davri",
        "1958-yilda hokimiyatga general Sharl de Goll keldi. Yangi konstitutsiya prezident vakolatini kuchaytirdi va Beshinchi respublika boshlandi. 1960-yilda Afrikadagi ko'p mustamlakalarga, 1962-yilda Jazoirga mustaqillik berildi. Fransiya o'z yadro quroliga ega bo'ldi.",
        "## 1968-yil va keyin",
        "1968-yil mayda Parij talabalari namoyishga chiqdi, ularga ishchilar qo'shildi. Keyingi yili de Goll iste'foga chiqdi. 1981-yilda sotsialist Fransua Mitteran prezident bo'ldi. U maosh va ta'tilni oshirdi, lekin ishsizlikni kamaytira olmadi. Fransiya Yevropa birlashuvida yetakchi rol o'ynadi.",
    ],
    22: [
        "## Bo'lingan Germaniya",
        "Urushdan keyin Germaniya to'rt okkupatsiya zonasiga bo'lindi. 1949-yil mayda g'arbda Germaniya Federativ Respublikasi, oktabrda sharqda Germaniya Demokratik Respublikasi tuzildi. GFRning birinchi kansleri Konrad Adenauer bo'ldi.",
        "## Nemis \"iqtisodiy mo'jizasi\"",
        "Marshall rejasi, kam harbiy xarajat va yangi texnika tufayli GFR 1950–1960-yillarda juda tez rivojlandi. 1955-yilda NATOga qabul qilindi. GDRdan esa odamlar g'arbga qochardi. 1961-yilda sharqiy hukumat Berlin devorini qurib, yo'lni to'sdi. \"Made in Germany\" yozuvi sifat belgisiga aylandi.",
        "## Birlashish",
        "1982-yilda Gelmut Kol kansler bo'ldi. 1989-yil kuzida GDRda ommaviy namoyishlar boshlandi, 9-noyabrda Berlin devori ochildi. 1990-yil 3-oktabrda Germaniya yagona davlat bo'lib birlashdi.",
        "## Italiya Respublikasi",
        "1946-yilgi referendumda italiyaliklar monarxiyadan voz kechdi. 1948-yilda yangi konstitutsiya kuchga kirdi. Italiya NATOga kirdi. 1957-yilda Rimda Yevropa Iqtisodiy Hamjamiyatini tuzish shartnomasi imzolandi. Bugungi Yevropa Ittifoqi shundan boshlangan. Monarxiya tarafdorlari ozchilik bo'lib chiqdi.",
        "## Italiyadagi muammolar",
        "1950–1960-yillarda Italiya sanoati tez o'sdi, ayniqsa shimolda. 1974-yilda iqtisodiy inqiroz boshlandi, ishsizlik va narxlar oshdi. Hukumatlar tez-tez almashardi. Mafiya davlat amaldorlari bilan til biriktirib, tadbirkorlardan pul undirardi. 1980-yillarda davlat mafiyaga qarshi jiddiy kurash boshladi va yuzlab jinoyatchi sud qilindi.",
    ],
    23: [
        "## Mag'lub Yaponiya",
        "Urushda Yaponiya uch millionga yaqin odamini va barcha mustamlakalarini yo'qotdi. 1952-yilgacha mamlakatni general Duglas Makartur boshchiligidagi amerikaliklar boshqardi. 1947-yilda kuchga kirgan konstitutsiyada Yaponiya urushdan voz kechdi. Imperator faqat ramz bo'lib qoldi, hokimiyat parlamentga o'tdi.",
        "## Islohotlar",
        "Yer dehqonlarga berildi, yirik konsernlar bo'lindi, kasaba uyushmalariga ruxsat berildi. Amerikalik mutaxassis Edvards Deming yaponlarga mahsulot sifatini boshqarishni o'rgatdi. \"Yapon sifati\" tez orada dunyoga tanildi.",
        "## \"Yapon mo'jizasi\"",
        "1956–1970-yillarda iqtisodiyot yiliga o'n foizga yaqin o'sdi. Yaponiya kema, po'lat, avtomobil va elektronika ishlab chiqarishda yetakchi bo'ldi. 1960-yillar oxirida iqtisodiyot hajmi bo'yicha kapitalistik dunyoda AQSHdan keyin ikkinchi o'ringa chiqdi.",
        "## Yangi texnologiyalar",
        "1970-yillardagi neft inqirozidan keyin mamlakat kam yoqilg'i talab qiladigan ilmtalab sohalarga o'tdi. 1980-yillarda kompyuter, mikrosxema va sanoat robotlari ishlab chiqarildi. Ilmiy markazlar — texnopolislar tashkil etildi.",
        "## \"Osiyo yo'lbarslari\"",
        "Janubiy Koreya, Tayvan, Singapur va Gonkong ham 1960–1980-yillarda tez rivojlandi. Ular \"Osiyo yo'lbarslari\" deb ataldi. Juda kambag'al bo'lgan Janubiy Koreya bir avlod umrida po'lat, kema, avtomobil va elektronika eksport qiluvchi davlatga aylandi. Ta'limga e'tibor, chet el sarmoyasi va mehnatsevarlik bunga yordam berdi. Keyin shu yo'ldan Malayziya, Tailand va Indoneziya yurdi.",
    ],
}

TOPICS = [
    topic(18, "1946–1991-yillarda Amerika Qo'shma Shtatlari", TEXT[18], [
        tf("Martin Lyuter King zo'ravonliksiz kurash tarafdori edi.", "T", "Teng huquq harakati yetakchisi."),
        tf("Nikson ikki muddatni to'liq yakunlagan.", "F", "1974-yilda iste'foga chiqqan."),
        tf("\"Reyganomika\" soliqlarni kamaytirgan.", "T", "Xususiy tadbirkorlikni qo'llagan."),
        tf("Makkartizm qora tanlilar huquqini himoya qilgan.", "F", "\"Kommunistlar\"ni ta'qib qilgan."),
        mcq("Qaysi janjal Niksonning ketishiga sabab bo'ldi?", ["Uotergeyt", "Karib inqirozi", "Makkartizm", "Vyetnam"], "Yashirin eshitish qurilmalari."),
        mcq("AQSH Vyetnamda qaysi yillarda faol urushdi?", ["1965–1973", "1950–1953", "1979–1989", "1941–1945"], "Katta norozilik uyg'otgan."),
        mcq("1963-yilda qaysi prezident o'ldirildi?", ["Jon Kennedi", "Ruzvelt", "Eyzenxauer", "Jonson"], "Dallas shahrida."),
        mcq("Irqiy kamsitishni taqiqlovchi qonun qachon qabul qilindi?", ["1964-yil", "1946-yil", "1980-yil", "1991-yil"], "Fuqarolik huquqlari qonuni."),
    ], terms=[
        ("Konversiya", "harbiy korxonani tinch mahsulotga o'tkazish"),
        ("Impichment", "yuqori mansabdorni javobgarlikka tortish tartibi"),
        ("Inflatsiya", "pulning qadrsizlanishi"),
    ], dates=[
        ("1963-yil", "Kennedi o'ldirildi"),
        ("1974-yil", "Nikson iste'fosi"),
        ("1980-yil", "Reygan saylandi"),
    ], people=[
        ("Jon Kennedi", "AQSH prezidenti, 1961–1963"),
        ("Martin Lyuter King", "teng huquq harakati yetakchisi"),
        ("Ronald Reygan", "AQSH prezidenti, 1981–1989"),
    ]),

    topic(19, "Sovet Ittifoqi 1946–1964-yillarda: urushdan keyingi tiklanish va «iliqlik» davri", TEXT[19], [
        tf("SSSR urushda 27 millionga yaqin odamini yo'qotgan.", "T", "Eng katta yo'qotish."),
        tf("Stalin 1964-yilda vafot etgan.", "F", "1953-yilda."),
        tf("\"Iliqlik\" davrida qatag'on qurbonlari oqlangan.", "T", "Xrushchev davrida."),
        tf("SSSR Marshall rejasi hisobiga tiklangan.", "F", "Uni rad etgan."),
        mcq("Xrushchev Stalinni qayerda qoraladi?", ["XX syezdda", "BMTda", "Radioda", "Yaltada"], "1956-yil fevral."),
        mcq("SSSR atom bombasini qachon sinadi?", ["1949-yil", "1945-yil", "1953-yil", "1962-yil"], "AQSHdan keyin ikkinchi."),
        mcq("Qo'riq yerlar asosan qayerda ochildi?", ["Qozog'iston va Sibirda", "Ukraina va Belarusda", "Kavkazda", "Boltiqbo'yida"], "G'alla ekish uchun."),
        mcq("Xrushchev qachon lavozimidan olindi?", ["1964-yil", "1956-yil", "1982-yil", "1953-yil"], "Oktabr oyida."),
    ], terms=[
        ("Iliqlik", "Xrushchev davridagi nisbiy erkinlik yillari"),
        ("Shaxsga sig'inish", "rahbarni haddan tashqari ulug'lash"),
        ("Syezd", "partiya yoki tashkilot qurultoyi"),
    ], dates=[
        ("1953-yil 5-mart", "Stalin vafoti"),
        ("1956-yil fevral", "XX syezd"),
        ("1964-yil oktabr", "Xrushchev chetlatildi"),
    ], people=[("Nikita Xrushchev", "SSSR rahbari, 1953–1964")]),

    topic(20, "Sovet Ittifoqi 1964–1991-yillarda: «turg'unlik», qayta qurish va SSSRning tarqalishi", TEXT[20], [
        tf("\"Turg'unlik\" davri Brejnev nomi bilan bog'liq.", "T", "1964–1982-yillar."),
        tf("Gorbachyov 1975-yilda hokimiyatga kelgan.", "F", "1985-yilda."),
        tf("Avgust isyoni uch kunda yengilgan.", "T", "19–21-avgust 1991."),
        tf("Qayta qurish SSSRni mustahkamlagan.", "F", "Uning tarqalishi tezlashgan."),
        mcq("Isyonga qarshi kurashga kim bosh bo'ldi?", ["Boris Yelsin", "Andropov", "Chernenko", "Brejnev"], "Rossiya prezidenti."),
        mcq("SSSR tugagani qayerda e'lon qilindi?", ["Belovej o'rmonida", "Parijda", "Toshkentda", "Yaltada"], "1991-yil 8-dekabr."),
        mcq("MDH nima?", ["Mustaqil Davlatlar Hamdo'stligi", "Harbiy zavod", "Moskva partiyasi", "Bank"], "Sobiq respublikalar birlashmasi."),
        mcq("Sovet qo'shini Afg'onistondan qachon chiqdi?", ["1989-yil", "1979-yil", "1985-yil", "1991-yil"], "Gorbachyov davrida."),
    ], terms=[
        ("Turg'unlik", "rivojlanish to'xtab qolgan davr"),
        ("Oshkoralik", "axborotning ochiqligi"),
        ("Korrupsiya", "mansabni shaxsiy boylik uchun ishlatish"),
    ], dates=[
        ("1985-yil mart", "Gorbachyov rahbar bo'ldi"),
        ("1991-yil 19–21-avgust", "davlat to'ntarishiga urinish"),
        ("1991-yil 8-dekabr", "MDH tuzildi"),
    ], people=[
        ("Leonid Brejnev", "SSSR rahbari, 1964–1982"),
        ("Mixail Gorbachyov", "SSSRning birinchi va oxirgi prezidenti"),
        ("Boris Yelsin", "Rossiyaning birinchi prezidenti"),
    ]),

    topic(21, "1946–1991-yillarda Buyuk Britaniya va Fransiya", TEXT[21], [
        tf("Margaret Tetcher Britaniyaning birinchi ayol bosh vaziri.", "T", "1979–1990-yillar."),
        tf("Folklend urushida Argentina yutgan.", "F", "Britaniya yutgan."),
        tf("Beshinchi respublikaga de Goll asos solgan.", "T", "1958-yilda."),
        tf("Leyboristlar sog'liqni saqlashni pullik qilgan.", "F", "Bepul tizim yaratgan."),
        mcq("Jazoir qachon mustaqil bo'ldi?", ["1962-yil", "1946-yil", "1975-yil", "1981-yil"], "De Goll davrida."),
        mcq("1968-yil mayda Parijda nima bo'ldi?", ["Talabalar namoyishi", "Olimpiada", "Zilzila", "Harbiy to'ntarish"], "Ishchilar ham qo'shilgan."),
        mcq("1981-yilda Fransiya prezidenti kim bo'ldi?", ["Fransua Mitteran", "De Goll", "Daladye", "Jon Meyjor"], "Sotsialist."),
        mcq("Tetcherning iqtisodiy siyosati nima edi?", ["Xususiylashtirish", "Yalpi milliylashtirish", "Besh yillik reja", "Kolxoz tuzish"], "Davlat ulushi qisqargan."),
    ], terms=[
        ("Xususiylashtirish", "davlat mulkini xususiy egalarga berish"),
        ("Neokonservatizm", "erkin bozor va an'anaviy qadriyatlarga tayangan siyosat"),
        ("Referendum", "umumxalq ovoz berishi"),
    ], dates=[
        ("1958-yil", "Beshinchi respublika"),
        ("1979-yil", "Tetcher bosh vazir bo'ldi"),
        ("1982-yil", "Folklend urushi"),
    ], people=[
        ("Margaret Tetcher", "Britaniya bosh vaziri"),
        ("Sharl de Goll", "Fransiya prezidenti"),
        ("Fransua Mitteran", "Fransiya prezidenti"),
    ]),

    topic(22, "1946–1991-yillarda Germaniya va Italiya", TEXT[22], [
        tf("GFR va GDR 1949-yilda tuzilgan.", "T", "May va oktabrda."),
        tf("Berlin devori 1945-yilda qurilgan.", "F", "1961-yilda."),
        tf("Germaniya 1990-yil 3-oktabrda birlashgan.", "T", "Gelmut Kol davrida."),
        tf("Italiya urushdan keyin monarxiya bo'lib qolgan.", "F", "1946-yilda respublika bo'lgan."),
        mcq("GFRning birinchi kansleri kim?", ["Konrad Adenauer", "Gelmut Kol", "Gindenburg", "Ebert"], "1949-yildan."),
        mcq("Rim shartnomasi nimani tuzdi?", ["Yevropa Iqtisodiy Hamjamiyatini", "NATOni", "BMTni", "Varshava blokini"], "1957-yil."),
        mcq("Berlin devori qachon ochildi?", ["1989-yil 9-noyabr", "1990-yil 3-oktabr", "1961-yil avgust", "1991-yil dekabr"], "GDRdagi namoyishlardan keyin."),
        mcq("Mafiya nima?", ["Uyushgan jinoyatchilik tashkiloti", "Siyosiy partiya", "Kasaba uyushmasi", "Harbiy qism"], "Italiyaning og'ir muammosi."),
    ], terms=[
        ("Okkupatsiya", "hududni boshqa davlat qo'shini egallab turishi"),
        ("Kansler", "Germaniya hukumati boshlig'i"),
        ("Integratsiya", "davlatlarning yaqinlashuvi va birlashuvi"),
    ], dates=[
        ("1949-yil", "GFR va GDR tuzildi"),
        ("1961-yil", "Berlin devori qurildi"),
        ("1990-yil 3-oktabr", "Germaniya birlashdi"),
    ], people=[
        ("Konrad Adenauer", "GFRning birinchi kansleri"),
        ("Gelmut Kol", "birlashish davri kansleri"),
    ]),

    topic(23, "1946–1991-yillarda Yaponiya va Osiyoning yangi industrial mamlakatlari", TEXT[23], [
        tf("Yaponiya konstitutsiyasi urushdan voz kechadi.", "T", "1947-yildan kuchda."),
        tf("\"Yapon mo'jizasi\" 1930-yillarda bo'lgan.", "F", "1950–1970-yillarda."),
        tf("Janubiy Koreya \"Osiyo yo'lbarslari\"dan biri.", "T", "Tayvan, Singapur, Gonkong bilan."),
        tf("Yaponiya neft inqirozidan keyin sanoatdan voz kechgan.", "F", "Ilmtalab sohalarga o'tgan."),
        mcq("Yaponiyadagi amerikalik qo'mondon kim edi?", ["Duglas Makartur", "Eyzenxauer", "Marshall", "Deming"], "1945–1951-yillar."),
        mcq("Edvards Deming nimaga o'rgatdi?", ["Sifatni boshqarishga", "Harbiy ishga", "Dehqonchilikka", "Tilga"], "Yapon korxonalarida."),
        mcq("Texnopolis nima?", ["Ilmiy-texnologik markaz", "Harbiy baza", "Port", "Maktab"], "1980-yillardan."),
        mcq("Qaysi davlat \"Osiyo yo'lbarslari\"ga kiradi?", ["Singapur", "Hindiston", "Eron", "Mo'g'uliston"], "Yangi industrial davlat."),
    ], terms=[
        ("Iqtisodiy mo'jiza", "iqtisodiyotning juda tez o'sishi"),
        ("Investitsiya", "ishlab chiqarishga kiritilgan sarmoya"),
        ("Nou-xau", "ishlab chiqarishning maxsus bilim va usullari"),
    ], dates=[
        ("1947-yil", "Yaponiyaning yangi konstitutsiyasi"),
        ("1952-yil", "okkupatsiya tugadi"),
        ("1956–1970-yillar", "\"yapon mo'jizasi\""),
    ], people=[("Duglas Makartur", "okkupatsiya qo'shinlari qo'mondoni")]),
]
