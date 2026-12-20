"""11-sinf «Jahon tarixi» (2018) — 9–14-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- 2002-yilda Kopengagenda o'nta davlatni qabul qilishga kelishilgan, ular 2004-yil 1-mayda a'zo bo'lgan; a'zolar soni 15 taga 1995-yilda yetgan (darslikda 1996).
- Yevropa Ittifoqi 1993-yil noyabrda, Maastrixt shartnomasi kuchga kirganda tuzilgan (darslikda 1987).
- Iqlim bo'yicha Parij kelishuvi 2015-yilda qabul qilingan (darslikda «2000-yillar boshi»).
- Shengen kelishuvi 1985-yilda imzolangan, 1990-yilda uni qo'llash konvensiyasi tuzilgan, 1995-yildan ishlagan (darslikda faqat 1990).
- Fransiyada 2017-yilgi saylovning ikkinchi turi may oyida bo'lgan (darslikda aprel).
- Italiyada kommunistik partiya o'rnida So'l demokratik partiya tuzilgan (darslikda «Liberal-sotsialistik partiya»).
- ISHIDning paydo bo'lishiga AQSh «sabab bo'ldi» degan bir tomonlama baho matnga kiritilmadi.
"""
from helpers import mcq, tf, topic

CHAPTER = "2-bob. 1991–2017-yillarda dunyo mamlakatlari"

TEXT = {
    9: [
        "## Birlashgan Yevropa",
        "G'arbiy Yevropada tovar, pul, xizmat va ishchi kuchi chegaralardan erkin o'ta boshladi. 1993-yilda Maastrixt shartnomasi kuchga kirdi va Yevropa Ittifoqi tuzildi. Fuqarolar istalgan a'zo davlatda yashash va ishlash huquqini oldi. 2002-yilda ko'p davlatlarda naqd yevro paydo bo'ldi.",
        "## Kengayish",
        "1995-yilda ittifoqda 15 davlat bor edi. 2002-yilda Kopengagendagi uchrashuvda yana o'n davlatni qabul qilishga kelishildi. Ular orasida Polsha, Vengriya, Chexiya va Boltiqbo'yi davlatlari bor edi. Bu davlatlar 2004-yilda a'zo bo'ldi.",
        "## Inqirozlar",
        "Gretsiya katta qarzga botdi. 2015-yilda u yerda Aleksis Sipras hukumati qarz shartlarini yumshatishni talab qildi. Italiya va Ispaniyaning ham qarzi ko'p edi. 2017-yil oktabrda Kataloniyada mustaqillik haqida referendum o'tdi, lekin Madrid uni tan olmadi.",
        "## Brexit",
        "2016-yil iyunda Buyuk Britaniyada referendum o'tkazildi. Qatnashganlarning yarmidan ko'pi Yevropa Ittifoqidan chiqishni yoqladi. Bu ittifoq uchun katta zarba bo'ldi.",
        "## AQSh bilan munosabatlar",
        "1990-yilda Transatlantik deklaratsiya imzolandi: tomonlar muhim masalalarda maslahatlashadigan bo'ldi. 2007-yilda Transatlantik iqtisodiy kengash tuzildi. Ammo qarashlar har doim ham bir xil emas. Yevropa ko'proq muzokarani, AQSh esa ba'zan kuch ishlatishni afzal ko'rdi. 2017-yilda Donald Tramp iqlim bo'yicha Parij kelishuvidan chiqishini e'lon qildi.",
    ],
    10: [
        "## Klinton davri",
        "1992-yilgi saylovda demokrat Bill Klinton amaldagi prezident Jorj Bushni yengdi. Uning davrida iqtisodiyot o'sdi, ishsizlik va inflatsiya pasaydi. Hukumat ijtimoiy sohaga ko'proq pul ajratdi. 1996-yilda Klinton ikkinchi marta saylandi. Byudjet ham tartibga keltirildi.",
        "## Texnologiya yetakchisi",
        "XXI asr boshida yangi texnologiyalarga sarflanadigan mablag'ning uchdan biri AQShga to'g'ri kelar edi. 2000-yilda kichik Jorj Bush prezident bo'ldi. 2001-yil 11-sentabrdagi terrordan keyin AQSh Afg'oniston va Iroqqa qo'shin kiritdi.",
        "## Katta inqiroz",
        "2007–2008-yillarda AQShning moliya sohasida boshlangan inqiroz butun dunyoga tarqaldi. 2009-yilda jahon ishlab chiqarishi kamaydi, ishsizlar soni 200 millionga yaqinlashdi. Uni 1930-yillardagi Buyuk depressiya bilan solishtirishdi. Ko'p odam uyidan ayrildi, banklar yopildi.",
        "## Barak Obama",
        "2008-yilda demokrat Barak Obama prezident etib saylandi. U AQShning birinchi qora tanli prezidenti bo'ldi. 2009-yilda unga Nobel tinchlik mukofoti berildi. Ammo Iroq va Suriyadagi urushlar, ISHID terrorchilarining kuchayishi uning obro'siga ta'sir qildi.",
        "## Donald Tramp",
        "2016-yilda respublikachi Donald Tramp Xillari Klintonni yengdi. U \"Amerikaning buyukligini tiklash\"ni va'da qildi. Saylovga Rossiya aralashgani haqida tergov boshlandi. 2017-yil noyabrda Tramp Xitoyga borib, katta savdo kelishuvlariga erishdi.",
    ],
    11: [
        "## Birlashgan mamlakat",
        "1990-yil 3-oktabrda Germaniya birlashdi. Sobiq GDR iqtisodiyoti qoloq edi. Uni bozor tizimiga o'tkazish uchun g'arbiy Germaniya katta mablag' sarfladi. 1990-yillarda mamlakat kuchli bo'lib qoldi, lekin ishsizlik juda oshdi. Sharqda ko'p eski zavodlar yopildi.",
        "## Shryoder islohotlari",
        "1998-yilgi saylovda sotsial-demokratlar g'olib chiqdi, Gerxard Shryoder kansler bo'ldi. U kichik va o'rta biznesni qo'lladi, pensiya, tibbiyot va sug'urta tizimini isloh qildi. Asosiy maqsad ishsizlikni kamaytirish edi. Bu islohotlar keyinchalik iqtisodiyotni kuchaytirdi.",
        "## Merkel davri",
        "2005-yil noyabrda Angela Merkel kansler etib saylandi. U bu lavozimdagi birinchi ayol edi. 2008–2009-yillardagi inqiroz Germaniyaga ham zarar yetkazdi, ammo iqtisodiyot tiklandi. Germaniya Yevropa Ittifoqining yetakchisiga aylandi.",
        "## Rossiya masalasi",
        "2014-yilda Germaniya Qrimning qo'shib olinishini qoraladi va Rossiyaga qarshi sanksiyalarga qo'shildi. Merkel Minsk muzokaralarida ham qatnashdi. 2015-yil mayda u urush qurbonlarini xotirlash uchun Moskvaga bordi.",
        "## Qochoqlar va saylov",
        "2015-yilda Suriya va boshqa mamlakatlardan juda ko'p qochoq keldi. Ularning yangi hayotga moslashishi qiyin kechdi, jamiyatda bahslar kuchaydi. 2017-yil sentabrda Merkel bloki 33 foiz ovoz oldi va hukumat tuzish uchun uzoq muzokara olib bordi.",
    ],
    12: [
        "## Konservatorlar davri",
        "1990-yilda Margaret Tetcher o'rniga Jon Meyjor bosh vazir bo'ldi. U Tetcher yo'lini yumshoqroq davom ettirdi. 1990-yillar boshida iqtisodiyot tushkunlikka uchradi, narxlar oshdi. Keyin o'sish boshlansa ham, partiyaning obro'si tiklanmadi.",
        "## Yangi leyboristlar",
        "1997-yil mayda Toni Bler boshchiligidagi leyboristlar g'olib chiqdi. 1999-yilda Shotlandiya va Uelsda mahalliy parlamentlarga saylov o'tdi. Iqtisodiyot o'sdi, ishsizlik kamaydi. Bler AQShning eng yaqin ittifoqchisi edi. 1998-yilda Shimoliy Irlandiyada tinchlik kelishuvi imzolandi.",
        "## Iroq urushi",
        "2003-yilda Britaniya AQSh bilan birga Iroqdagi urushga kirdi. Ko'p inglizlar bunga qarshi chiqdi, vazir Robin Kuk iste'foga ketdi. 2005-yil iyulda Londonda terrorchilar metro va avtobusda portlash uyushtirdi. 2007-yilda Bler o'rniga Gordon Braun keldi.",
        "## Kemeron",
        "2010-yilda konservator Devid Kemeron bosh vazir bo'ldi. Hukumat davlat xarajatlarini qisqartirdi. 2014-yilda Shotlandiyada mustaqillik haqida referendum o'tdi, 45 foiz odam ajralishni yoqladi. Shotlandiya Britaniya tarkibida qoldi.",
        "## Yevropadan chiqish",
        "2016-yil iyundagi referendumda 52 foizga yaqin odam Yevropa Ittifoqidan chiqish uchun ovoz berdi. Kemeron iste'foga chiqdi, uning o'rniga Tereza Mey keldi. Chiqish tarafdorlari mamlakat o'z qonun va chegaralarini o'zi boshqarishini istadi.",
    ],
    13: [
        "## Mitteran va birlashgan Yevropa",
        "1990-yillar boshida Fransiyani sotsialist Fransua Mitteran boshqardi. U Germaniya bilan yaqinlashdi va Yevropani birlashtirishga katta hissa qo'shdi. Shengen kelishuvi tufayli odamlar ko'p davlat chegarasidan vizasiz va tekshiruvsiz o'tadigan bo'ldi.",
        "## O'nglarning qaytishi",
        "Iqtisodiyot sekin o'sdi, ishsizlik ko'paydi. 1993-yilda o'ng kuchlar parlament saylovida katta g'alaba qozondi. 1995-yilda Jak Shirak prezident bo'ldi. U ishsizlik va tengsizlikka qarshi kurashni va'da qildi. U 2002-yilda yana saylandi.",
        "## Yangi jamiyat",
        "Elektronika va informatika tez rivojlandi. Tezligi soatiga 300 kilometrga yetadigan poyezdlar qatnadi. 1994-yil mayda La-Mansh bo'g'ozi ostidan Angliyaga olib boradigan tunnel ochildi. Ko'mir va metallurgiya kabi eski sohalar esa qisqardi.",
        "## Sarkozi va Olland",
        "2007-yilda Nikolya Sarkozi, 2012-yilda sotsialist Fransua Olland saylandi. 2015-yil noyabrda Parijda terrorchilar 130 kishini o'ldirdi. Javobgarlikni ISHID o'z zimmasiga oldi. Qochoqlar masalasi ham jamiyatni ikkiga bo'ldi. Mamlakatda favqulodda holat joriy qilindi.",
        "## Emmanyuel Makron",
        "Olland 2017-yilgi saylovda qatnashmadi. \"Olg'a!\" harakati yetakchisi Emmanyuel Makron may oyidagi ikkinchi turda Milliy front vakili Marin Le Penni yengdi. Le Pen 34 foizga yaqin ovoz oldi. Bu o'ng kuchlarning ta'siri oshganini ko'rsatdi.",
    ],
    14: [
        "## Korrupsiya va mafiya",
        "Italiyada sanoat kompyuter va robotlar bilan yangilandi, bunda kichik korxonalar oldinda bordi. Ammo siyosatda tartibsizlik ko'p edi. Hukumatlar tez-tez almashar, ba'zi amaldorlar mafiya bilan bog'langan edi.",
        "## Halol qo'llar",
        "1992-yil fevralda sudyalar \"Halol qo'llar\" tergovini boshladi. Katta partiyalar rahbarlari, vazirlar va tadbirkorlar pora olgani aniqlandi. 20 mingga yaqin odam tergov qilindi, uch mingga yaqini qamoqqa olindi. Xristian-demokratlar va sotsialistlar partiyasi tarqalib ketdi.",
        "## Yangi partiyalar",
        "1993-yilgi referendumdan keyin saylov tizimi o'zgardi. 1994-yilda Silvio Berluskoni \"Olg'a, Italiya!\" partiyasi bilan g'olib chiqdi. Uning birinchi hukumati shu yil oxirida quladi. 1996-yildan so'l markazchilar boshqardi: avval Romano Prodi, keyin Massimo D'Alema. Berluskoni 2001 va 2008-yillarda hokimiyatga qaytdi.",
        "## Iqtisodiyot",
        "Italiya rivojlangan sanoat mamlakati, lekin uning o'sishi sekin. Davlat qarzi yalpi mahsulotning 130 foiziga yetdi. Yuqori texnologiyada boshqa yetakchi davlatlardan orqada qoldi.",
        "## Rensi va Jentiloni",
        "2014-yil fevralda Matteo Rensi bosh vazir bo'ldi. U soliqlarni kamaytirish va ta'limni isloh qilishni boshladi. 2016-yil dekabrda konstitutsiyani o'zgartirish haqidagi referendumda yutqazib, iste'foga chiqdi. Uning ishini Paolo Jentiloni davom ettirdi. Bank, turizm va sport sohalariga e'tibor oshdi.",
    ],
}

TOPICS = [
    topic(9, "G'arbda integratsiya. Yevropa Ittifoqi va AQSh", TEXT[9], [
        tf("Maastrixt shartnomasi 1993-yilda kuchga kirgan.", "T", "Yevropa Ittifoqi shunda tuzilgan."),
        tf("Yevropa Ittifoqiga 2004-yilda faqat bitta davlat qo'shilgan.", "F", "O'n davlat qo'shilgan."),
        tf("Madrid Kataloniya referendumini tan olmagan.", "T", "2017-yil oktabrda o'tgan."),
        tf("Donald Tramp Parij iqlim kelishuvini kengaytirishni taklif qilgan.", "F", "U AQSh kelishuvdan chiqishini e'lon qilgan."),
        mcq("Naqd yevro qachon paydo bo'ldi?", ["2002-yil", "1990-yil", "1995-yil", "2016-yil"], "Buyuk Britaniya unga qo'shilmagan."),
        mcq("2015-yilda qaysi davlatda qarz inqirozi keskinlashdi?", ["Gretsiya", "Germaniya", "Daniya", "Polsha"], "Aleksis Sipras hukumati davri."),
        mcq("2016-yil iyundagi Britaniya referendumi nima haqida edi?", ["Yevropa Ittifoqidan chiqish", "Yevroga o'tish", "Shotlandiya mustaqilligi", "Yangi konstitutsiya"], "Ko'pchilik chiqishni yoqlagan."),
        mcq("1990-yilda AQSh va Yevropa qaysi hujjatni imzoladi?", ["Transatlantik deklaratsiya", "Maastrixt shartnomasi", "Deyton kelishuvi", "Parij kelishuvi"], "Maslahatlashib ishlash haqida."),
    ], terms=[
        ("Integratsiya", "davlatlarning iqtisodiy va siyosiy birlashuvi"),
        ("Subsidiya", "davlat yoki tashkilot beradigan pul yordami"),
        ("Brexit", "Buyuk Britaniyaning Yevropa Ittifoqidan chiqishi"),
    ], dates=[
        ("1993-yil", "Yevropa Ittifoqi tuzildi"),
        ("2002-yil", "naqd yevro muomalaga kirdi"),
        ("2004-yil", "o'n yangi a'zo"),
        ("2016-yil iyun", "Britaniyadagi referendum"),
    ], people=[("Aleksis Sipras", "Gretsiya bosh vaziri")]),

    topic(10, "1991–2017-yillarda Amerika Qo'shma Shtatlari", TEXT[10], [
        tf("Bill Klinton demokratlar partiyasidan edi.", "T", "1992 va 1996-yillarda saylangan."),
        tf("2008-yilgi inqiroz Yaponiyada boshlangan.", "F", "AQShning moliya sohasida boshlangan."),
        tf("Barak Obama Nobel tinchlik mukofotini olgan.", "T", "2009-yilda."),
        tf("2016-yilgi saylovda Xillari Klinton prezident bo'lgan.", "F", "Donald Tramp g'olib chiqqan."),
        mcq("Jahon inqirozini nima bilan solishtirishdi?", ["Buyuk depressiya bilan", "Sovuq urush bilan", "Sanoat inqilobi bilan", "Uotergeyt bilan"], "1930-yillardagi og'ir inqiroz."),
        mcq("2000-yilda kim prezident etib saylandi?", ["Kichik Jorj Bush", "Barak Obama", "Bill Klinton", "Donald Tramp"], "Respublikachi."),
        mcq("2001-yil 11-sentabrdan keyin AQSh avval qaysi davlatga qo'shin kiritdi?", ["Afg'oniston", "Suriya", "Eron", "Liviya"], "Keyin 2003-yilda Iroqqa."),
        mcq("Donald Tramp qaysi partiyadan edi?", ["Respublikachilar", "Demokratlar", "Leyboristlar", "Yashillar"], "2016-yilda g'olib chiqdi."),
    ], terms=[
        ("Retsessiya", "iqtisodiyotda ishlab chiqarishning pasayishi"),
        ("Demokratlar va respublikachilar", "AQShning ikki asosiy partiyasi"),
        ("Yalpi ichki mahsulot", "mamlakatda bir yilda yaratilgan tovar va xizmatlar qiymati"),
    ], dates=[
        ("1992-yil", "Bill Klinton saylandi"),
        ("2001-yil 11-sentabr", "terrorchilik hujumlari"),
        ("2008-yil", "Barak Obama saylandi"),
        ("2016-yil", "Donald Tramp saylandi"),
    ], people=[
        ("Bill Klinton", "AQSh prezidenti, 1993–2001"),
        ("Barak Obama", "AQSh prezidenti, 2009–2017"),
        ("Donald Tramp", "2017-yilda ish boshlagan AQSh prezidenti"),
    ]),

    topic(11, "1991–2017-yillarda Germaniya Federativ Respublikasi", TEXT[11], [
        tf("Germaniya 1990-yil 3-oktabrda birlashgan.", "T", "Sobiq GDR yagona davlatga qo'shildi."),
        tf("Birlashuvdan keyin sharqiy yerlar iqtisodiyoti g'arbiydan kuchli edi.", "F", "Sharqiy qism qoloq edi."),
        tf("Angela Merkel Germaniyaning birinchi ayol kansleri.", "T", "2005-yilda saylangan."),
        tf("Germaniya 2014-yilda Qrimning qo'shib olinishini qo'llagan.", "F", "Qoralagan va sanksiyalarga qo'shilgan."),
        mcq("1998-yilda kim kansler bo'ldi?", ["Gerxard Shryoder", "Angela Merkel", "Helmut Kol", "Toni Bler"], "Sotsial-demokrat."),
        mcq("2015-yilda Germaniya jamiyatida qaysi masala keskinlashdi?", ["Qochoqlar", "Yevroga o'tish", "Berlin devori", "Dengiz chegarasi"], "Ko'pi Suriyadan kelgan."),
        mcq("2017-yilgi saylovda Merkel bloki necha foiz ovoz oldi?", ["33", "52", "45", "66"], "Hukumat tuzish qiyin kechdi."),
        mcq("Shryoder islohotlarining asosiy maqsadi nima edi?", ["Ishsizlikni kamaytirish", "Armiyani kattalashtirish", "Yevropa Ittifoqidan chiqish", "Banklarni yopish"], "Kichik biznes qo'llab-quvvatlandi."),
    ], terms=[
        ("Kansler", "Germaniya hukumati rahbari"),
        ("Bundestag", "Germaniya parlamenti"),
        ("Koalitsiya", "partiyalarning birga hukumat tuzishi"),
    ], dates=[
        ("1990-yil 3-oktabr", "Germaniya birlashdi"),
        ("1998-yil", "Gerxard Shryoder kansler bo'ldi"),
        ("2005-yil noyabr", "Angela Merkel kansler bo'ldi"),
    ], people=[
        ("Gerxard Shryoder", "Germaniya kansleri, 1998–2005"),
        ("Angela Merkel", "2005-yildan Germaniya kansleri"),
    ]),

    topic(12, "1991–2017-yillarda Buyuk Britaniya", TEXT[12], [
        tf("Toni Bler leyboristlar yetakchisi edi.", "T", "1997-yilda bosh vazir bo'lgan."),
        tf("Shotlandiya 2014-yilda Britaniyadan ajralgan.", "F", "Referendumda ko'pchilik qolishni yoqlagan."),
        tf("Robin Kuk Iroq urushiga qarshi chiqib, iste'foga ketgan.", "T", "2003-yilda."),
        tf("Devid Kemeron 2016-yilgi referendumdan keyin ham lavozimida qolgan.", "F", "Iste'foga chiqqan, o'rniga Tereza Mey kelgan."),
        mcq("Margaret Tetcher o'rniga kim keldi?", ["Jon Meyjor", "Toni Bler", "Gordon Braun", "Tereza Mey"], "1990-yilda."),
        mcq("2005-yil iyulda Londonda nima bo'ldi?", ["Terrorchilik portlashlari", "Olimpiada", "Referendum", "Yevroga o'tish"], "Metro va avtobusda."),
        mcq("Shotlandiya va Uelsda mahalliy parlament saylovlari qachon o'tdi?", ["1999-yil", "1990-yil", "2007-yil", "2016-yil"], "Bler hukumati islohoti."),
        mcq("2008-yilgi inqiroz paytida bosh vazir kim edi?", ["Gordon Braun", "Jon Meyjor", "Devid Kemeron", "Margaret Tetcher"], "U banklarni qutqarish choralarini ko'rdi."),
    ], terms=[
        ("Leyboristlar", "Britaniyaning ishchilar manfaatini himoya qilgan so'l partiyasi"),
        ("Konservatorlar", "Britaniyaning an'anaviy o'ng partiyasi"),
        ("Avtonomiya", "hududning ichki ishlarini o'zi boshqarish huquqi"),
    ], dates=[
        ("1997-yil may", "leyboristlar g'alabasi"),
        ("2003-yil", "Iroq urushida qatnashish"),
        ("2014-yil", "Shotlandiya referendumi"),
        ("2016-yil iyun", "Yevropa Ittifoqidan chiqish referendumi"),
    ], people=[
        ("Toni Bler", "bosh vazir, 1997–2007"),
        ("Devid Kemeron", "bosh vazir, 2010–2016"),
        ("Tereza Mey", "2016-yilda bosh vazir bo'lgan"),
    ]),

    topic(13, "1991–2017-yillarda Fransiya", TEXT[13], [
        tf("La-Mansh ostidagi tunnel 1994-yilda ochilgan.", "T", "Fransiyani Angliya bilan bog'laydi."),
        tf("Fransua Mitteran Yevropa birlashuviga qarshi edi.", "F", "U faol tarafdor edi."),
        tf("Emmanyuel Makron 2017-yilda Marin Le Penni yenggan.", "T", "Ikkinchi turda."),
        tf("Jak Shirak sotsialistlar partiyasidan saylangan.", "F", "U o'ng kuchlar vakili edi."),
        mcq("Shengen kelishuvi nima berdi?", ["Chegaradan tekshiruvsiz o'tish", "Yagona armiya", "Yagona prezident", "Bepul ta'lim"], "Vizasiz harakat imkoni."),
        mcq("2015-yil noyabrdagi Parij hujumlarini kim o'z zimmasiga oldi?", ["ISHID", "Milliy front", "\"Qizil brigadalar\"", "\"Olg'a!\" harakati"], "130 kishi halok bo'lgan."),
        mcq("2012-yilda kim prezident bo'ldi?", ["Fransua Olland", "Nikolya Sarkozi", "Jak Shirak", "Emmanyuel Makron"], "Sotsialist."),
        mcq("Postindustrial jamiyatda qaysi soha tez o'sdi?", ["Informatika", "Ko'mir qazish", "Metallurgiya", "To'quvchilik"], "Eski og'ir sanoat qisqardi."),
    ], terms=[
        ("Postindustrial jamiyat", "xizmat, bilim va axborot asosiy o'rin tutadigan jamiyat"),
        ("Multikulturalizm", "turli madaniyatlarning yonma-yon yashashini qo'llaydigan siyosat"),
        ("Shengen hududi", "ichki chegaralarida tekshiruv yo'q davlatlar hududi"),
    ], dates=[
        ("1994-yil may", "Yevrotunnel ochildi"),
        ("1995-yil", "Jak Shirak saylandi"),
        ("2015-yil noyabr", "Parijdagi terror"),
        ("2017-yil may", "Emmanyuel Makron saylandi"),
    ], people=[
        ("Fransua Mitteran", "prezident, 1981–1995"),
        ("Jak Shirak", "prezident, 1995–2007"),
        ("Emmanyuel Makron", "2017-yilda saylangan prezident"),
    ]),

    topic(14, "1991–2017-yillarda Italiya", TEXT[14], [
        tf("\"Halol qo'llar\" tergovi 1992-yilda boshlangan.", "T", "Korrupsiyaga qarshi qaratilgan."),
        tf("\"Halol qo'llar\"dan keyin eski partiyalar kuchaygan.", "F", "Ular tarqalib ketgan."),
        tf("Silvio Berluskoni \"Olg'a, Italiya!\" partiyasini boshqargan.", "T", "1994-yilda birinchi marta g'olib chiqqan."),
        tf("Italiyaning davlat qarzi deyarli yo'q.", "F", "Yalpi mahsulotning 130 foiziga yetgan."),
        mcq("Amaldorlar korrupsiyasi kim bilan bog'liq edi?", ["Mafiya bilan", "Talabalar bilan", "Sportchilar bilan", "Dehqonlar bilan"], "Sudlar bu aloqani fosh qildi."),
        mcq("2014-yilda kim bosh vazir bo'ldi?", ["Matteo Rensi", "Romano Prodi", "Paolo Jentiloni", "Massimo D'Alema"], "Soliq va ta'lim islohotlarini boshladi."),
        mcq("1993-yilgi referendum nimani o'zgartirdi?", ["Saylov tizimini", "Pul birligini", "Poytaxtni", "Davlat tilini"], "Proporsional tizimdan voz kechildi."),
        mcq("1996-yildan Italiyani qaysi kuchlar boshqardi?", ["So'l markazchilar", "Neofashistlar", "Harbiylar", "Monarxistlar"], "Romano Prodi hukumati."),
    ], terms=[
        ("Proporsional saylov", "o'rinlar partiyalar olgan ovozga qarab bo'linadigan tizim"),
        ("Mafiya", "yashirin jinoiy tashkilot"),
        ("Neofashizm", "fashizm g'oyalarini davom ettiradigan o'ta o'ng oqim"),
    ], dates=[
        ("1992-yil fevral", "\"Halol qo'llar\" tergovi"),
        ("1994-yil", "Berluskonining birinchi hukumati"),
        ("2016-yil dekabr", "Paolo Jentiloni bosh vazir bo'ldi"),
    ], people=[
        ("Silvio Berluskoni", "tadbirkor, bir necha marta bosh vazir"),
        ("Romano Prodi", "so'l markazchilar yetakchisi, bosh vazir"),
        ("Matteo Rensi", "bosh vazir, 2014–2016"),
    ]),
]
