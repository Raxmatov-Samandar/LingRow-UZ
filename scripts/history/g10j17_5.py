"""10-sinf «Jahon tarixi» (2017, Sh. Ergashev, B. Xodjayev, J. Abdullayev) — 24–29-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- «Katta sakrash» 1958–1960, «madaniy inqilob» 1966–1976-yillarda (darslikda 1960- va 1970-yillar).
- Xitoy yadro quroliga 1964-yilda ega bo'lgan (darslikda 1980-yillar); BMTdagi o'rni 1971-yilda tiklangan.
- Pokiston mustaqilligi 1947-yil 14-avgustda nishonlanadi.
- Erondagi taqiqlar ro'yxati qisqartirildi (kitob umuman taqiqlanmagan).
- Elektron pochta 1971-yilda yaratilgan (darslikda 1972).
"""
from helpers import mcq, tf, topic

CHAPTER = "3-bo'lim. 1946–1991-yillarda dunyo mamlakatlari"

TEXT = {
    24: [
        "## Fuqarolar urushi",
        "Yaponiya yengilgach, Xitoyda Gomindan va kommunistlar yana to'qnashdi. 1946-yilda fuqarolar urushi qayta boshlandi. AQSH Chan Kayshiga, SSSR Mao Szedunga yordam berdi. Iqtisodiy inqiroz va poraxo'rlik Gomindanni zaiflashtirdi. Dehqonlarga yer va'da qilgan kommunistlar esa kuchaydi.",
        "## Xitoy Xalq Respublikasi",
        "1949-yil 1-oktabrda Pekinda Xitoy Xalq Respublikasi e'lon qilindi. Chan Kayshi Tayvan oroliga chekindi. Yangi hokimiyat yer islohoti o'tkazdi va SSSR yordamida sanoat qura boshladi.",
        "## Og'ir tajribalar",
        "1958-yilda Mao \"Katta sakrash\"ni e'lon qildi. Dehqonlar kommunalarga birlashtirildi, uylarda po'lat eritildi. Natijada dahshatli ocharchilik millionlab odamni halok qildi. 1966–1976-yillardagi \"madaniy inqilob\"da yoshlar — \"qizil gvardiyachilar\" ziyolilarni ta'qib qildi, tarixiy yodgorliklarni buzdi.",
        "## Den Syaopin islohotlari",
        "Mao 1976-yilda vafot etdi. 1978-yildan Den Syaopin iqtisodiyotni isloh qildi. Yer oilalarga pudratga berildi, dengiz bo'yida erkin iqtisodiy hududlar ochildi. Xitoy o'zini oziq-ovqat bilan ta'minladi va mahsulot eksport qila boshladi.",
        "## Tyananmin va tashqi siyosat",
        "1971-yilda Xitoy BMTda Tayvan o'rnini egalladi, AQSH bilan munosabat yaxshilandi. U 1964-yildan yadro davlati edi. 1989-yilda talabalar Pekinning Tyananmin maydonida demokratiya talab qildi. Hukumat qo'shin yubordi, ko'p odam halok bo'ldi. Iqtisodiy islohotlar esa davom etdi.",
    ],
    25: [
        "## Mustaqillik va bo'linish",
        "Urushdan holdan toygan Britaniya Hindistonni tark etishga qaror qildi. Hindlar va musulmonlar kelisha olmagani sababli mamlakat ikkiga bo'lindi. 1947-yil avgust o'rtasida Hindiston va Pokiston mustaqil bo'ldi. Hindiston hukumatini Javoharlal Neru, Pokistonnikini Liyoqat Alixon boshqardi.",
        "## Fojiali ko'chish",
        "Millionlab hind va musulmon chegaradan u yoq-bu yoqqa ko'chdi. Yo'lda yuz minglab kishi qirildi. Tinchlikka chaqirgan Maxatma Gandi 1948-yil yanvarda mutaassib tomonidan o'ldirildi. Bu o'lim butun dunyoni larzaga soldi.",
        "## Hindistonning rivojlanishi",
        "Konstitutsiya barcha tabaqalarga teng huquq berdi. Saylovlar muntazam o'tdi va Hindiston dunyodagi eng yirik demokratiyaga aylandi. Davlat og'ir sanoat qurdi. 1960-yillar oxiridan yangi bug'doy navlari ekilib, \"yashil inqilob\" boshlandi. 1980-yillarda mamlakat o'zini g'alla bilan ta'minladi. Bu davrda hukumatni asosan Neruning qizi Indira Gandi boshqardi. U 1984-yilda o'ldirildi.",
        "## Toshkent uchrashuvi",
        "Kashmir masalasi ikki davlat o'rtasida urushlarga sabab bo'ldi. 1966-yil yanvarda Toshkentda Hindiston va Pokiston rahbarlari uchrashib, urushni to'xtatish haqida deklaratsiya imzoladi. Neru Qo'shilmaslik harakatining asoschilaridan edi.",
        "## Pokiston",
        "Pokistonda harbiylar hokimiyatni bir necha marta egalladi. 1971-yilda sharqiy qism ajralib, Bangladesh davlati tuzildi. 1977-yilda general Ziyo ul-Haq to'ntarish qildi. 1988-yilgi saylovdan so'ng Benazir Bxutto musulmon mamlakatdagi birinchi ayol bosh vazir bo'ldi.",
    ],
    26: [
        "## Turkiya",
        "Urushdan keyin Turkiya AQSHdan yordam oldi va 1952-yilda NATOga kirdi. Siyosatda armiya kuchli edi: 1960, 1971 va 1980-yillarda harbiylar hukumatni almashtirdi. 1980-yilda hokimiyatni general Kenan Evren oldi.",
        "## Turg'ut O'zol islohotlari",
        "1983-yilda bosh vazir bo'lgan Turg'ut O'zol xususiylashtirish, eksport va erkin iqtisodiy hududlarni rivojlantirdi. Turkiya tez o'sdi. 1989-yilda u prezident etib saylandi va mustaqil bo'lgan O'zbekistonni ham birinchilardan tan oldi.",
        "## Eronda \"oq inqilob\"",
        "1950-yillar boshida bosh vazir Musaddiq neftni milliylashtirdi, ammo to'ntarish bilan ag'darildi. 1963-yildan shoh Muhammad Rizo \"oq inqilob\"ni boshladi: yer islohoti o'tkazildi, sanoat qurildi, ayollarga saylov huquqi berildi. Biroq shoh muxoliflarni ta'qib qildi, boylik teng taqsimlanmadi.",
        "## Islom inqilobi",
        "1979-yil fevralda shoh rejimi ag'darildi. Oyatulloh Humayniy boshchiligida Eron Islom Respublikasi tuzildi va diniy qonunlar joriy qilindi. 1980–1988-yillarda Iroq bilan og'ir urush bo'ldi, yuz minglab kishi halok bo'ldi.",
        "## Afg'oniston",
        "Zohirshoh davrida mamlakat tinch, ammo qoloq edi. 1973-yilda Muhammad Dovud uni taxtdan ag'dardi. 1978-yil aprelda kommunistlar hokimiyatni egalladi. 1979-yil dekabrda sovet qo'shini kirdi. Mujohidlar unga qarshi o'n yil jang qildi, millionlab kishi qochoqqa aylandi. 1989-yilda sovet qo'shini chiqib ketdi, biroq Najibulloh hukumati bilan urush davom etdi.",
    ],
    27: [
        "## Umumiy manzara",
        "Ikkinchi jahon urushi yillarida Lotin Amerikasi xomashyo sotib boyidi. Keyin ko'p davlatda kuchli prezident yoki harbiylar hokimiyati o'rnatildi. 1979-yilda Nikaraguada inqilob diktatorni ag'dardi. 1980-yillarda Argentina, Braziliya, Urugvay va boshqa davlatlarda harbiylar o'rnini saylangan hukumatlar egalladi.",
        "## Kuba: inqilob yo'li",
        "1959-yil 1-yanvarda Fidel Kastro boshchiligidagi qo'zg'olonchilar Kubada g'alaba qozondi. Yangi hukumat yer va zavodlarni milliylashtirdi. AQSH Kubani qamal qildi, Kastro esa SSSR bilan yaqinlashdi. 1962-yilda orolga sovet raketalari joylashtirilishi dunyoni yadro urushiga yaqinlashtirdi. Kubada savodsizlik tugatildi, bepul tibbiyot yaratildi, ammo boshqa partiyalarga yo'l berilmadi.",
        "## Chili: harbiy diktatura",
        "1970-yilda sotsialist Salvador Alyende prezident bo'ldi va chuqur islohotlar boshladi. 1973-yil 11-sentabrda general Augusto Pinochet to'ntarish qildi, Alyende halok bo'ldi. Minglab kishi qamaldi va o'ldirildi. Bozor islohotlari iqtisodiyotni o'stirdi, lekin kambag'allar qiynaldi. 1989-yilgi saylovda Patrisio Eylvin yutdi va diktatura tugadi.",
        "## Meksika: islohot yo'li",
        "Meksika inqilobsiz va diktaturasiz, asta-sekin islohot yo'lini tanladi. Davlat neft va yirik sanoatni boshqardi. 1958-yilda mamlakat sanoat hajmi bo'yicha mintaqada birinchi o'ringa chiqdi.",
        "## 1980-yillar",
        "1980-yillarda ko'p davlat katta tashqi qarzga botdi. Narxlar oshdi, ishsizlik ko'paydi. AQSHga qaramlik kuchaydi.",
    ],
    28: [
        "## Ozodlik harakatining kuchayishi",
        "1945-yilda Manchesterda o'tgan V Panafrika kongressi mustamlakachilikni tugatishni talab qildi. Urushda yengilgan yoki zaiflashgan Yevropa davlatlari Afrikani ushlab tura olmadi. 1957-yilda Gana mustaqil bo'ldi. Uning rahbari Kvame Nkruma butun qit'aga o'rnak ko'rsatdi.",
        "## \"Afrika yili\"",
        "1960-yilda birdaniga 17 ta davlat mustaqillikka erishdi. Shu sababli u \"Afrika yili\" deb ataladi. Ular orasida Nigeriya, Kongo, Senegal va Somali bor edi. 1962-yilda Jazoir uzoq urushdan keyin ozod bo'ldi. 1975-yilda Portugaliya mustamlakalari Angola va Mozambik ham mustaqil bo'ldi.",
        "## Qiyinchiliklar",
        "Yangi davlatlarda mutaxassis, sanoat va boshqaruv tajribasi yetishmasdi. Iqtisodiyot bitta xomashyoga tayanardi. AQSH va SSSR ham ta'sir uchun kurashdi. Ko'p davlatda harbiy to'ntarishlar bo'ldi, poraxo'rlik avj oldi.",
        "## Sun'iy chegaralar",
        "Chegaralarni mustamlakachilar chizgan edi. Ular bir xalqni ikkiga bo'lgan yoki dushman qabilalarni bir davlatga qo'shgan edi. Bu etnik urushlar va millionlab qochoqlarga sabab bo'ldi. Nigeriya va Kongodagi urushlarda juda ko'p odam halok bo'ldi.",
        "## Aparteid",
        "Janubiy Afrikada oq tanli ozchilik 1948-yildan aparteid siyosatini yuritdi. Qora tanlilar alohida yashashga majburlandi, ularda saylov huquqi yo'q edi. Nelson Mandela 27 yil qamoqda o'tirdi. 1990-yilda ozod qilindi va aparteid tugatila boshladi.",
    ],
    29: [
        "## Kosmos davri",
        "AQSH va SSSR raqobati koinotga ham ko'chdi. 1957-yil 4-oktabrda SSSR birinchi sun'iy yo'ldoshni uchirdi. 1961-yil 12-aprelda Yuriy Gagarin koinotga chiqqan birinchi inson bo'ldi. 1969-yilda amerikalik Nil Armstrong Oyga qadam qo'ydi.",
        "## Lazer va kompyuter",
        "Nikolay Basov, Aleksandr Proxorov va Charlz Tauns lazer yaratilishiga asos bo'lgan kashfiyoti uchun Nobel mukofotini oldi. Birinchi kompyuterlar butun xonani egallardi. 1958–1959-yillarda Jek Kilbi va Robert Noys mikrosxemani ixtiro qildi. Shundan keyin kompyuterlar kichraydi, 1980-yillarda uylarga kirib bordi.",
        "## Aloqa",
        "1969-yilda AQSHda internetning boshlang'ich shakli — ARPANET tarmog'i ishga tushdi. 1971-yilda elektron pochta paydo bo'ldi. 1973-yilda qo'lda olib yuriladigan birinchi uyali telefondan qo'ng'iroq qilindi. Televideniye hayotning ajralmas qismiga aylandi.",
        "## San'at",
        "Abstraksionizm rassomlari narsani emas, his-tuyg'uni rang va shakllar bilan ifodaladi. Pop-art esa kundalik buyumlar va reklamani san'atga aylantirdi. 1970-yillardan o'tmish va zamonaviy uslublarni aralashtirgan postmodernizm yoyildi. Rok musiqa va kino butun dunyo yoshlarini birlashtirdi.",
        "## Adabiyot",
        "Urushdan keyin Ernest Xeminguey, Erix Mariya Remark kabi yozuvchilar urush fojiasini ko'rsatdi. Keyin inson va tabiat, yolg'izlik mavzulari ko'paydi. Chingiz Aytmatov va Gabriel Garsia Markes asarlari dunyo tillariga tarjima qilindi. Ayni paytda keng o'quvchiga mo'ljallangan ommaviy adabiyot — detektiv va sarguzasht romanlar ham ko'paydi.",
    ],
}

TOPICS = [
    topic(24, "1946–1991-yillarda Xitoy Xalq Respublikasi", TEXT[24], [
        tf("XXR 1949-yil 1-oktabrda e'lon qilingan.", "T", "Pekinda."),
        tf("\"Katta sakrash\" farovonlik keltirgan.", "F", "Ocharchilikka olib kelgan."),
        tf("Den Syaopin iqtisodiy islohotlarni boshlagan.", "T", "1978-yildan."),
        tf("Chan Kayshi fuqarolar urushida g'olib chiqqan.", "F", "Tayvanga chekingan."),
        mcq("\"Madaniy inqilob\" qaysi yillar bo'lgan?", ["1966–1976", "1949–1952", "1978–1989", "1937–1945"], "Ziyolilar ta'qib qilingan."),
        mcq("1989-yilgi namoyish qayerda bo'ldi?", ["Tyananmin maydonida", "Shanxay portida", "Gonkongda", "Nankinda"], "Pekin."),
        mcq("Xitoy BMTdagi o'rnini qachon oldi?", ["1971-yil", "1949-yil", "1989-yil", "1964-yil"], "Tayvan o'rniga."),
        mcq("Kommunistlarga kim rahbarlik qildi?", ["Mao Szedun", "Chan Kayshi", "Sun Yatsen", "Den Syaopin"], "1976-yilgacha."),
    ], terms=[
        ("Kommuna", "mulk umumiy bo'lgan yirik jamoa xo'jaligi"),
        ("Pragmatik", "foydali natijaga qarab ish tutuvchi"),
        ("Erkin iqtisodiy hudud", "soliq imtiyozi bor hudud"),
    ], dates=[
        ("1949-yil 1-oktabr", "XXR e'lon qilindi"),
        ("1958-yil", "\"Katta sakrash\""),
        ("1978-yil", "iqtisodiy islohotlar"),
        ("1989-yil", "Tyananmin voqealari"),
    ], people=[
        ("Mao Szedun", "XXR asoschisi"),
        ("Den Syaopin", "islohotlar tashabbuskori"),
    ]),

    topic(25, "1946–1991-yillarda Hindiston va Pokiston", TEXT[25], [
        tf("Hindiston va Pokiston 1947-yilda mustaqil bo'lgan.", "T", "Avgust oyida."),
        tf("Toshkent deklaratsiyasi 1966-yilda imzolangan.", "T", "Urushni to'xtatgan."),
        tf("Indira Gandi Maxatma Gandining qizi edi.", "F", "Javoharlal Neruning qizi."),
        tf("Bangladesh Hindistondan ajralib chiqqan.", "F", "Pokistondan, 1971-yilda."),
        mcq("Hindistonning birinchi bosh vaziri kim?", ["Javoharlal Neru", "Indira Gandi", "Liyoqat Alixon", "Maxatma Gandi"], "1947–1964-yillar."),
        mcq("1977-yilda Pokistonda hokimiyatni kim oldi?", ["Ziyo ul-Haq", "Benazir Bxutto", "Neru", "Liyoqat Alixon"], "General."),
        mcq("\"Yashil inqilob\" nimani anglatadi?", ["Hosildor navlar ekilishini", "Diniy qo'zg'olonni", "Harbiy to'ntarishni", "O'rmon kesishni"], "G'alla ko'paygan."),
        mcq("Ikki davlat o'rtasida qaysi hudud bahsli?", ["Kashmir", "Tamilnad", "Kerala", "Goa"], "Urushlarga sabab bo'lgan."),
    ], terms=[
        ("Kasta", "Hindistondagi an'anaviy yopiq tabaqa"),
        ("Deklaratsiya", "muhim bayonot hujjati"),
        ("Amnistiya", "jazodan ozod qilish"),
    ], dates=[
        ("1947-yil avgust", "Hindiston va Pokiston mustaqilligi"),
        ("1966-yil yanvar", "Toshkent deklaratsiyasi"),
        ("1971-yil", "Bangladesh tuzildi"),
    ], people=[
        ("Javoharlal Neru", "Hindiston bosh vaziri"),
        ("Indira Gandi", "Hindiston bosh vaziri"),
        ("Benazir Bxutto", "Pokiston bosh vaziri"),
    ]),

    topic(26, "1946–1991-yillarda Turkiya, Eron va Afg'oniston", TEXT[26], [
        tf("Turg'ut O'zol Turkiyada bozor islohotlarini o'tkazgan.", "T", "1983-yildan."),
        tf("Eron Islom Respublikasi 1963-yilda tuzilgan.", "F", "1979-yilda."),
        tf("Sovet qo'shini Afg'onistonga 1979-yilda kirgan.", "T", "Dekabr oyida."),
        tf("Turkiyada armiya siyosatga aralashmagan.", "F", "Bir necha to'ntarish qilgan."),
        mcq("Erondagi inqilob yetakchisi kim?", ["Oyatulloh Humayniy", "Muhammad Rizo", "Musaddiq", "Najibulloh"], "1989-yilda vafot etgan."),
        mcq("\"Oq inqilob\"ni kim boshladi?", ["Shoh Muhammad Rizo", "Humayniy", "Kenan Evren", "Dovud"], "1963-yil."),
        mcq("Eron–Iroq urushi qaysi yillar?", ["1980–1988", "1973–1979", "1990–1991", "1963–1970"], "Yuz minglab qurbon."),
        mcq("Zohirshohni kim ag'dardi?", ["Muhammad Dovud", "Tarakiy", "Hafizulloh Amin", "Najibulloh"], "1973-yil."),
    ], terms=[
        ("Mujohid", "Afg'onistonda sovet qo'shiniga qarshi kurashchi"),
        ("Oq inqilob", "Eron shohining islohotlari"),
        ("Qochoq", "urush yoki ta'qibdan yurtini tark etgan kishi"),
    ], dates=[
        ("1963-yil", "\"oq inqilob\""),
        ("1979-yil fevral", "Eronda islom inqilobi"),
        ("1979–1989-yillar", "Afg'onistonda sovet qo'shini"),
    ], people=[
        ("Turg'ut O'zol", "Turkiya bosh vaziri va prezidenti"),
        ("Muhammad Rizo Pahlaviy", "Eronning oxirgi shohi"),
        ("Muhammad Dovud", "Afg'oniston prezidenti"),
    ]),

    topic(27, "1946–1991-yillarda Lotin Amerikasi mamlakatlari", TEXT[27], [
        tf("Kubada inqilob 1959-yilda g'alaba qozongan.", "T", "1-yanvarda."),
        tf("Pinochet saylovda yutib prezident bo'lgan.", "F", "Harbiy to'ntarish qilgan."),
        tf("Meksika asta-sekin islohot yo'lini tanlagan.", "T", "Inqilob va diktaturasiz."),
        tf("AQSH Kastro hukumatini qo'llab-quvvatlagan.", "F", "Kubani qamal qilgan."),
        mcq("Alyende qaysi davlat prezidenti edi?", ["Chili", "Kuba", "Meksika", "Argentina"], "1970–1973-yillar."),
        mcq("1979-yilda qayerda inqilob bo'ldi?", ["Nikaraguada", "Braziliyada", "Meksikada", "Urugvayda"], "Markaziy Amerika."),
        mcq("Kuba inqilobi yetakchisi kim?", ["Fidel Kastro", "Pinochet", "Eylvin", "Irigoyen"], "Gavanaga kirib kelgan."),
        mcq("Chilida diktatura qaysi saylovdan keyin tugadi?", ["1989-yilgi", "1973-yilgi", "1959-yilgi", "1979-yilgi"], "Patrisio Eylvin yutgan."),
    ], terms=[
        ("Harbiy xunta", "to'ntarish bilan kelgan harbiylar hokimiyati"),
        ("Agrar-industrial mamlakat", "qishloq xo'jaligi va uni qayta ishlash ustun mamlakat"),
        ("Tashqi qarz", "davlatning chet eldan olgan qarzi"),
    ], dates=[
        ("1959-yil 1-yanvar", "Kuba inqilobi"),
        ("1973-yil 11-sentabr", "Chilida to'ntarish"),
        ("1979-yil", "Nikaragua inqilobi"),
    ], people=[
        ("Fidel Kastro", "Kuba rahbari"),
        ("Salvador Alyende", "Chili prezidenti"),
        ("Augusto Pinochet", "Chili diktatori"),
    ]),

    topic(28, "1946–1991-yillarda Afrika mamlakatlari", TEXT[28], [
        tf("1960-yil \"Afrika yili\" deb ataladi.", "T", "17 davlat mustaqil bo'lgan."),
        tf("Afrika chegaralari xalqlar joylashuviga mos chizilgan.", "F", "Mustamlakachilar sun'iy chizgan."),
        tf("Nelson Mandela 27 yil qamoqda bo'lgan.", "T", "1990-yilda ozod etilgan."),
        tf("Angola Fransiya mustamlakasi edi.", "F", "Portugaliyaniki."),
        mcq("Aparteid qaysi davlatda bo'lgan?", ["Janubiy Afrikada", "Misrda", "Nigeriyada", "Ganada"], "1948-yildan."),
        mcq("Gana qachon mustaqil bo'ldi?", ["1957-yil", "1945-yil", "1975-yil", "1990-yil"], "Kvame Nkruma boshchiligida."),
        mcq("V Panafrika kongressi qayerda o'tdi?", ["Manchesterda", "Parijda", "Qohirada", "Nyu-Yorkda"], "1945-yil."),
        mcq("Jazoir qachon ozod bo'ldi?", ["1962-yil", "1957-yil", "1975-yil", "1948-yil"], "Fransiyaga qarshi urushdan keyin."),
    ], terms=[
        ("Aparteid", "irqiy ajratish siyosati"),
        ("Genotsid", "xalqni ataylab qirg'in qilish"),
        ("Etnik mojaro", "xalqlar yoki qabilalar to'qnashuvi"),
    ], dates=[
        ("1957-yil", "Gana mustaqilligi"),
        ("1960-yil", "\"Afrika yili\""),
        ("1975-yil", "Portugaliya mustamlakalari ozod bo'ldi"),
    ], people=[
        ("Kvame Nkruma", "Gana rahbari"),
        ("Nelson Mandela", "aparteidga qarshi kurashchi"),
    ]),

    topic(29, "XX asrning ikkinchi yarmida fan va madaniyatning rivojlanishi", TEXT[29], [
        tf("Birinchi sun'iy yo'ldosh 1957-yilda uchirilgan.", "T", "4-oktabrda, SSSRda."),
        tf("Oyga birinchi bo'lib Gagarin qadam qo'ygan.", "F", "Nil Armstrong, 1969-yilda."),
        tf("ARPANET internetning o'tmishdoshi.", "T", "1969-yilda yaratilgan."),
        tf("Birinchi kompyuterlar cho'ntakka sig'ardi.", "F", "Butun xonani egallardi."),
        mcq("Koinotga chiqqan birinchi inson kim?", ["Yuriy Gagarin", "Nil Armstrong", "Sergey Korolyov", "Jek Kilbi"], "1961-yil 12-aprel."),
        mcq("Kilbi va Noys nimani ixtiro qildi?", ["Mikrosxemani", "Lazerni", "Penitsillinni", "Raketani"], "1958–1959-yillar."),
        mcq("Pop-art nimani san'atga aylantirdi?", ["Kundalik buyum va reklamani", "Qadimgi haykallarni", "Faqat tabiatni", "Harbiy xaritalarni"], "Ommaviy san'at."),
        mcq("Lazer kashfiyoti uchun kim mukofotlangan?", ["Nikolay Basov", "Aleksandr Fleming", "Enriko Fermi", "Robert Noys"], "Proxorov va Tauns bilan."),
    ], terms=[
        ("Abstraksionizm", "narsani emas, his va shaklni ifodalovchi san'at"),
        ("Postmodernizm", "turli davr uslublarini aralashtirgan yo'nalish"),
        ("Mikrosxema", "kichik plastinadagi elektron qurilma"),
    ], dates=[
        ("1957-yil 4-oktabr", "birinchi sun'iy yo'ldosh"),
        ("1961-yil 12-aprel", "Gagarin parvozi"),
        ("1969-yil", "Oyga qo'nish; ARPANET"),
    ], people=[
        ("Yuriy Gagarin", "birinchi kosmonavt"),
        ("Nil Armstrong", "Oyga qadam qo'ygan birinchi inson"),
        ("Chingiz Aytmatov", "qirg'iz yozuvchisi"),
    ]),
]
