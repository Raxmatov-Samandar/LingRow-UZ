"""10-sinf «Jahon tarixi» (2022, Sh. Ergashev va b.) — 28–31-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Livan mustaqilligi 1943-yilda e'lon qilingan (darslikda 1948-yil).
- Iroqda A. K. Qosim 1963-yilda o'ldirilgan, A. S. Aref 1966-yilda vertolyot halokatida vafot etgan.
- Sudandagi urush hukumat bilan janubdagi nomusulmon isyonchilar o'rtasida bo'lgan (darslikda «islomiy davlat tarafdorlari»).
- Ishlaydigan birinchi lazerni 1960-yilda T. Meyman yasagan; Basov, Proxorov va Tauns Nobel mukofotini 1964-yilda olgan.
- Integral sxemani Kilbi 1958-yilda, Noys 1959-yilda yaratgan.
"""
from helpers import mcq, tf, topic

CHAPTER = "IV bob. 1945–1991-yillarda Osiyo, Afrika va Lotin Amerikasi"

TEXT = {
    28: [
        "## Suriya",
        "Fransiya mandati ostidagi Suriya 1946-yilda to'liq mustaqil bo'ldi. 1958-yilda u Misr bilan Birlashgan Arab Respublikasini tuzdi, ammo 1961-yilda undan chiqdi. Ko'p to'ntarishlardan so'ng 1970-yilda hokimiyat general Hafiz Asad qo'liga o'tdi. U o'ttiz yil yakka o'zi boshqardi.",
        "## Iroq",
        "1958-yilda harbiylar qirol Faysal II ni ag'darib, respublika e'lon qildi. 1979-yilda Saddam Husayn prezident bo'ldi. Neft daromadi mamlakatni boyitdi, lekin 1980–1988-yillarda Eron bilan urush uni holdan toydirdi. 1990-yil avgustda Iroq Kuvaytni bosib oldi. 1991-yilda xalqaro kuchlar \"Sahrodagi bo'ron\" amaliyoti bilan Kuvaytni ozod qildi.",
        "## Livan va Iordaniya",
        "Livan 1943-yilda mustaqillikka erishdi va Yaqin Sharqning savdo-bank markazi bo'ldi. 1975–1990-yillardagi fuqarolar urushi uni vayron qildi. Iordaniya 1946-yilda mustaqil bo'ldi. 1967-yilgi urushda u O'rdun daryosining g'arbiy sohilini Isroilga boy berdi, mamlakatga ko'p falastinlik qochqin keldi.",
        "## Saudiya Arabistoni",
        "Neft qazib olish qirollikni juda boy davlatga aylantirdi. Podsho Faysal tashabbusi bilan Islom konferensiyasi tashkiloti tuzildi. 1973-yilda neft narxi keskin oshgach, qirollikning dunyodagi ta'siri yanada kuchaydi.",
        "## Birlashgan Arab Amirliklari",
        "1971-yilda inglizlar chiqib ketgach, Abu Dabi, Dubay va boshqa amirliklar federatsiya tuzdi, keyin ularning soni yettiga yetdi. Neft puli yo'l, port va shaharlarga sarflandi. Dubay yirik savdo markaziga aylandi.",
    ],
    29: [
        "## Urushdan keyingi ahvol",
        "Urush yillarida Lotin Amerikasi davlatlari xomashyo sotib, valyuta jamg'ardi. Bu sanoatni rivojlantirishga imkon berdi. Biroq 1960–1970-yillarda ko'p mamlakatda harbiylar hokimiyatni egalladi. 1980-yillarda Argentina, Braziliya va boshqa davlatlar fuqarolik hukumatiga qaytdi. Mintaqada taraqqiyotning uch xil yo'li ko'rindi.",
        "## Kuba: inqilobiy yo'l",
        "1959-yil 1-yanvarda Fidel Kastro boshchiligidagi qo'zg'olonchilar diktator Batista tuzumini ag'dardi. Yangi hukumat yer va korxonalarni davlatlashtirdi, savodsizlikni tugatdi, tibbiyotni bepul qildi. AQSH dushmanlik qilgach, Kuba SSSR bilan yaqinlashdi. 1962-yilda orolga sovet raketalari o'rnatilishi Karib inqirozini keltirib chiqardi. SSSR tarqalgach, Kuba iqtisodi og'ir ahvolga tushdi.",
        "## Meksika: islohotchilik",
        "Meksika keskin burilishlarsiz, davlat sektori va xususiy biznesni birga rivojlantirdi. 1958-yilda u sanoat mahsuloti bo'yicha mintaqada birinchi o'ringa chiqdi. 1980-yillardagi inqirozda tashqi qarz va AQSHga qaramlik oshdi.",
        "## Chili: neokonservativ yo'l",
        "1970-yilda sotsialist Salvador Alyende prezident bo'lib, mis konlarini davlatlashtirdi. 1973-yil 11-sentabrda general Avgusto Pinochet harbiy to'ntarish qildi, Alyende halok bo'ldi. Pinochet erkin bozorni joriy etdi, lekin muxoliflarni qamadi va o'ldirdi, ishsizlik oshdi. 1989-yilgi saylovda demokratik kuchlar nomzodi Patrisio Eylvin g'alaba qozonib, diktatura tugadi.",
    ],
    30: [
        "## Misr",
        "1952-yilda Jamol Abdul Nosir boshchiligidagi yosh ofitserlar podshohni ag'dardi. Dehqonlarga yer berildi, 1956-yilda Suvaysh kanali davlatlashtirildi. Nosir SSSR yordamiga tayandi. Keyingi prezident Anvar Sadat AQSH bilan yaqinlashdi va 1979-yilda Isroil bilan sulh tuzdi. U 1981-yilda o'ldirildi, o'rnini Husni Muborak egalladi.",
        "## Sudan va Liviya",
        "1956-yilda mustaqil bo'lgan Sudanda shimol va janub o'rtasida uzoq urush davom etdi. Liviya 1951-yilda qirollik sifatida mustaqillikka erishdi. 1969-yilda Muammar Qazzofiy monarxiyani ag'dardi. Neft daromadi turmushni yaxshiladi, ammo siyosiy erkinlik bo'lmadi.",
        "## Tropik Afrika",
        "1945-yilda Manchesterdagi Panafrika kongressi mustaqillikni talab qildi. 1957-yilda Gana, 1960-yilda yana 17 davlat ozod bo'ldi. Odamlar tez farovonlik kutgan edi. Lekin sanoat va kadr yetishmadi, amaldorlar boylikni talon-toroj qildi, harbiy to'ntarish va qabilalar o'rtasidagi urushlar ko'paydi. Millionlab odam qochqinga aylandi.",
        "## Aparteid",
        "Janubiy Afrika Respublikasida oq tanlilar hukumati 1948-yildan aparteid — irqlarni ajratib qo'yish siyosatini yuritdi. Qora tanlilarning saylov huquqi yo'q edi, ular alohida hududlarda yashashga majbur qilindi. Kurash yetakchisi Nelson Mandela 27 yil qamoqda o'tirdi. BMT sanksiyalari va xalq harakati bosimi ostida hukumat yon berdi. 1994-yilda Mandela birinchi qora tanli prezident bo'ldi.",
    ],
    31: [
        "## Ilmiy-texnik inqilob",
        "XX asr boshida Maks Plank kvant, Albert Eynshteyn nisbiylik nazariyasini yaratdi. Asrning ikkinchi yarmida fan bevosita ishlab chiqarish kuchiga aylandi. Konveyer, robot va sintetik materiallar mehnatni yengillashtirdi. Biroq ayrim kasblar yo'qoldi, tabiat ifloslandi.",
        "## Kompyuter va aloqa",
        "1946-yilda AQSHda ENIAC elektron hisoblash mashinasi ishga tushdi, u butun bir zalni egallardi. Mikrosxema ixtiro qilingach, kompyuterlar kichraydi. 1969-yilda Internetning boshlang'ich tarmog'i ARPANET yaratildi. 1980-yillarda uyali telefonlar sotuvga chiqdi. 1960-yilda yaratilgan lazer tibbiyot, sanoat va aloqada qo'llandi.",
        "## Koinot",
        "1957-yil 4-oktabrda SSSR Yerning birinchi sun'iy yo'ldoshini uchirdi, 1961-yilda Yuriy Gagarin koinotga chiqdi. 1969-yil iyulda amerikalik Nil Armstrong Oyga birinchi bo'lib qadam qo'ydi. 1973-yilda gen muhandisligining asoslari yaratildi.",
        "## San'at",
        "Abstraksionizm vakillari buyumni emas, hissiyotni rang va shakl bilan tasvirladi. Pop-art kundalik buyum va reklamani san'at asariga aylantirdi. Keyinroq turli davr va xalqlar uslubini aralashtirgan postmodernizm yoyildi.",
        "## Adabiyot va fan",
        "Yozuvchilar urush dahshatini, keyin esa inson va tabiat munosabatini tasvirladi. Keng o'quvchiga mo'ljallangan ommaviy adabiyot — detektiv va fantastika ko'paydi. Iqtisodchi Jon Keyns davlat inqirozni yumshatish uchun iqtisodni tartibga solishi kerakligini asosladi.",
    ],
}

TOPICS = [
    topic(28, "Suriya, Iroq va Janubi-g'arbiy Osiyo mamlakatlari", TEXT[28], [
        tf("Iroq 1990-yilda Kuvaytni bosib olgan.", "T", "1991-yilda ozod qilingan."),
        tf("Suriya va Misr hech qachon birlashmagan.", "F", "1958–1961-yillarda BAR tarkibida bo'lgan."),
        tf("BAA federatsiya hisoblanadi.", "T", "Yetti amirlikdan iborat."),
        tf("Hafiz Asad Iroq prezidenti edi.", "F", "Suriyaniki."),
        mcq("Kuvaytni ozod qilish amaliyoti nima deb atalgan?", ["Sahrodagi bo'ron", "Barbarossa", "Praga bahori", "Katta sakrash"], "1991-yil."),
        mcq("Livandagi fuqarolar urushi qachon bo'lgan?", ["1975–1990", "1945–1949", "1960–1962", "1991–1999"], "Bayrut vayron bo'lgan."),
        mcq("Saudiya Arabistoni boyligining manbai nima?", ["Neft", "Paxta", "Oltin", "Choy"], "1973-yilda narx oshgan."),
        mcq("BAA qachon tuzildi?", ["1971-yil", "1946-yil", "1958-yil", "1990-yil"], "Inglizlar ketgach."),
    ], terms=[
        ("Federatsiya", "ichki mustaqil hududlardan iborat davlat"),
        ("Sanksiya", "davlatga qarshi jazo chorasi"),
        ("Amirlik", "amir boshqaradigan davlat"),
    ], dates=[
        ("1946-yil", "Suriya va Iordaniya mustaqilligi"),
        ("1980–1988-yillar", "Eron–Iroq urushi"),
        ("1991-yil", "\"Sahrodagi bo'ron\""),
    ], people=[
        ("Hafiz Asad", "Suriya prezidenti"),
        ("Saddam Husayn", "Iroq diktatori"),
        ("Podsho Faysal", "Saudiya Arabistoni hukmdori"),
    ]),

    topic(29, "Lotin Amerikasida milliy islohotchilik va taraqqiyotning boshqa yo'llari", TEXT[29], [
        tf("Kuba inqilobi 1959-yilda g'alaba qozongan.", "T", "Fidel Kastro boshchiligida."),
        tf("Pinochet saylovda g'olib chiqib prezident bo'lgan.", "F", "Harbiy to'ntarish qilgan."),
        tf("Meksika islohotchilik yo'lini tanlagan.", "T", "Davlat va xususiy sektor birga."),
        tf("Alyende Meksika prezidenti edi.", "F", "Chilining."),
        mcq("Karib inqirozi qachon bo'ldi?", ["1962-yil", "1959-yil", "1973-yil", "1989-yil"], "Kubadagi raketalar sababli."),
        mcq("Chilida 1973-yilda nima yuz berdi?", ["Harbiy to'ntarish", "Dengiz urushi", "Mustaqillik e'loni", "Neft topilishi"], "11-sentabr."),
        mcq("Kuba inqilobi kimni ag'dardi?", ["Batistani", "Kastroni", "Diasni", "Eylvinni"], "Diktator edi."),
        mcq("Chilida diktaturadan keyin kim saylandi?", ["Patrisio Eylvin", "Salvador Alyende", "Fidel Kastro", "Avgusto Pinochet"], "1989-yil saylovi."),
    ], terms=[
        ("Harbiy rejim", "hokimiyat harbiylar qo'lida bo'lgan tuzum"),
        ("Karib inqirozi", "1962-yilda SSSR va AQSH urush yoqasiga kelgan voqea"),
        ("Islohotchilik", "bosqichma-bosqich o'zgartirish yo'li"),
    ], dates=[
        ("1959-yil 1-yanvar", "Kuba inqilobi"),
        ("1962-yil", "Karib inqirozi"),
        ("1973-yil 11-sentabr", "Chilidagi to'ntarish"),
    ], people=[
        ("Fidel Kastro", "Kuba rahbari"),
        ("Salvador Alyende", "Chili prezidenti"),
        ("Avgusto Pinochet", "Chili diktatori"),
    ]),

    topic(30, "Afrikada mustaqillik, qashshoqlik va taraqqiyot muammolari", TEXT[30], [
        tf("Mandela 1994-yilda prezident bo'lgan.", "T", "Birinchi qora tanli prezident."),
        tf("Aparteid irqlar tengligini anglatadi.", "F", "Irqlarni ajratish siyosati."),
        tf("Nosir Misr rahbari bo'lgan.", "T", "1952-yil inqilobi yetakchisi."),
        tf("Liviyada monarxiyani Sadat ag'dargan.", "F", "Muammar Qazzofiy."),
        mcq("Suvaysh kanali qachon davlatlashtirildi?", ["1956-yil", "1945-yil", "1969-yil", "1981-yil"], "Nosir davrida."),
        mcq("Gana qachon mustaqil bo'ldi?", ["1957-yil", "1945-yil", "1975-yil", "1994-yil"], "Sobiq Oltin Qirg'oq."),
        mcq("1945-yilgi Panafrika kongressi qayerda o'tgan?", ["Manchesterda", "Qohirada", "Parijda", "Nyu-Yorkda"], "Mustaqillik talab qilingan."),
        mcq("Qazzofiy qaysi mamlakatni boshqargan?", ["Liviya", "Sudan", "Tunis", "Misr"], "1969-yildan."),
    ], terms=[
        ("Aparteid", "Janubiy Afrikadagi irqiy ajratish tuzumi"),
        ("Genotsid", "xalqni ataylab qirib tashlash"),
        ("Korrupsiya", "mansabdan shaxsiy foyda uchun foydalanish"),
    ], dates=[
        ("1952-yil", "Misr inqilobi"),
        ("1960-yil", "\"Afrika yili\""),
        ("1969-yil", "Qazzofiy hokimiyatda"),
        ("1994-yil", "Mandela prezident"),
    ], people=[
        ("Jamol Abdul Nosir", "Misr prezidenti"),
        ("Anvar Sadat", "Misr prezidenti"),
        ("Muammar Qazzofiy", "Liviya rahbari"),
        ("Nelson Mandela", "aparteidga qarshi kurash yetakchisi"),
    ]),

    topic(31, "XX asrning ikkinchi yarmida ilm-fan va madaniyatning rivojlanishi", TEXT[31], [
        tf("Oyga birinchi bo'lib Nil Armstrong qadam qo'ygan.", "T", "1969-yil iyulda."),
        tf("ARPANET Internetning o'tmishdoshi.", "T", "1969-yilda yaratilgan."),
        tf("Birinchi sun'iy yo'ldoshni AQSH uchirgan.", "F", "SSSR, 1957-yilda."),
        tf("ENIAC cho'ntak telefoni bo'lgan.", "F", "Katta hisoblash mashinasi."),
        mcq("Nisbiylik nazariyasini kim yaratgan?", ["Eynshteyn", "Plank", "Korolyov", "Keyns"], "Fizika inqilobi."),
        mcq("Kundalik buyum va reklamadan foydalangan san'at qaysi?", ["Pop-art", "Klassitsizm", "Barokko", "Romantizm"], "Ommaviy san'at."),
        mcq("Jon Keyns qaysi fan vakili?", ["Iqtisod", "Fizika", "Biologiya", "Tilshunoslik"], "Davlat iqtisodni tartibga solishi kerak."),
        mcq("Birinchi sun'iy yo'ldosh qachon uchirildi?", ["1957-yil 4-oktabr", "1961-yil 12-aprel", "1969-yil 21-iyul", "1946-yil 14-fevral"], "SSSRda."),
    ], terms=[
        ("Lazer", "kuchaytirilgan, yo'naltirilgan yorug'lik nuri"),
        ("Abstraksionizm", "real buyumni tasvirlamaydigan san'at yo'nalishi"),
        ("Postmodernizm", "turli uslublarni aralashtiruvchi oqim"),
    ], dates=[
        ("1957-yil 4-oktabr", "birinchi sun'iy yo'ldosh"),
        ("1961-yil 12-aprel", "Gagarin parvozi"),
        ("1969-yil", "Oyga qo'nish; ARPANET"),
    ], people=[
        ("Albert Eynshteyn", "nisbiylik nazariyasi muallifi"),
        ("Yuriy Gagarin", "birinchi kosmonavt"),
        ("Nil Armstrong", "Oyga chiqqan birinchi inson"),
        ("Jon Keyns", "ingliz iqtisodchisi"),
    ]),
]
