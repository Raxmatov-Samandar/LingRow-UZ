"""11-sinf «Jahon tarixi» (2025) — 8–13-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Yevropa Ittifoqi a'zolari 1995-yilda 15 taga yetgan (darslikda 1996); o'nta yangi a'zo 2004-yilda qo'shilgan.
- Kichik Jorj Bush 2000 va 2004-yillarda saylangan (darslikda 2002).
- Germaniya haqidagi «qiziq» ma'lumotlar (familiya taqiqi va b.) tasdiqlanmagani uchun olinmadi.
- Shotlandiyada parlament, Uelsda assambleya saylangan.
"""
from helpers import mcq, tf, topic

CHAPTER = "3-bob. AQSH va G'arbiy Yevropa mamlakatlari"

TEXT = {
    8: [
        "## Yevropa Ittifoqi nima",
        "Yevropa Ittifoqi — 27 davlatni birlashtirgan tashkilot. Unda 450 millionga yaqin odam yashaydi. Shiori — \"Xilma-xillikda birlik\". Asosiy muassasalari Bryusselda joylashgan. Davlatlar o'z tili va madaniyatini saqlaydi, ammo umumiy qonun va qadriyatlarga amal qiladi.",
        "## Chuqur yaqinlashuv",
        "1992-yilda Maastrixt shartnomasi imzolandi, 1993-yilda u kuchga kirdi. Yagona Yevropa fuqaroligi paydo bo'ldi. Fuqarolar boshqa a'zo davlatda bemalol yashashi va ishlashi mumkin. 2002-yilda naqd yevro muomalaga chiqdi. Shengen hududida ichki chegara nazorati bekor qilingan, unga 29 davlat kiradi.",
        "## Kengayish",
        "1995-yilda a'zolar soni 15 taga yetdi. 2004-yilda birdaniga o'nta davlat, jumladan, Polsha, Vengriya va Chexiya qo'shildi. Keyin Bolgariya, Ruminiya va Xorvatiya ham a'zo bo'ldi. Turkiyaning a'zolik masalasi hal bo'lmadi.",
        "## Breksit",
        "2016-yil iyunda Buyuk Britaniyada referendum o'tdi. Ovoz berganlarning yarmidan ko'pi ittifoqdan chiqishni yoqladi. 2020-yil 31-yanvarda Britaniya a'zoligi to'xtadi. Bu voqea Breksit deb ataladi.",
        "## Yangi sinovlar",
        "Yevropa pandemiya va iqtisodiy qiyinchiliklarni boshdan kechirdi. 2022-yildan ittifoq Ukrainaga yordam bermoqda va Rossiyaga sanksiyalar qo'ydi. 2012-yilda ittifoq tinchlik uchun Nobel mukofotini olgan. 2025-yil aprelda Samarqandda birinchi \"Markaziy Osiyo — Yevropa Ittifoqi\" sammiti o'tkazildi.",
    ],
    9: [
        "## Iqtisodiyot",
        "1990-yillarda prezident Bill Klinton davrida AQSH iqtisodiyoti tez o'sdi, ishsizlik kamaydi. Mamlakat yangi texnologiyalar bo'yicha yetakchi bo'lib qoldi. 2007–2008-yillarda uy-joy va bank sohasida inqiroz boshlandi. U tezda butun dunyoga tarqaldi va 1930-yillardagi Buyuk depressiyadan keyingi eng og'ir inqiroz bo'ldi.",
        "## Siyosiy hayot",
        "AQSHda ikki asosiy partiya bor: respublikachilar va demokratlar. Kichik Jorj Bushdan keyin 2008-yilda Barak Obama saylandi. U mamlakatning birinchi qora tanli prezidentidir. 2016-yilda Donald Tramp, 2020-yilda Jozef Bayden g'olib chiqdi. 2024-yilgi saylovda Tramp yana g'alaba qozondi.",
        "## 11-sentabr va urushlar",
        "2001-yil 11-sentabrdagi terror hujumlari AQSH siyosatini o'zgartirdi. Shu yili AQSH Afg'onistonga, 2003-yilda Iroqqa qo'shin kiritdi. Iroqdagi urush ko'p davlatlar tomonidan tanqid qilindi. 2021-yil avgustda amerikalik askarlar Afg'onistonni tark etdi.",
        "## Tashqi siyosat",
        "Obama 2009-yilda Nobel tinchlik mukofotini oldi. Bayden davrida AQSH Ukrainaga katta yordam berdi. 2025-yilda Tramp chet el tovarlariga yuqori boj joriy qildi. Bu Xitoy va boshqa davlatlar bilan savdo ziddiyatini kuchaytirdi. 2025-yil iyunda AQSH Erondagi yadro obyektlarini bombardimon qildi.",
        "## O'zbekiston bilan aloqalar",
        "2018-yilda Shavkat Mirziyoyev AQSHga birinchi rasmiy tashrifini qildi. 2023-yilda \"C5+1\" formatida Markaziy Osiyo va AQSH rahbarlarining birinchi sammiti o'tdi.",
    ],
    10: [
        "## Birlashgan Germaniya",
        "1990-yil 3-oktabrda Germaniyaning ikki qismi birlashdi. Sharqiy qism iqtisodi ancha orqada edi, uni tiklashga g'arbiy qism katta mablag' sarfladi. 1990-yillarda ishsizlik yuqori bo'ldi. Shunga qaramay, Germaniya Yevropaning eng kuchli iqtisodiyoti bo'lib qoldi.",
        "## Gerxard Shryoder",
        "1998-yilda Sotsial-demokratik partiya saylovda yutdi va Gerxard Shryoder kansler bo'ldi. U kichik biznesni qo'llab-quvvatladi, pensiya va sug'urta tizimini o'zgartirdi. Maqsad ishsizlikni kamaytirish edi.",
        "## Angela Merkel",
        "2005-yilda Angela Merkel kansler bo'ldi. U bu lavozimdagi birinchi ayol edi va 16 yil hukumatni boshqardi. 2007–2009-yillardagi inqiroz Germaniyaga ham zarar yetkazdi, keyin iqtisodiyot tiklandi. 2015-yilda Suriya va boshqa mamlakatlardan juda ko'p qochoq keldi. Bu masala jamiyatni ikkiga bo'ldi va hukumat obro'sini pasaytirdi.",
        "## So'nggi yillar",
        "2021-yilda Olaf Shols kansler bo'ldi. Ukrainadagi urushdan keyin Germaniya Rossiya gazidan voz kechdi, energiya qimmatlashdi. Ayrim zavodlar yopildi va iqtisodiy o'sish to'xtadi. 2025-yilgi saylovdan keyin hukumatni Fridrix Merz boshqardi.",
        "## O'zbekiston bilan aloqalar",
        "Germaniya O'zbekistonning Yevropadagi eng muhim hamkorlaridan biridir. 2019 va 2023-yillardagi uchrashuvlarda savdo, ta'lim va ilm-fan bo'yicha ko'plab hujjat imzolandi. Toshkentda Gyote instituti nemis tilini o'rgatadi.",
    ],
    11: [
        "## Jon Meyjor",
        "1990-yilda Margaret Tetcher o'rniga Jon Meyjor bosh vazir bo'ldi. U konservatorlar siyosatini yumshoqroq davom ettirdi. Ammo iqtisodiy qiyinchiliklar va xususiylashtirish aholi noroziligini oshirdi.",
        "## Toni Bler",
        "1997-yilda Leyboristlar partiyasi g'alaba qozondi. Yetakchisi Toni Bler bosh vazir bo'ldi. 1999-yilda Shotlandiyada parlament, Uelsda assambleya saylandi. Ishsizlik kamaydi. Tashqi siyosatda Bler AQSHga yaqin edi va 2003-yilda Iroq urushiga qo'shildi. Ko'p britaniyaliklar bunga qarshi chiqdi. 2005-yil iyulda Londonda terror hujumlari bo'ldi.",
        "## Inqiroz va referendumlar",
        "2007-yilda Gordon Braun bosh vazir bo'ldi va 2008-yilgi inqirozda banklarni qutqardi. 2010-yilda hokimiyatga konservator Devid Kemeron keldi. 2014-yilda Shotlandiya mustaqillik haqida ovoz berdi, 55 foiz Britaniya tarkibida qolishni tanladi.",
        "## Breksit",
        "2016-yilda britaniyaliklarning 52 foizi Yevropa Ittifoqidan chiqishni yoqladi. Kemeron iste'foga chiqdi. Tereza Mey parlament bilan kelisha olmadi. Boris Jonson davrida, 2020-yilda mamlakat ittifoqdan chiqdi.",
        "## So'nggi o'zgarishlar",
        "2022-yilda 70 yil taxtda o'tirgan qirolicha Yelizaveta II vafot etdi, Karl III qirol bo'ldi. Shu yili Rishi Sunak bosh vazir bo'ldi. 2024-yilda leyborist Kir Starmer hukumatni boshqardi. 2019-yilda O'zbekiston va Buyuk Britaniya hamkorlik bitimini imzolagan.",
    ],
    12: [
        "## XX asr oxiri",
        "Fransua Mitteran davrining oxirida iqtisodiy o'sish sust, ishsizlik yuqori edi. 1995-yilda Jak Shirak prezident etib saylandi. U ishsizlikni kamaytirishga va Fransiyaning Yevropadagi rolini oshirishga harakat qildi.",
        "## Postindustrial jamiyat",
        "Fransiyada elektronika, axborot texnologiyasi va xizmat ko'rsatish sohasi tez rivojlandi. Ko'mir va metallurgiya sanoati qisqardi. Soatiga 300 kilometrga yaqin tezlikda yuradigan poyezdlar qatnadi. 1994-yilda La-Mansh ostidagi Yevrotunnel ochildi. U Fransiya bilan Angliyani temiryo'l orqali bog'ladi, uzunligi 50 kilometrdan oshadi.",
        "## Sarkozi va Olland",
        "2007-yilda Nikola Sarkozi, 2012-yilda Fransua Olland prezident bo'ldi. Jahon moliyaviy inqirozi iqtisodiyotga zarar yetkazdi. 2015-yil noyabrda Parijda terror hujumlari bo'lib, 130 kishi halok bo'ldi.",
        "## Emmanuel Makron",
        "2017-yilda 39 yoshli Emmanuel Makron prezident etib saylandi, 2022-yilda qayta saylandi. Ikkala saylovda raqibi Marin Le Pen bo'lgan. Makron kuchli Yevropa Ittifoqi tarafdori va Ukrainani qo'llab-quvvatlaydi.",
        "## Immigratsiya masalasi",
        "Fransiyada boshqa mamlakatlardan kelgan odamlar va ularning farzandlari ko'p. Ularning jamiyatga moslashuvi muhim siyosiy masalaga aylangan. Turli madaniyatlarni saqlab, birga yashash siyosati multikulturalizm deyiladi. Uning natijalari haqida bahs davom etmoqda. 2025-yil martda O'zbekiston va Fransiya strategik sheriklik o'rnatdi.",
    ],
    13: [
        "## Siyosiy beqarorlik",
        "Italiyada urushdan keyingi ellik yilda oltmishga yaqin hukumat almashgan. Mafiya va poraxo'rlik davlat boshqaruviga katta zarar yetkazdi. 1990-yillar boshida eski partiyalarga ishonch yo'qoldi.",
        "## \"Toza qo'llar\"",
        "1992-yilda poraxo'rlikka qarshi yirik tergov boshlandi. Darslikda u \"Halol qo'llar\" deb ataladi. Minglab amaldor, deputat va tadbirkor tekshirildi. Xristian-demokratlar va sotsialistlar partiyalari obro'sini yo'qotib, tarqalib ketdi.",
        "## Yangi siyosatchilar",
        "1994-yilda tadbirkor Silvio Berluskoni \"Olg'a, Italiya!\" harakati bilan saylovda yutdi. Uning birinchi hukumati bir yilga ham yetmadi. 1996-yilda Romano Prodi, 1998-yilda Massimo D'Alema hukumatni boshqardi. Berluskoni keyinroq yana hokimiyatga qaytdi.",
        "## XXI asrda iqtisodiyot",
        "Italiya rivojlangan sanoat mamlakatidir. Unda kichik va oilaviy korxonalar ko'p. Turizm, moda, avtomobil va oziq-ovqat sanoati mashhur. Ammo davlat qarzi yalpi ichki mahsulotdan ancha katta, o'sish sur'ati past. 2014-yildan Matteo Rensi soliq va ta'lim sohasida islohot o'tkazdi.",
        "## Jorja Meloni",
        "2022-yil oktabrda Jorja Meloni bosh vazir bo'ldi. U Italiya tarixida bu lavozimdagi birinchi ayoldir. Hukumat Ukrainani qo'llab-quvvatlaydi va migratsiyani cheklash choralarini ko'rmoqda. 2023-yilda Shavkat Mirziyoyevning Italiyaga tashrifida strategik sheriklik o'rnatildi. Italiya universitetlari O'zbekistonda filial ochgan, arxeologlar Samarqandda ishlaydi.",
    ],
}

TOPICS = [
    topic(8, "G'arb mamlakatlarida integratsiyalashuv jarayonlarining jadallashuvi", TEXT[8], [
        tf("Yevropa Ittifoqida 27 davlat bor.", "T", "Britaniya chiqqandan keyin."),
        tf("Yevropa Ittifoqi 2012-yilda Nobel mukofotini olgan.", "T", "Tinchlik uchun."),
        tf("Turkiya Yevropa Ittifoqi a'zosi.", "F", "A'zolik masalasi hal bo'lmagan."),
        tf("Breksit — Fransiyaning ittifoqqa kirishi.", "F", "Buyuk Britaniyaning chiqishi."),
        mcq("Maastrixt shartnomasi qachon imzolandi?", ["1992-yil", "1957-yil", "2004-yil", "2016-yil"], "1993-yilda kuchga kirgan."),
        mcq("2004-yilda nechta yangi davlat qo'shildi?", ["10", "3", "27", "15"], "Eng katta kengayish."),
        mcq("Shengen hududining xususiyati nima?", ["Ichki chegara nazorati yo'q", "Umumiy armiya bor", "Faqat dengizdan kirish mumkin", "Bitta til ishlatiladi"], "29 davlat kiradi."),
        mcq("Ittifoqning asosiy muassasalari qayerda?", ["Bryussel", "London", "Rim", "Vena"], "Belgiya."),
    ], terms=[
        ("Integratsiya", "davlatlarning iqtisodiy va siyosiy birlashuvi"),
        ("Breksit", "Britaniyaning Yevropa Ittifoqidan chiqishi"),
        ("Subsidiya", "qaytarilmaydigan moliyaviy yordam"),
    ], dates=[
        ("1993-yil", "Maastrixt shartnomasi kuchga kirdi"),
        ("2002-yil", "naqd yevro muomalaga chiqdi"),
        ("2020-yil 31-yanvar", "Breksit"),
    ]),

    topic(9, "Amerika Qo'shma Shtatlari", TEXT[9], [
        tf("Barak Obama — AQSHning birinchi qora tanli prezidenti.", "T", "2008-yilda saylangan."),
        tf("AQSH qo'shinlari Afg'onistondan 2003-yilda chiqib ketgan.", "F", "2021-yil avgustda."),
        tf("2007–2008-yillardagi inqiroz AQSHdan boshlangan.", "T", "Keyin dunyoga tarqalgan."),
        tf("2024-yilgi saylovda Jozef Bayden g'olib chiqqan.", "F", "Donald Tramp."),
        mcq("1990-yillarda iqtisodiy o'sish kim davrida bo'ldi?", ["Bill Klinton", "Barak Obama", "Richard Nikson", "Jozef Bayden"], "1993–2001-yillarda prezident."),
        mcq("AQSHning ikki asosiy partiyasi qaysi?", ["Respublikachilar va demokratlar", "Konservatorlar va leyboristlar", "Yashillar va liberallar", "Sotsialistlar va radikallar"], "Hokimiyat ular orasida almashadi."),
        mcq("2003-yilda AQSH qaysi davlatga qo'shin kiritdi?", ["Iroq", "Suriya", "Eron", "Liviya"], "Saddam Husayn rejimi ag'darildi."),
        mcq("\"C5+1\" nima?", ["Markaziy Osiyo davlatlari va AQSH formati", "Harbiy samolyot", "Bojxona ittifoqi", "Valyuta"], "Birinchi sammit 2023-yilda."),
    ], terms=[
        ("Retsessiya", "iqtisodiy o'sishning pasayishi"),
        ("Boj", "chetdan kelgan tovar uchun to'lov"),
        ("Deportatsiya", "odamni mamlakatdan majburan chiqarish"),
    ], dates=[
        ("2001-yil 11-sentabr", "terror hujumlari"),
        ("2008-yil", "Obama saylandi"),
        ("2021-yil avgust", "Afg'onistondan chiqish"),
    ], people=[
        ("Bill Klinton", "AQSH prezidenti, 1993–2001"),
        ("Barak Obama", "44-prezident"),
        ("Donald Tramp", "45- va 47-prezident"),
    ]),

    topic(10, "Germaniya Federativ Respublikasi", TEXT[10], [
        tf("Angela Merkel — Germaniyaning birinchi ayol kansleri.", "T", "2005–2021-yillar."),
        tf("Birlashgandan keyin sharqiy qism g'arbiydan boyroq edi.", "F", "Ancha orqada edi."),
        tf("2015-yilda Germaniyaga ko'p qochoqlar kelgan.", "T", "Suriya va boshqa mamlakatlardan."),
        tf("Germaniyada hukumatni prezident boshqaradi.", "F", "Kansler boshqaradi."),
        mcq("Germaniya qachon birlashdi?", ["1990-yil 3-oktabr", "1998-yil", "2005-yil", "1945-yil"], "Milliy bayram."),
        mcq("1998-yilda kim kansler bo'ldi?", ["Gerxard Shryoder", "Olaf Shols", "Angela Merkel", "Fridrix Merz"], "Sotsial-demokrat."),
        mcq("Ukrainadagi urushdan keyin Germaniyada nima qimmatlashdi?", ["Energiya", "Kitob", "Dori", "Velosiped"], "Rossiya gazidan voz kechilgan."),
        mcq("Toshkentda nemis tilini nima o'rgatadi?", ["Gyote instituti", "Bundestag", "Volkswagen", "Shimoliy oqim"], "Madaniyat markazi."),
    ], terms=[
        ("Kansler", "Germaniya hukumati rahbari"),
        ("Bundestag", "Germaniya parlamenti"),
        ("Koalitsiya", "partiyalarning birgalikda hukumat tuzishi"),
    ], dates=[
        ("1990-yil 3-oktabr", "Germaniyaning birlashishi"),
        ("2005-yil", "Merkel kansler bo'ldi"),
        ("2021-yil", "Olaf Shols hukumati"),
    ], people=[
        ("Gerxard Shryoder", "kansler, 1998–2005"),
        ("Angela Merkel", "kansler, 2005–2021"),
    ]),

    topic(11, "Buyuk Britaniya", TEXT[11], [
        tf("Yelizaveta II taxtda 70 yil o'tirgan.", "T", "1952–2022-yillar."),
        tf("2014-yilda Shotlandiya Britaniyadan ajralgan.", "F", "55 foiz qolishni tanlagan."),
        tf("Toni Bler Leyboristlar partiyasidan edi.", "T", "1997-yilda g'olib chiqqan."),
        tf("Britaniya Iroq urushida qatnashmagan.", "F", "2003-yilda AQSHga qo'shilgan."),
        mcq("Breksit referendumi qachon o'tdi?", ["2016-yil", "2005-yil", "2014-yil", "2020-yil"], "52 foiz chiqishni yoqladi."),
        mcq("Qaysi bosh vazir davrida Britaniya Yevropa Ittifoqidan chiqdi?", ["Boris Jonson", "Toni Bler", "Jon Meyjor", "Gordon Braun"], "2020-yil."),
        mcq("Hozirgi Britaniya qiroli kim?", ["Karl III", "Georg VI", "Uilyam I", "Genrix VIII"], "2022-yildan."),
        mcq("2024-yilda kim bosh vazir bo'ldi?", ["Kir Starmer", "Rishi Sunak", "Tereza Mey", "Devid Kemeron"], "Leyboristlar yetakchisi."),
    ], terms=[
        ("Leyboristlar", "Britaniyaning mehnat partiyasi"),
        ("Konservatorlar", "an'analarni qadrlovchi o'ng partiya"),
        ("Proteksionizm", "ichki bozorni chet el raqobatidan himoya qilish siyosati"),
    ], dates=[
        ("1997-yil", "Toni Bler hukumati"),
        ("2016-yil", "Breksit referendumi"),
        ("2022-yil", "Karl III taxtga chiqdi"),
    ], people=[
        ("Toni Bler", "bosh vazir, 1997–2007"),
        ("Devid Kemeron", "bosh vazir, 2010–2016"),
        ("Yelizaveta II", "Britaniya qirolichasi"),
    ]),

    topic(12, "Fransiya", TEXT[12], [
        tf("Yevrotunnel 1994-yilda ochilgan.", "T", "La-Mansh bo'g'ozi ostida."),
        tf("Jak Shirak 2017-yilda prezident bo'lgan.", "F", "1995-yilda."),
        tf("Marin Le Pen saylovda Makronning raqibi bo'lgan.", "T", "2017 va 2022-yillarda."),
        tf("Fransiyada immigratsiya masalasi yo'q.", "F", "Bu muhim siyosiy masala."),
        mcq("Yevrotunnel qaysi mamlakatlarni bog'laydi?", ["Fransiya va Angliya", "Fransiya va Italiya", "Germaniya va Daniya", "Ispaniya va Marokash"], "Temiryo'l tunneli."),
        mcq("2007-yilda kim prezident bo'ldi?", ["Nikola Sarkozi", "Fransua Olland", "Fransua Mitteran", "Emmanuel Makron"], "Moliyaviy inqiroz davriga to'g'ri kelgan."),
        mcq("Postindustrial jamiyatda qaysi soha yetakchi?", ["Xizmat va axborot", "Ko'mir qazish", "Ovchilik", "Dehqonchilik"], "Og'ir sanoat ulushi kamayadi."),
        mcq("Multikulturalizm nima?", ["Turli madaniyatlarni birga saqlash siyosati", "Bitta dinni majburlash", "Savdo to'sig'i", "Harbiy reja"], "Natijalari bahsli."),
    ], terms=[
        ("Postindustrial jamiyat", "xizmat va axborot sohasi yetakchi bo'lgan jamiyat"),
        ("Immigrant", "boshqa davlatga yashash uchun ko'chib kelgan odam"),
        ("Multikulturalizm", "madaniyatlar xilma-xilligini saqlash siyosati"),
    ], dates=[
        ("1994-yil", "Yevrotunnel ochildi"),
        ("2015-yil noyabr", "Parijdagi terror hujumlari"),
        ("2017-yil", "Makron prezident bo'ldi"),
    ], people=[
        ("Jak Shirak", "prezident, 1995–2007"),
        ("Emmanuel Makron", "prezident, 2017-yildan"),
    ]),

    topic(13, "Italiya", TEXT[13], [
        tf("Jorja Meloni — Italiyaning birinchi ayol bosh vaziri.", "T", "2022-yildan."),
        tf("\"Toza qo'llar\" — sport musobaqasi.", "F", "Poraxo'rlikka qarshi tergov."),
        tf("Italiyada kichik korxonalar ko'p.", "T", "Ko'pi oilaviy."),
        tf("Italiyaning davlat qarzi yo'q.", "F", "Yalpi ichki mahsulotdan ham katta."),
        mcq("Poraxo'rlikka qarshi yirik tergov qachon boshlandi?", ["1992-yil", "1945-yil", "2014-yil", "2022-yil"], "Eski partiyalar qulagan."),
        mcq("1994-yilda kim hukumatni boshqardi?", ["Silvio Berluskoni", "Matteo Rensi", "Jorja Meloni", "Romano Prodi"], "\"Olg'a, Italiya!\" harakati."),
        mcq("Italiya va O'zbekiston strategik sheriklikni qachon o'rnatdi?", ["2023-yil", "1992-yil", "2005-yil", "2018-yil"], "Prezident tashrifi paytida."),
        mcq("Italiya hukumatlarining xususiyati qanday edi?", ["Tez-tez almashgan", "Hech qachon almashmagan", "Faqat harbiylardan iborat", "Qirol tayinlagan"], "Ellik yilda oltmishga yaqin hukumat."),
    ], terms=[
        ("Mafiya", "uyushgan jinoiy guruh"),
        ("Korrupsiya", "poraxo'rlik va mansabni suiiste'mol qilish"),
        ("Yalpi ichki mahsulot", "mamlakatda bir yilda yaratilgan tovar va xizmatlar qiymati"),
    ], dates=[
        ("1992-yil", "\"Toza qo'llar\" tergovi"),
        ("1994-yil", "Berluskonining birinchi hukumati"),
        ("2022-yil", "Jorja Meloni bosh vazir bo'ldi"),
    ], people=[
        ("Silvio Berluskoni", "tadbirkor va bosh vazir"),
        ("Jorja Meloni", "Italiya bosh vaziri"),
    ]),
]
