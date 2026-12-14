"""7-sinf «O'zbekiston tarixi» (2022) — 22–25-mavzular. Matn o'z so'zlarimiz bilan."""
from helpers import mcq, tf, topic

CHAPTER = "VII–X asrlar"

TEXT = {
    22: [
        "## Xalifalikning zaiflashuvi",
        "Movarounnahr va Xuroson aholisining tez-tez qo'zg'olon ko'tarishi, tinimsiz ichki urush va ziddiyatlar Arab xalifaligi hokimiyatini zaiflashtirdi. Bu esa mintaqada mustaqil davlatlarning paydo bo'lishiga yo'l ochdi.",
        "## Qarluqlar",
        "Qarluqlar qadimda Oltoyning g'arbida, so'ng Irtish daryosining o'rta oqimida yashagan turkiy qabilalar edi; VI–VII asrlarda ular Turk xoqonligi tarkibida bo'lgan. VIII asr o'rtalarida Yettisuvda Qarluqlar davlati tuzildi, poytaxti Chu daryosidan shimolroqdagi Suyob shahri edi, hukmdori \"yabg'u\" yoki \"jabg'u\" deb atalgan. Poytaxtdan tashqari Jo'l, Navkat, Karmankat, Yor kabi shaharlar bo'lgan. Aholi chorvachilik, tog' jilg'alari bo'yida dehqonchilik qilgan, Sharqiy Turkiston va Movarounnahr bilan savdo qilib, chetga jun, gilam, sholcha va namat chiqargan. X asr o'rtalarida qarluqlarning katta qismi musulmon bo'lgan. X asrda ular Shosh, Farg'ona va Zarafshon vodiylariga kelib o'rnashib, o'troq aholiga singib ketgan.",
        "## O'g'uzlar",
        "G'arbiy Turk xoqonligi tanazzulidan keyin tuzilgan yirik etnik uyushmalardan biri o'g'uzlar (arab-fors manbalarida guzlar) edi. Ularning katta qismi Sirdaryo havzasi va Orol bo'yida o'rnashib, IX asr oxiri – X asr boshida O'g'uzlar davlatiga asos soldi; poytaxti Sirdaryo quyi oqimidagi Yangikent edi. X asrdan o'g'uzlar islomni qabul qildi. Qipchoqlarning zarbasidan so'ng davlat bo'linib ketdi: bir qismi Shimoliy Kavkaz dashtlariga ketdi, boshqa qismi saljuqiylar boshchiligida Old Osiyoni istilo qilishga kirishdi. Darslik qarluqlarning o'zbek va tojiklar, o'g'uzlarning turkman, ozarbayjon va qoraqalpoqlar etnogenezidagi muhim o'rnini ta'kidlaydi.",
        "## Tohiriylar",
        "Xalifa Horun ar-Rashid (786–809) vafotidan so'ng uning o'g'illari Ma'mun va Amin o'rtasida 809–813-yillarda taxt uchun kurash bo'ldi. Ma'munga Hirot zodagonlaridan Tohir ibn Husayn boshliq Xuroson va Movarounnahr mulkdorlari yordam berdi. Tohir 811-yilda Ray yaqinida Aminning sarkardasi Ali Moxonni yengib, \"Zul yaminayn\" (\"ikki qo'lda kurashuvchi\") laqabini olgan. 813-yilda Bag'dod olinib, Ma'mun xalifa bo'ldi, Tohir esa 821-yilda Xuroson va Movarounnahr noibi etib tayinlandi va Tohiriylar sulolasiga (821–873) asos soldi; sulola rasman abbosiylarga qaram edi. Ma'mun Somonxudotning nabiralarini ham noib qilib tayinladi: Nuhga Samarqand, Ahmadga Farg'ona, Yahyoga Shosh va Ustrushona, Ilyosga Hirot tegdi.",
        "## Safforiylar",
        "Tohiriylar davrida mehnatkashlarning ahvoli og'irligicha qoldi. Dehqonlar zulmi va og'ir soliqlardan bezor bo'lgan xalq qo'zg'olon ko'tardi, unga \"g'oziylar\" ham qo'shildi. Qo'zg'olonga misgar hunarmand aka-uka Ya'qub va Amr ibn Layslar boshchilik qilib, 873-yilda Xuroson poytaxti Nishopurni egalladi. Tohiriylar hukmronligi tugab, hokimiyat Safforiylarga o'tdi; sulola nomi asoschisi Ya'qub ibn Lays as-Saffor nomidan olingan. Uning yirik hukmdorlari Ya'qub ibn Lays (873–879) va Amr ibn Lays (879–900) edi.",
    ],
    24: [
        "## Somoniylarning kelib chiqishi",
        "Ko'pchilik manbalarga ko'ra, Somonxudotlar shajarasi sosoniy shohanshohi Xurmuzd IV ning sarkardasi Bahrom Chubinga borib taqaladi. Bahrom Chubin Armaniston va Ozarbayjon, keyin Ray va Xuroson noibi bo'lgan; ayrim ma'lumotlarga ko'ra, u sosoniylar xizmatidagi o'g'uz turklaridan edi. Uning avlodlari Balxda yashab, Xuroson va Movarounnahrga noib etib yuborilgan.",
        "## Nasr va Ismoil",
        "IX asrda Movarounnahrga avval Nuh, so'ng Ahmad boshchilik qilib, o'z nomidan mis chaqalar zarb etdi. Ahmad vafotidan so'ng uning o'g'li Nasr Samarqandni markaz qilib, Movarounnahrni birlashtirish va Xurosondan ajratish choralarini ko'rdi; IX asrning oxirgi choragida u butun Movarounnahr hukmdoriga aylanib, o'z nomidan kumush dirham zarb ettirdi. Ismoil 849-yilda Farg'onada tug'ilgan, 14 yoshida otasidan ayrilib, akasi Nasr qo'lida qolgan. Ko'p o'tmay aka-uka o'rtasida taxt uchun kurash boshlanib, 888-yilgi jangda Ismoil g'olib chiqdi; akasi vafotidan keyin u butun Movarounnahr hukmdori bo'ldi. Ismoil Taroz shahrini zabt etib, dashtliklarga qattiq zarba berdi.",
        "## Safforiylar ustidan g'alaba",
        "Movarounnahrning mustaqillikka intilishi xalifalarga yoqmas edi. Xalifa Mu'tazid safforiylar hukmdori Amr ibn Laysga Xuroson bilan birga Movarounnahrni boshqarish huquqini beruvchi farmon chiqarib, uni Ismoilga qarshi gijgijladi. Urush Ismoilning g'alabasi bilan tugadi, butun Xuroson somoniylarga o'tdi va xalifa Ismoilga hukmdorlik yorlig'ini yuborishga majbur bo'ldi. Ismoil Somoniy Movarounnahr va Xurosonni birlashtirdi, poytaxt Buxoro bo'ldi. U Farg'ona, Isfijob, Shosh, Samarqand, Buxoro, Xorazm, Chag'oniyon, Xuttalon, Kesh, Xuroson, Seyiston, G'azna kabi viloyatlarni bir davlatga birlashtirib, markazlashgan davlatchilik asoslarini tikladi.",
        "## Davlat boshqaruvi",
        "Somoniylar boshqaruvi amir dargohi va devonlar (vazirliklar)dan iborat edi. Narshaxiy yozishicha, davlat o'nta devon orqali boshqarilgan, ular orasida vazir devoni bosh mahkama bo'lgan; moliya, davlat hujjatlari, soqchilar boshlig'i, xat-xabar, saroy, davlat xos mulklari, muhtasib, vaqf va qozilik devonlari ham bor edi. Nasr II davrida Buxoroning Registon maydonida amir qasri qarshisida devonlar uchun saroy qurilgan. Mahkama xizmatchilari Qur'on va shariatni biladigan, arab, fors, turk tillarini puxta egallagan savodli aslzodalardan tanlangan; davlat ishiga kirish uchun davlat tili, huquq, tarix, adabiyot va hisobni bilish talab etilgan.",
        "## Qo'shin",
        "Ismoil Somoniy muntazam sarbozlardan iborat yaxshi qurollangan qo'shin tuzdi. Uzoq va yaxshi xizmat qilgan sarbozlar \"hojib\" lavozimiga ko'tarilgan, hojiblar boshlig'i \"hojib ul-hujob\" yoki \"hojibi buzruk\" deyilib, bu oliy unvon edi. Lashkar doimiy saralangan qismlar (gvardiya) va zarurat bo'lganda viloyatlardan yig'iladigan qismlarga bo'lingan. Gvardiyada xizmat kamida sakkiz bosqichli bo'lib, oddiy piyodadan to'rt kishilik guruh boshlig'i — visoqboshigacha, so'ng haylboshigacha ko'tarilish mumkin edi. Somoniylar xizmatidagi turkiy qullar orasidan Samjuriy, Alptegin, Tosh, Foyiq kabi hokim va sarkardalar yetishib chiqqan; Alptegin Xuroson hokimi bo'lib, uning quli Sabuk (Sabuktegin) ham yirik sarkardaga aylangan.",
        "## Yer egaligi va tanazzul",
        "IX–X asrlarda katta yer egalari yerni kadivarlarga ishlatishdan ko'ra kam yerli dehqonlarga ijaraga berishni afzal ko'rgan; ijarachilar \"barzikor\" yoki \"qo'shchi\" deyilgan. X asrda xizmat evaziga yer-suv mulki — iqto in'om qilish boshlandi, uning egasi muqto yoki iqtodor deyilgan; iqto dastlab ma'lum muddatga berilib, meros qolmagan. Yerlar mulki sultoniy (davlat yerlari), mulk yerlari, vaqf yerlari, mulki xos (din peshvolari va sayyidlar yerlari) va jamoa yerlariga bo'lingan. Ismoil vafotidan keyin ichki nizolar avj olib, iqtisodiy tanglik yuzaga keldi, hatto sarbozlarga maosh to'lash uchun aholidan ikki marta soliq olindi. X asr oxirida hokimiyat qoraxoniylarga o'tdi, Xuroson va G'azna esa g'aznaviylar qo'liga o'tdi.",
    ],
}

TOPICS = [
    topic(22, "Qarluqlar. O'g'uzlar. Tohiriylar", TEXT[22], [
        tf("Qarluqlar davlatining poytaxti Suyob bo'lgan.", "T", "Chu daryosidan shimolroqda."),
        tf("O'g'uzlar davlatining poytaxti Samarqand bo'lgan.", "F", "Poytaxt Sirdaryo quyi oqimidagi Yangikent edi."),
        tf("Tohiriylar rasman abbosiylarga qaram bo'lgan.", "T", "Shunday."),
        tf("Qarluqlar davlati 300 yil yashagan.", "N", "Bu haqda aytilmagan."),
        mcq("Tohir ibn Husaynga berilgan \"Zul yaminayn\" laqabi nimani anglatadi?", ["Ikki qo'lda kurashuvchi", "Niqobdor", "Eng yaxshi musulmon", "Gavhar shahri"], "\"Ikki qo'lda kurashuvchi\"."),
        mcq("Safforiylar qo'zg'oloniga kimlar boshchilik qilgan?", ["Ya'qub va Amr ibn Lays", "Nuh va Ahmad", "Ma'mun va Amin", "Nasr va Ismoil"], "Misgar aka-uka Ya'qub va Amr ibn Lays."),
        mcq("Ma'mun Ahmad ibn Asadga qaysi viloyatni bergan?", ["Farg'ona", "Samarqand", "Hirot", "Shosh"], "Farg'onani."),
        mcq("Tohiriylar sulolasi qachon hukmronlik qilgan?", ["821–873", "750–783", "873–900", "651–705"], "821–873-yillarda."),
    ], terms=[
        ("Yabg'u (jabg'u)", "Qarluqlar davlati hukmdori unvoni"),
        ("Guzlar", "arab-fors manbalarida o'g'uzlar nomi"),
        ("Safforiylar", "Ya'qub ibn Lays as-Saffor asos solgan sulola"),
    ], dates=[
        ("VIII asr o'rtasi", "Qarluqlar davlati tuzildi"),
        ("809–813", "Ma'mun va Amin kurashi"),
        ("821–873", "Tohiriylar sulolasi"),
        ("873-yil", "safforiylar Nishopurni egalladi"),
    ], people=[
        ("Horun ar-Rashid", "abbosiy xalifa (786–809)"),
        ("Ma'mun", "abbosiy xalifa"),
        ("Tohir ibn Husayn", "Tohiriylar sulolasi asoschisi"),
        ("Ya'qub ibn Lays", "Safforiylar asoschisi"),
    ]),

    topic(24, "Somoniylar", TEXT[24], [
        tf("Ismoil Somoniy 849-yilda Farg'onada tug'ilgan.", "T", "Shunday."),
        tf("888-yilgi jangda Nasr g'olib chiqqan.", "F", "888-yilda Ismoil g'olib chiqqan."),
        tf("Somoniylar davlatining poytaxti Buxoro bo'lgan.", "T", "Shunday."),
        tf("Ismoil Somoniy 40 yil hukmronlik qilgan.", "N", "Hukmronlik muddati aytilmagan."),
        mcq("Narshaxiyga ko'ra Somoniylar davlati nechta devon orqali boshqarilgan?", ["O'nta", "Beshta", "Yettita", "O'n ikkita"], "O'nta devon."),
        mcq("Somoniylar saroyidagi oliy harbiy unvon qaysi?", ["Hojib ul-hujob", "Visoqboshi", "Haylboshi", "Muhtasib"], "Hojib ul-hujob (hojibi buzruk)."),
        mcq("Xizmat evaziga in'om qilingan yer-suv mulki qanday atalgan?", ["Iqto", "Vaqf", "Mulki xos", "Barzikor"], "Iqto."),
        mcq("Xalifa Mu'tazid Ismoilga qarshi kimni gijgijlagan?", ["Amr ibn Lays", "Tohir ibn Husayn", "Alptegin", "Rofe ibn Lays"], "Safforiylar hukmdori Amr ibn Laysni."),
    ], terms=[
        ("Devon", "vazirlik, mahkama"),
        ("Hojib", "uzoq xizmat qilgan sarbozga beriladigan lavozim"),
        ("Iqto", "xizmat evaziga beriladigan yer-suv mulki"),
        ("Barzikor (qo'shchi)", "yer ijarachisi"),
        ("Vaqf yerlari", "masjid, madrasa va xonaqohlarga berilgan yerlar"),
    ], dates=[
        ("849-yil", "Ismoil Somoniy tug'ildi"),
        ("888-yil", "Ismoil Nasr ustidan g'alaba qildi"),
        ("X asr oxiri", "hokimiyat qoraxoniylarga o'tdi"),
    ], people=[
        ("Bahrom Chubin", "somoniylar ajdodi deb hisoblanadigan sarkarda"),
        ("Nasr ibn Ahmad", "Movarounnahrni birlashtirgan hukmdor"),
        ("Ismoil Somoniy", "Somoniylar davlatini mustahkamlagan hukmdor"),
        ("Alptegin", "somoniylar sarkardasi, Xuroson hokimi"),
    ]),
]
