"""7-sinf «Jahon tarixi» (2017) — V bob, 34–39-§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- O'qtoy 1241-yilda vafot etgan, Botuxon 1242-yilda Volgaga qaytgan (darslikda 1243).
- Qoraqurum amalda O'qtoy davrida (1235) poytaxt qilib qurilgan.
- Chjan Xening shaxsan haj qilgani tasdiqlanmagan — kiritilmadi.
- Yuan sulolasi 1271-yilda e'lon qilingan, butun Xitoy 1279-yilda bo'ysundirilgan.
- Islom O'zbekxon davrida davlat dini bo'ldi; Berkaxon undan oldin musulmon bo'lgan.
"""
from helpers import mcq, tf, topic

CHAPTER = "V bob. Osiyo, Amerika va Afrika xalqlari"

TEXT = {
    34: [
        "## Saljuqiylarning paydo bo'lishi",
        "Saljuqiylar O'rta Osiyodagi o'g'uz qabilalaridan chiqqan. Sulola nomi Saljuqbek ismidan olingan. Uning nevarasi To'g'rulbek 1038-yilda katta davlat tuzdi. Saljuqiylar Eron va Iroqni egallab, g'arbga yurdi.",
        "## Mansikert jangi",
        "1071-yilda sulton Alp Arslon Mansikert yonida Vizantiya qo'shinini yengdi. Imperator Roman IV Diogen asir olindi. Shundan keyin Vizantiya qarshilik ko'rsata olmadi. Turkiy qabilalar Kichik Osiyoga ko'cha boshladi. XI asr oxirida yarimorolning ko'p qismi ular qo'liga o'tdi.",
        "## O'troq hayotga o'tish",
        "Avval o'g'uzlar ko'chib yurib, mol boqqan. Kichik Osiyoda ular mahalliy aholidan dehqonchilik va hunarni o'rgandi. Asta-sekin qishloq va shaharlarda o'rnashdi. Amirlar sultonni rasman tan olgan, lekin yerlarini mustaqil boshqargan.",
        "## Yer egaligi",
        "Yerning katta qismi davlatniki edi. Sulton harbiy va amaldorlarga xizmati uchun iqto, ya'ni vaqtincha yer bergan. Xizmat tugasa, yer qaytarilgan. Soliqlar boshqa islom davlatlaridagiga o'xshash bo'lgan.",
        "## Turk xalqi va davlatning tugashi",
        "Turkiy qabilalar mahalliy aholi bilan aralashdi. Shu tariqa turk xalqi shakllandi. 1243-yilda mo'g'ullar hujum qilib, saljuqiylarni yengdi. Davlat ularga qaram bo'lib, zaiflashdi. XIV asr boshida u mayda beyliklarga parchalandi. Shu beyliklardan biri keyin Usmonlilar davlatiga aylandi. Demak, Saljuqiylar turklarning Kichik Osiyodagi kelajagiga asos soldi.",
    ],
    35: [
        "## Usmon beyligi",
        "Usmonlilar davlati Kichik Osiyoning shimoli-g'arbidagi kichik beylikdan boshlandi. Unga Usmon (1299–1326) asos soldi. Beylik zaif Vizantiya bilan chegaradosh edi. Bu uning kengayishiga yordam berdi. Usmonning o'g'li O'rxon Nikeya va boshqa shaharlarni oldi. U vazir lavozimini joriy qildi, tanga zarb ettirdi va qo'shinni isloh qildi.",
        "## Bolqondagi istilolar",
        "XIV asr o'rtasida turklar Bolqonga o'tdi. U yerdagi Serbiya, Bolgariya va Vizantiya birlasha olmadi. Turklar ularni birin-ketin yengdi. Sulton Boyazid tez yurishlari uchun Yildirim, ya'ni yashin deb ataldi. U Konstantinopolni qamal qildi.",
        "## Anqara jangi",
        "1402-yilda Amir Temur Anqara yonida Boyazidni yengdi. Sulton asir tushdi. Shu sababli Vizantiya yana ellik yil yashadi.",
        "## Konstantinopolning olinishi",
        "Sulton Mehmed II ulkan qo'shin va zambaraklar bilan Konstantinopolni qamal qildi. 1453-yil may oyida shahar olindi. So'nggi imperator jangda halok bo'ldi. Vizantiya imperiyasi tugadi. Shahar Istanbul deb atalib, poytaxtga aylandi.",
        "## G'alabalar siri",
        "Usmonlilarning qo'shini yaxshi tashkil etilgan edi. Otliq jangchiga xizmati uchun timor degan yer berilgan. Eng sara piyodalar yanicharlar edi. Ular yoshligidan olib kelingan xristian bolalaridan tarbiyalangan. Yanicharlar sultonga juda sodiq bo'lgan. Ular orasidan mashhur sarkardalar chiqqan. Savdo yo'llari ham turklar nazoratiga o'tdi.",
    ],
    36: [
        "## Mo'g'ullar hayoti",
        "Mo'g'ul qabilalari dasht va o'rmonlarda yashagan. Ular ko'chib yurib, mol boqqan va ov qilgan. Yig'ma uyi — o'tovni bir soatda o'rnatish mumkin edi. Mo'g'ullar ajdodlar ruhi va tabiat kuchlariga ishongan. Bu e'tiqod shomonlik deyiladi. XII asrda boy no'yonlar paydo bo'ldi. Ular navkarlardan qo'shin tuzdi.",
        "## Chingizxon",
        "Qabilalar o'rtasidagi urushda Temuchin g'olib chiqdi. 1206-yilda Onon daryosi bo'yidagi qurultoyda u ulug' xon deb e'lon qilindi. Unga Chingizxon nomi berildi. Keyinroq Qoraqurum shahri davlat poytaxti bo'ldi.",
        "## Qo'shini",
        "Qo'shin o'nlik, yuzlik, minglik va tumanlarga bo'lingan. Jangchilar kamondan uzoqqa aniq otgan. Markaz yolg'ondan chekingan, dushman ergashgach, ikki qanot hujum qilgan. Xonning maxsus soqchilari keshik deb atalgan. Qal'a devorini buzish uchun tosh otadigan qurilmalar ishlatilgan. Intizom juda qattiq bo'lgan.",
        "## Istilolar",
        "1211-yilda Shimoliy Xitoyga yurish boshlandi. 1219–1221-yillarda Xorazmshohlar davlati bosib olindi. Ko'p shahar vayron bo'ldi. 1223-yilda mo'g'ullar Kalka bo'yida qipchoq va ruslarni yengdi.",
        "## Uluslar",
        "Chingizxon yerlarini to'rt o'g'liga bo'lib berdi: Jo'ji, Chig'atoy, O'qtoy va Tuli. Har bir bo'lak ulus deyilgan. Taxt vorisi O'qtoy edi. Chingizxon 1227-yilda vafot etdi. Uning avlodlari Xitoydan Sharqiy Yevropagacha cho'zilgan ulkan imperiyani boshqardi. Keyin imperiya bir necha davlatga bo'linib ketdi.",
    ],
    37: [
        "## Davlatning tuzilishi",
        "1235-yilgi qurultoyda mo'g'ullar g'arbga yurishga qaror qildi. Qo'shinga Botuxon boshchilik qildi. 1237–1240-yillarda rus yerlari bosib olindi. Ulug' xon O'qtoy o'lgach, Botuxon Volga bo'yiga qaytdi. Shu yerda Jo'ji ulusi, ya'ni Oltin O'rda davlati tuzildi.",
        "## Boshqaruv",
        "Muhim ishlar qurultoyda hal qilingan. Qo'shinni beklarbegi, xazina va devonni vazir boshqargan. Xizmat ko'rsatganlarga suyurg'ol, ya'ni meros qoladigan yer berilgan. Rus knyazlari xondan yorliq olib hukmronlik qilgan.",
        "## Soliqlar",
        "XIII asr o'rtasida aholi ro'yxatga olindi. Asosiy soliq \"chiqim\" deyilgan. Urush paytida qo'shimcha pul ham yig'ilgan. Soliqni bosqoqlar nazorat qilgan. Keyinroq bu ish rus knyazlariga topshirildi.",
        "## Gullagan davri",
        "Oltin O'rda O'zbekxon (1312–1342) va Jonibek davrida eng kuchli bo'ldi. O'zbekxon islomni davlat dini qildi. Saroy Botu va Saroy Berka dunyoning katta shaharlaridan edi. Yevropa qirollari va papalar xon bilan do'st bo'lishga intilgan. Erondagi Xuloku davlati bilan esa Kavkaz uchun urushlar bo'lgan.",
        "## Zaiflashuv",
        "Jonibekdan keyin taxt uchun kurash boshlandi. To'xtamishxon davlatni birlashtirdi, lekin Amir Temur bilan urushdi. 1395-yilda u yengildi, shaharlar vayron bo'ldi. Savdo yo'llari janubga ko'chdi. XV asrda Oltin O'rda Qrim, Qozon, Sibir, Qozoq xonliklari va No'g'ay O'rdasiga bo'lindi.",
    ],
    38: [
        "## Sun davri",
        "Sun sulolasi (960–1279) tarqoqlikni tugatdi. Dehqonlar chig'ir bilan suvni baland joylarga chiqardi. Suv tegirmonlari ko'paydi. Yerning katta qismi boy zamindorlar qo'liga o'tdi. Kambag'allar ularning yerini ijaraga olgan. Dehqonlar yiliga ikki marta soliq to'lagan.",
        "## Shahar va hunarlar",
        "Yirik shaharlar daryo va dengiz bo'yida joylashgan. Ustalar chinni va shoyi matolar yasagan. Sexga a'zo bo'lish majburiy edi. Paxta urug'ini Xitoyga O'rta Osiyo savdogarlari olib borgan.",
        "## Mo'g'ullar hukmronligi",
        "1279-yilda Xubilayxon Xitoyni to'liq bo'ysundirdi. Yuan sulolasi 1368-yilgacha hukmronlik qildi. Mo'g'ullar yuqori lavozimlarga chet elliklarni qo'ygan. Marko Polo ham Xubilay saroyida xizmat qilgan. Ko'p qog'oz pul chiqarilgani uchun narxlar oshdi, xalq qashshoqlashdi.",
        "## Min sulolasi",
        "1351-yilda dehqonlar qo'zg'oloni boshlandi. Unga sobiq rohib Chju Yuanchjan boshchilik qildi. 1368-yilda mo'g'ullar haydaldi va Min sulolasi tuzildi. Yangi hukumat soliqlarni kamaytirdi, kanal va to'g'onlarni tikladi. Aholi ko'paydi. Keyinroq esa soliqlar yana oshirildi.",
        "## Chjan Xe sayohatlari",
        "1405–1433-yillarda dengizchi Chjan Xe yetti marta uzoq safarga chiqdi. Uning flotida 62 ta yirik kema va 30 mingga yaqin odam bo'lgan. Kemalar Hindiston, Fors ko'rfazi va Sharqiy Afrikagacha yetgan. Bu safarlar Xitoy savdosini kengaytirdi. Xitoy elchilari Samarqandga, Ulug'bek saroyiga ham kelgan.",
    ],
    39: [
        "## Yer egalari",
        "XI–XII asrlarda Yaponiyada yirik xususiy yerlar paydo bo'ldi. Ular syoyen deb atalgan. Bu yerlar merosga o'tgan va soliqdan ozod edi. Kambag'al dehqonlar ularni ijaraga olgan.",
        "## Samuraylar",
        "Yer egalariga harbiy xizmat qilgan jangchilar samuray deb atalgan. Ular xizmati uchun yer olgan. Samuraylar Yevropa ritsarlariga o'xshagan. Xo'jayiniga sodiqlik ular uchun eng muhim burch edi.",
        "## Imperator va syogun",
        "Yaponiya imperatori mikado deyilgan. U rasman barcha yerning egasi edi. Lekin viloyat hokimlari mustaqil bo'lishga intilgan. XII asr oxirida Minamoto samuraylari bilan raqiblarini yengdi. U syogun, ya'ni oliy harbiy qo'mondon bo'ldi. Syogun Kamakura shahridan turib boshqargan, imperator esa Kiotoda qolgan. Shunday qilib, mamlakatda ikki hokimiyat paydo bo'ldi. Asosiy kuch syogun qo'lida edi.",
        "## Xalqning ahvoli",
        "Dehqonlar og'ir soliq to'lagan. XIV–XV asrlarda tez-tez ocharchilik bo'lgan. Kasalliklar ham ko'p odamni olib ketgan. Shuning uchun qishloqlarda noroziliklar chiqib turgan.",
        "## Shahar va savdo",
        "Yaponlar xitoyliklardan shoyi va lak tayyorlashni o'rgandi. Ular temir, mis, oltin va kumush qazib olgan. Yapon qilichi juda o'tkir va mustahkam bo'lgan. 1483-yilda chet elga 67 ming qilich sotilgan. Yelpig'ich, chinni va laklangan buyumlar ham mashhur edi. Sakai, Xakata va Nagasaki port shaharlari edi. Savdogarlar Koreya, Xitoy va Vyetnam bilan savdo qilgan.",
    ],
}

TOPICS = [
    topic(34, "Saljuqiylar davlati", TEXT[34], [
        tf("Mansikert jangi 1071-yilda bo'lgan.", "T", "Alp Arslon yengdi."),
        tf("Saljuqiylar slavyan sulolasi edi.", "F", "Ular o'g'uz turklaridan chiqqan."),
        tf("Iqto xizmat uchun berilgan yer.", "T", "Dastlab meros qolmagan."),
        tf("Mo'g'ullar saljuqiylardan yengildi.", "F", "1243-yilda mo'g'ullar yengdi."),
        mcq("Mansikertda kim asir tushdi?", ["Imperator Roman IV Diogen", "Alp Arslon", "To'g'rulbek", "Usmon"], "Vizantiya imperatori."),
        mcq("Davlatga kim asos solgan?", ["To'g'rulbek", "Boyazid", "Chingizxon", "Salohiddin"], "Saljuqbekning nevarasi."),
        mcq("Turk xalqi qanday shakllandi?", ["Turkiy qabilalar mahalliy aholi bilan aralashib", "Xitoydan ko'chib kelib", "Vikinglardan ajralib", "Arablardan bo'linib"], "Kichik Osiyoda."),
        mcq("Davlat qachon parchalandi?", ["XIV asr boshida", "X asrda", "1071-yilda", "1453-yilda"], "Beyliklarga bo'lindi."),
    ], terms=[
        ("Iqto", "xizmat uchun vaqtincha berilgan yer"),
        ("Beylik", "bey boshqargan kichik davlat"),
    ], dates=[
        ("1038-yil", "Saljuqiylar davlati tuzildi"),
        ("1071-yil", "Mansikert jangi"),
        ("1243-yil", "mo'g'ullar bosqini"),
    ], people=[
        ("To'g'rulbek", "davlat asoschisi"),
        ("Alp Arslon", "Mansikert g'olibi"),
    ]),

    topic(35, "Usmonli turklar davlati", TEXT[35], [
        tf("Konstantinopol 1453-yilda olindi.", "T", "Mehmed II davrida."),
        tf("Anqara jangida Boyazid yengdi.", "F", "Amir Temur yengdi."),
        tf("Yanicharlar sara piyoda qo'shin edi.", "T", "Sultonga juda sodiq bo'lgan."),
        tf("Usmonlilar davlati Misrda paydo bo'lgan.", "F", "Kichik Osiyoning shimoli-g'arbida."),
        mcq("Yildirim nima degani?", ["Yashin", "Arslon", "Tog'", "Podsho"], "Boyazidning laqabi."),
        mcq("Vazir lavozimini kim joriy qildi?", ["O'rxon", "Usmon", "Boyazid", "Mehmed II"], "Tanga ham zarb ettirgan."),
        mcq("Timor nima?", ["Otliq jangchiga berilgan yer", "Dengiz kemasi", "Jon solig'i", "Saroy"], "Xizmat davrida berilgan."),
        mcq("Vizantiya yana 50 yil yashashiga nima sabab bo'ldi?", ["Anqara jangi", "Salib yurishi", "Kulikovo jangi", "Papa yordami"], "Usmonlilar vaqtincha zaiflashdi."),
    ], terms=[
        ("Yanichar", "sultonning sara piyoda askari"),
        ("Timor", "xizmat uchun berilgan yer"),
    ], dates=[
        ("1299-yil", "Usmonlilar davlati tuzildi"),
        ("1402-yil", "Anqara jangi"),
        ("1453-yil", "Konstantinopol olindi"),
    ], people=[
        ("Usmon", "sulola asoschisi"),
        ("Boyazid Yildirim", "turk sultoni"),
        ("Mehmed II", "Konstantinopolni olgan sulton"),
    ]),

    topic(36, "Mo'g'ullar davlati", TEXT[36], [
        tf("Temuchin 1206-yilda ulug' xon bo'ldi.", "T", "Chingizxon deb ataldi."),
        tf("Mo'g'ullar asosan dengizda suzgan.", "F", "Ular ko'chmanchi chorvador edi."),
        tf("Ulus — xon o'g'illariga bo'lib berilgan yer.", "T", "To'rtta ulus bo'lgan."),
        tf("Taxt vorisi Jo'ji bo'lgan.", "F", "Voris O'qtoy edi."),
        mcq("Mo'g'ullar qanday jang qilgan?", ["Yolg'ondan chekinib, qanotdan urgan", "Faqat qal'ada o'tirgan", "Faqat tunda", "Kemalardan"], "Dushman qurshovda qolgan."),
        mcq("Xorazmshohlar davlati qachon olindi?", ["1219–1221-yillar", "1206-yil", "1237-yil", "1258-yil"], "Ko'p shahar vayron bo'ldi."),
        mcq("Keshik nima?", ["Xonning maxsus soqchilari", "Yig'ma uy", "Soliq", "Qurultoy"], "Doim jangovar holatda turgan."),
        mcq("Muhim masalalar qayerda hal qilingan?", ["Qurultoyda", "Vechada", "Parlamentda", "Ratushada"], "Xon ham shu yerda saylangan."),
    ], terms=[
        ("Shomonlik", "ruhlar va tabiat kuchlariga ishonish"),
        ("No'yon", "mo'g'ul zodagoni"),
        ("Qurultoy", "mo'g'ullar yig'ini"),
        ("Ulus", "xon avlodiga berilgan hudud"),
    ], dates=[
        ("1206-yil", "Mo'g'ullar davlati tuzildi"),
        ("1219–1221-yillar", "Xorazmshohlar yerining istilosi"),
        ("1227-yil", "Chingizxon vafoti"),
    ], people=[("Chingizxon (Temuchin)", "Mo'g'ullar davlati asoschisi")]),

    topic(37, "Oltin O'rda xonligi", TEXT[37], [
        tf("O'zbekxon islomni davlat dini qildi.", "T", "XIV asrda."),
        tf("Bosqoq — rus knyazi unvoni.", "F", "Bosqoq soliqni nazorat qilgan noib."),
        tf("Oltin O'rda Jo'ji ulusi ham deyiladi.", "T", "Botuxon Jo'jining o'g'li edi."),
        tf("To'xtamish Amir Temurni yengdi.", "F", "1395-yilda To'xtamish yengildi."),
        mcq("Asosiy soliq nima deyilgan?", ["Chiqim", "Ushr", "Jizya", "Patta"], "Aholi ro'yxati bo'yicha olingan."),
        mcq("Suyurg'ol nima?", ["Merosiy yer in'omi", "Jangchi", "Poytaxt", "Elchi"], "Xizmat uchun berilgan."),
        mcq("XV asrda qaysi xonlik paydo bo'ldi?", ["Qrim", "Misr", "Dehli", "Kordova"], "Qozon va Sibir xonliklari ham."),
        mcq("Oltin O'rda kim bilan Kavkaz uchun urushgan?", ["Xuloku davlati bilan", "Fransiya bilan", "Yaponiya bilan", "Novgorod bilan"], "Erondagi mo'g'ul davlati."),
    ], terms=[
        ("Suyurg'ol", "meros qoladigan yer in'omi"),
        ("Bosqoq", "soliqni nazorat qiluvchi noib"),
        ("Beklarbegi", "qo'shin boshlig'i"),
    ], dates=[
        ("XIII asr 40-yillari", "Oltin O'rda tuzildi"),
        ("1312–1342-yillar", "O'zbekxon hukmronligi"),
        ("1395-yil", "Amir Temur g'alabasi"),
    ], people=[
        ("Botuxon", "davlat asoschisi"),
        ("O'zbekxon", "eng kuchli xon"),
        ("To'xtamishxon", "Amir Temurning raqibi"),
    ]),

    topic(38, "Xitoy", TEXT[38], [
        tf("Yuan — mo'g'ullar sulolasi.", "T", "1368-yilgacha hukmronlik qildi."),
        tf("Min sulolasiga Xubilay asos solgan.", "F", "Asoschisi Chju Yuanchjan."),
        tf("Chjan Xe Sharqiy Afrikagacha suzgan.", "T", "Yetti marta safar qilgan."),
        tf("Ortiqcha qog'oz pul narxlarni tushirdi.", "F", "Narxlar oshib ketdi."),
        mcq("Chig'ir nima uchun kerak?", ["Suvni baland joyga chiqarish uchun", "Mato to'qish uchun", "Kema haydash uchun", "Pul zarb qilish uchun"], "Ekin yerlari ko'paygan."),
        mcq("Min sulolasi qachon tuzildi?", ["1368-yil", "1279-yil", "1206-yil", "1405-yil"], "Mo'g'ullar haydalgach."),
        mcq("Xitoyga paxta urug'i qayerdan borgan?", ["O'rta Osiyodan", "Yaponiyadan", "Amerikadan", "Angliyadan"], "Savdogarlar olib borgan."),
        mcq("Qo'zg'olon rahbari avval kim bo'lgan?", ["Rohib", "Xon", "Dengizchi", "Elchi"], "Chju Yuanchjan."),
    ], terms=[
        ("Chig'ir", "suv ko'taradigan g'ildirak"),
        ("Zamindor", "yirik yer egasi"),
    ], dates=[
        ("960–1279-yillar", "Sun sulolasi"),
        ("1279–1368-yillar", "Yuan sulolasi butun Xitoyda"),
        ("1405–1433-yillar", "Chjan Xe safarlari"),
    ], people=[
        ("Xubilayxon", "Yuan sulolasi asoschisi"),
        ("Chju Yuanchjan", "Min sulolasi asoschisi"),
        ("Chjan Xe", "dengizchi sarkarda"),
    ]),

    topic(39, "Yaponiya", TEXT[39], [
        tf("Syogun — oliy harbiy qo'mondon.", "T", "Amaldagi hokimiyat unda edi."),
        tf("Mikado — oddiy jangchi.", "F", "Mikado — imperator."),
        tf("Samuraylar ritsarlarga o'xshagan.", "T", "Xizmat uchun yer olgan."),
        tf("Syoyen yerlari og'ir soliq to'lagan.", "F", "Ular soliqdan ozod edi."),
        mcq("Birinchi syogun kim?", ["Minamoto", "Li Son Ge", "Xubilay", "Van Gon"], "XII asr oxirida."),
        mcq("Syogun qaysi shahardan boshqargan?", ["Kamakuradan", "Kiotodan", "Pekindan", "Nagasakidan"], "Imperator Kiotoda qolgan."),
        mcq("Yaponiyaning qaysi mahsuloti mashhur edi?", ["Qilich", "Vino", "Kahrabo", "Kakao"], "1483-yilda 67 mingtasi sotilgan."),
        mcq("Yaponlar shoyi tayyorlashni kimdan o'rgandi?", ["Xitoyliklardan", "Franklardan", "Arablardan", "Hindulardan"], "Lak sirini ham."),
    ], terms=[
        ("Samuray", "yapon jangchisi"),
        ("Syogun", "Yaponiyaning harbiy hukmdori"),
        ("Mikado", "Yaponiya imperatori"),
        ("Syoyen", "merosiy xususiy yer"),
    ], dates=[("XII asr oxiri", "syogunlik o'rnatildi")], people=[("Minamoto", "birinchi syogun")]),
]
