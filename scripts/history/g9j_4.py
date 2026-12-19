"""9-sinf «Jahon tarixi» (2024) — 14–17-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Sharqning qoloqligi haqida mutlaq baholar yumshatildi.
- Akbarning o'g'li Jahongir taxtga 1605-yilda kelgan; Shohjahon 1658-yilgacha hukmron.
- 1757-yil — Plessi jangi; Hindiston "XVII asr oxiridan" emas, XVIII asr o'rtasidan mustamlakaga aylangan (qariyb 200 yil).
- Boburning 1527-yilgi g'alabasi (Xanva) mart oyining o'rtasida; sana "1527-yil" deb berildi.
- Haykuda besh emas, uch qator (5-7-5) bo'ladi; shoirning ismi Matsuo Basyo.
- 1742-yil (kitoblarga ruxsat) aniq emas: Yosimune cheklovni 1720-yilda yumshatgan. Bilim asosan golland tilidan
  kirgan, ingliz tilidan emas. Yevropaliklar Yaponiyaga 1543-yilda (darslikda 1542) kelgan.
- Yaponiya butunlay yopilmagan: Nagasakida gollandlar va xitoylar savdosi saqlangan.
- Ienari (1787–1837) islohotlarini amalda vazir Matsudayra Sadanobu o'tkazgan — tushirildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "III bob. XVI–XVIII asrlarda Osiyo va Afrika mamlakatlari"

TEXT = {
    14: [
        "## An'anaviy jamiyat",
        "Qishloq xo'jaligiga, urf-odat va dinga tayangan, o'zgarishlar sekin kechadigan jamiyat an'anaviy jamiyat deb ataladi. Yevropada kapitalizm shakllanayotgan paytda Osiyo va Afrikaning ko'p mamlakatlarida shunday tuzum saqlanib qoldi. Sharqda yer ko'pincha davlat mulki hisoblanar, davlat odamlar hayotini qat'iy tartibga solardi.",
        "## Kuch nisbati qanday o'zgardi",
        "XVI–XVIII asrlarda Xitoy, Usmoniylar, Safaviylar va Boburiylar kuchli davlatlar edi. Sharq mamlakatlari savdosining asosiy qismi o'zaro olib borilar, G'arb savdosi kichik ulushga ega edi. Biroq asta-sekin orqada qolish boshlandi. Bunga katta harbiy xarajatlar, transport va kitob chop etishning sekin rivojlanishi, \"yopiq eshiklar\" siyosati va savdo yo'llarining okeanga ko'chishi sabab bo'ldi. Yevropaliklar bosqini esa ko'p hollarda talonchilikka aylandi.",
        "## Sharq sivilizatsiyalari",
        "Xitoy sivilizatsiyasi konfutsiylikka tayangan: oila — kichik davlat, davlat — katta oila deb qaralgan. Yaponiya Xitoydan yozuv va boshqa yutuqlarni olgan, ammo o'ziga xos samuraylar tabaqasini yaratgan. Hindistonda insonning o'rni tug'ilgan kastasi bilan belgilangan. Islom dunyosida din ham e'tiqod, ham hayot tartibi bo'lgan; o'rta asrlarda u fan va madaniyatda Yevropadan oldinda edi.",
        "## Afrika",
        "Afrikaning shimolida dehqonchilik va savdo qadimdan rivojlangan. Sahroyi Kabirdan janubda davlatlar bilan birga qabila tuzumidagi xalqlar ham yashardi. Qul savdosi qit'a taraqqiyotiga og'ir zarba berdi. Sharq mamlakatlarining keyingi tarixi an'anaviy jamiyatdan sanoatga tayangan industrial jamiyatga o'tish bilan bog'liq.",
    ],
    15: [
        "## Min sulolasining qulashi",
        "XVII asr boshida Xitoyni Min sulolasi (1368–1644) boshqarardi. Amaldorlar xazinani talar, dehqonlarning yeri tortib olinar, soliqlar oshardi. Islohotchilar hokimiyatga kelgan bo'lsa-da, saroy zodagonlari ularni chetlatdi. Mamlakatni dehqonlar qo'zg'oloni qamrab oldi.",
        "## Chin (Sin) davlati",
        "Shimoli-sharqda manchjurlar kuchaydi. 1636-yilda ularning hukmdori Abaxay davlatiga Chin (Sin) — \"sof\" nomini berdi. 1644-yilda qo'zg'olonchilar Pekinni egallagach, manchjurlar poytaxtga kirdi va Shunchji imperator bo'ldi. Xitoylik erkaklarga itoat belgisi sifatida soch o'rish buyurildi. Keyinchalik Tayvan, Mo'g'uliston va Koshg'ar bo'ysundirildi. Sulola 1911–1912-yillardagi inqilobgacha hukm surdi.",
        "## Xo'jalik",
        "Dehqonlar sholidan yuqori hosil olar, paxta ekardi, ammo yerning ko'pi amaldor va yer egalariga o'tgan, ijara haqi hosilning yarmiga yetardi. Shaharlarda ipak, chinni va mato ishlab chiqarildi, suv kuchi bilan aylanadigan dastgohlar ishlatildi. XVIII asr oxirida aholi 300 millionga yetdi. Biroq texnik yangilanish sekinlashdi.",
        "## Yevropaliklar va madaniyat",
        "Portugal, golland va inglizlar ipak, choy va chinni olish uchun keldi. Missionerlar faoliyati va afyun savdosidan xavotirlangan hukumat 1757-yilda yevropaliklar savdosini bitta Guanchjou porti bilan chekladi. Madaniyatda tabib Li Shichjen 1900 ga yaqin dori haqidagi asar yozdi, \"G'arbga sayohat\" romani yaratildi, teatrdan keyinchalik Pekin operasi o'sib chiqdi.",
    ],
    16: [
        "## Imperiyaning tuzilishi",
        "XVI asr boshida Hindiston tarqoq edi. 1526-yil 21-aprelda Zahiriddin Muhammad Bobur Panipat jangida Dehli sultoni Ibrohim Lo'diyni yengib, Boburiylar davlatiga asos soldi. Yevropada uni \"Buyuk Mo'g'ullar imperiyasi\" deb atashgan. 1530-yilda Bobur vafot etgach, o'g'li Humoyun taxtni afg'on Suriylarga boy berdi va faqat 1555-yilda qaytarib oldi.",
        "## Akbarshoh islohotlari",
        "Akbarshoh (1556–1605) imperiyani viloyatlarga bo'lib, kuchli markaziy hokimiyat yaratdi, yagona o'lchovlar va taqvim joriy etdi. Hindlarni boshqaruvga jalb qildi, musulmon bo'lmaganlardan olinadigan jizya solig'ini bekor qilib, diniy bag'rikenglikni e'lon qildi. Shohjahon davrida imperiya gullab-yashnadi, Agrada Mumtoz Mahal xotirasiga Toj Mahal maqbarasi qurildi.",
        "## Inqiroz",
        "Avrangzeb (1658–1707) jizyani qayta tikladi va hind ibodatxonalarini buzdirdi. Bu qo'zg'olonlarga sabab bo'lib, u vafot etgach imperiya parchalana boshladi. 1739-yilda Eron shohi Nodirshoh Dehlini taladi.",
        "## Inglizlarning kelishi",
        "Hindistonga avval portugallar keldi. 1600-yilda tuzilgan ingliz \"Ost Indiya\" kompaniyasi savdodan asta-sekin bosqinga o'tdi: 1757-yildagi Plessi jangidan so'ng Bengaliya uning qo'liga o'tdi. Kompaniya mahalliy aholidan yollangan sipohiylardan foydalandi. Shu davrda Hindistonda matematika va tabobat rivojlandi, shoir Mirzo Abdulqodir Bedil ijod qildi.",
    ],
    17: [
        "## Yaponiyaning birlashishi",
        "XVI asrda Yaponiya yirik feodallar — daymyolar urushlaridan parchalangan edi. Uni Oda Nobunaga, Toyotomi Xideyosi va Tokugava Ieyasu birlashtirdi. 1603-yilda Ieyasu syogun unvonini oldi va Edo (hozirgi Tokio)ni markaz qildi. Imperator — mikado Kiotoda taxtda o'tirar, amaldagi hokimiyat esa 1867-yilgacha Tokugava syogunlari qo'lida edi. Aholi samuray, dehqon, hunarmand va savdogar tabaqalariga bo'lingan.",
        "## Mamlakatning yopilishi",
        "Missionerlar mustamlakachilikka yo'l ochadi, deb qo'rqqan syogunlar 1614-yilda xristianlikni taqiqladi, so'ng portugal va ispanlarni chiqarib yubordi, yaponlarning chetga chiqishini man etdi. Faqat Nagasakida gollandlar va xitoylar bilan cheklangan savdo qoldi. Bu o'zini ajratish siyosati 200 yildan ortiq davom etdi.",
        "## Yosimune islohotlari",
        "Sakkizinchi syogun Yosimune (1716–1745) tejamkorlikni joriy etdi, poraxo'rlikka qarshi kurashdi, yangi sholi maydonlari ochdi va qonunlar to'plamini chiqardi. Yevropa ilmiy kitoblariga ruxsat berildi. Madaniyatda kabuki teatri rivojlandi, Matsuo Basyo uch qatorli xokku she'rlarini yozdi.",
        "## Koreya",
        "1592-yilda yapon qo'shini Koreyaga bostirib kirdi. Admiral Li Sun Sin floti va Xitoy yordami bilan bosqin qaytarildi. 1627 va 1636-yillarda manchjurlar hujum qildi, 1637-yilda Koreya ularning vassali bo'ldi. Qirol Yeongjo (1725–1776) soliqlarni kamaytirdi, don omborlari qurdi va og'ir qiynoqlarni taqiqladi, ammo tuzum inqirozi davom etdi.",
    ],
}

TOPICS = [
    topic(14, "Osiyo va Afrika mamlakatlari: an'anaviy jamiyatlarda taraqqiyot muammolari", TEXT[14], [
        tf("An'anaviy jamiyat asosan qishloq xo'jaligiga tayanadi.", "T", "Urf-odat va din ham katta o'rin tutadi."),
        tf("XVI asrda Sharq mamlakatlari savdosining asosiy qismi G'arb bilan bo'lgan.", "F", "Asosiy savdo o'zaro edi."),
        tf("Hindistonda jamiyat kastalarga bo'lingan.", "T", "Insonning o'rni tug'ilishi bilan belgilangan."),
        tf("Okean yo'llarining ochilishi eski karvon yo'llarini kuchaytirdi.", "F", "Aksincha, ularni inqirozga uchratdi."),
        mcq("Xitoy jamiyati qaysi ta'limotga tayangan?", ["Konfutsiylik", "Sintoizm", "Kalvinizm", "Hinduiylik"], "Oila va davlatga itoatni o'rgatadi."),
        mcq("Asosi sanoat bo'lgan jamiyat qanday ataladi?", ["Industrial", "An'anaviy", "Postindustrial", "Agrar"], "Mashina jamiyati."),
        mcq("Samuraylar tabaqasi qaysi mamlakatga xos?", ["Yaponiya", "Xitoy", "Hindiston", "Eron"], "Yapon harbiy zodagonlari."),
        mcq("Sharqning orqada qolishiga nima sabab bo'lgan?", ["Yakkalanish siyosati", "Bosma kitoblar ko'pligi", "Sanoatning tez o'sishi", "Aholining yo'qligi"], "\"Yopiq eshiklar\" aloqalarni cheklagan."),
    ], terms=[
        ("An'anaviy jamiyat", "qishloq xo'jaligi va urf-odatga tayangan jamiyat"),
        ("Industrial jamiyat", "sanoatga asoslangan jamiyat"),
        ("Kasta", "hind jamiyatidagi yopiq tabaqa"),
    ], dates=[
        ("XVI–XVIII asrlar", "Sharq imperiyalari qudrati va inqirozi"),
    ], people=[("Konfutsiy", "qadimgi Xitoy mutafakkiri")]),

    topic(15, "Xitoy: yuksalish va inqiroz orasida", TEXT[15], [
        tf("Chin (Sin) sulolasiga manchjurlar asos solgan.", "T", "1644-yilda Pekinni egallashgan."),
        tf("Min sulolasi 1911-yilgacha hukm surgan.", "F", "U 1644-yilda qulagan."),
        tf("XVIII asrda yevropaliklar savdosi Guanchjou bilan cheklangan.", "T", "Yakkalanish siyosati."),
        tf("Manchjurlar Xitoyni bosib olmagan, unga qo'shilgan.", "F", "Ular uni urushlar bilan egallagan."),
        mcq("Manchjurlar davlatiga Chin nomini kim bergan?", ["Abaxay", "Shunchji", "Li Shichjen", "Konfutsiy"], "1636-yilda."),
        mcq("Manchjurlar Pekinga qachon kirdi?", ["1644-yil", "1368-yil", "1636-yil", "1757-yil"], "Min sulolasi qulagan yil."),
        mcq("Dorilar haqidagi yirik asarni kim yozgan?", ["Li Shichjen", "Van Yanmin", "Abaxay", "Shunchji"], "1900 ga yaqin dori tasvirlangan."),
        mcq("XVIII asr oxirida Xitoy aholisi qancha edi?", ["300 million", "30 million", "100 million", "700 million"], "Yevropadagidan ko'p."),
    ], terms=[
        ("Manchjurlar", "shimoli-sharqdagi xalq, Chin sulolasi asoschilari"),
        ("Mandarin", "xitoy yuqori amaldorining yevropacha nomi"),
        ("Izolyatsiya", "mamlakatning o'zini ajratib qo'yishi"),
    ], dates=[
        ("1368–1644-yillar", "Min sulolasi"),
        ("1636-yil", "Chin davlati e'lon qilindi"),
        ("1644-yil", "Pekinning egallanishi"),
    ], people=[
        ("Abaxay", "Chin davlati hukmdori"),
        ("Shunchji", "Pekindagi birinchi Chin imperatori"),
        ("Li Shichjen", "tabib, dorishunos olim"),
    ]),

    topic(16, "Hindiston Boburiylar imperiyasi davrida", TEXT[16], [
        tf("Panipat jangida Bobur g'alaba qozongan.", "T", "1526-yil 21-aprel."),
        tf("Jizyani Akbarshoh joriy etgan.", "F", "U bu soliqni bekor qilgan."),
        tf("Toj Mahalni Shohjahon qurdirgan.", "T", "Xotini Mumtoz Mahal xotirasiga."),
        tf("\"Ost Indiya\" kompaniyasi Fransiyaniki bo'lib, 1757-yilda tuzilgan.", "F", "Ingliz kompaniyasi 1600-yilda tuzilgan."),
        mcq("Diniy bag'rikenglik siyosatini kim yuritgan?", ["Akbarshoh", "Avrangzeb", "Nodirshoh", "Ibrohim Lo'diy"], "Hindlarni boshqaruvga jalb qilgan."),
        mcq("1739-yilda Dehlini kim talagan?", ["Nodirshoh", "Humoyun", "Inglizlar", "Portugallar"], "Eron shohi."),
        mcq("Sipohiylar kimlar?", ["Inglizlar yollagan mahalliy askarlar", "Hind ruhoniylari", "Boburiy amaldorlar", "Portugal savdogarlari"], "Ular kompaniya armiyasining asosi edi."),
        mcq("Plessi jangidan keyin inglizlarga qaysi o'lka o'tdi?", ["Bengaliya", "Kashmir", "Panjob", "Gujarot"], "1757-yilda."),
    ], terms=[
        ("Jizya", "musulmon bo'lmaganlardan olinadigan soliq"),
        ("Sipohiy", "inglizlar yollagan mahalliy askar"),
        ("Tolerantlik", "bag'rikenglik"),
    ], dates=[
        ("1526-yil", "Panipat jangi"),
        ("1556–1605-yillar", "Akbarshoh hukmronligi"),
        ("1739-yil", "Nodirshoh Dehlida"),
        ("1757-yil", "Plessi jangi"),
    ], people=[
        ("Zahiriddin Muhammad Bobur", "Boburiylar davlati asoschisi"),
        ("Akbarshoh", "islohotchi hukmdor"),
        ("Shohjahon", "Toj Mahalni qurdirgan hukmdor"),
        ("Avrangzeb", "jizyani tiklagan hukmdor"),
    ]),

    topic(17, "Yaponiya va Koreyada ijtimoiy-siyosiy jarayonlar", TEXT[17], [
        tf("Yaponiyada amaldagi hokimiyat syogun qo'lida bo'lgan.", "T", "Mikado faqat nomigagina hukmdor edi."),
        tf("Tokugava syogunlari xristianlikni qo'llab-quvvatlagan.", "F", "1614-yilda taqiqlagan."),
        tf("1637-yilda Koreya manchjurlarning vassaliga aylangan.", "T", "Ikkinchi bosqindan so'ng."),
        tf("Kabuki — koreys she'r janri.", "F", "Bu yapon teatri."),
        mcq("Tokugava syogunligiga kim asos solgan?", ["Tokugava Ieyasu", "Oda Nobunaga", "Yosimune", "Li Sun Sin"], "1603-yilda."),
        mcq("Yapon flotini yenggan koreys sarkardasi kim?", ["Li Sun Sin", "Yeongjo", "Matsuo Basyo", "Toyotomi Xideyosi"], "1592-yildan boshlangan urushda."),
        mcq("Syogunlar qarorgohi qaysi shahar edi?", ["Edo", "Kioto", "Nagasaki", "Seul"], "Hozirgi Tokio."),
        mcq("Yaponiya yopilgach, qaysi yevropaliklar bilan savdo qoldi?", ["Gollandlar", "Portugallar", "Ispanlar", "Fransuzlar"], "Nagasaki porti orqali."),
    ], terms=[
        ("Mikado", "Yaponiya imperatorining qadimgi unvoni"),
        ("Syogun", "Yaponiyaning harbiy hukmdori"),
        ("Daymyo", "yirik yapon feodali"),
        ("Samuray", "yapon harbiy tabaqasi vakili"),
    ], dates=[
        ("1592-yil", "Yaponiyaning Koreyaga bosqini"),
        ("1603-yil", "Tokugava syogunligi"),
        ("1614-yil", "xristianlik taqiqlandi"),
        ("1637-yil", "Koreya vassal bo'ldi"),
    ], people=[
        ("Tokugava Ieyasu", "syogunlik asoschisi"),
        ("Yosimune", "islohotchi syogun"),
        ("Li Sun Sin", "koreys admirali"),
        ("Yeongjo", "islohotchi koreys qiroli"),
    ]),
]
