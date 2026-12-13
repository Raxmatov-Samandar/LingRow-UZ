"""5-sinf «Tarixdan hikoyalar» — VIII bob (35–38-mavzular). Matn o'z so'zlarimiz bilan."""
from helpers import mcq, tf, topic

CHAPTER = "VIII bob. O'zbekistonning qadimgi shaharlari, tarixiy yodgorliklari"

TOPICS = [
    topic(35, "O'zbekistonning tarixiy shaharlari", [
        "O'zbekiston qadimiy shaharlari bilan butun dunyoga mashhur. Ularning ko'pchiligi ming yillar davomida savdo, hunarmandchilik va ilm markazi bo'lib kelgan.",
        "## Samarqand",
        "Samarqand — O'zbekistonning eng qadimgi shahri. 2007-yilda uning 2750 yilligi xalqaro miqyosda nishonlandi va shahar \"Amir Temur\" ordeni bilan taqdirlandi. Yozma manbalarda u avval Marokanda nomi bilan tilga olingan, dastlab mudofaa devori bilan o'ralgan qal'a bo'lgan. Miloddan avvalgi IV asrdan So'g'd poytaxti, keyin Amir Temur saltanatining poytaxti bo'lib, \"abadiy shaharlar\" qatoriga kirdi. Go'zalligi uchun \"Dunyoning husni\" deb ulug'langan; unda 70 dan ortiq yirik me'moriy yodgorlik bor.",
        "## Buxoro va Xiva",
        "Buxoroning 2500 yilligi 1997-yilda nishonlandi. Shahar nomi \"Tangri jamoli\" degan ma'noni beradi, ajdodlarimiz uni \"Ezgulik shahri\" ham deyishgan. Buxoro IX–X asrlarda, so'ng 1533-yildan 1925-yilgacha poytaxt bo'lgan va ilm-fan markazlaridan biri edi. Xorazm viloyatidagi Xiva (\"qumloq joy, qal'a\") ham Buxoro bilan tengdosh — 2500 yilligi 1997-yilda nishonlandi. Uni \"Ming gumbaz shahri\" deyishadi. Xivaning ichki shahri — Ichan qal'a asl holatida saqlangani uchun \"Jahon madaniy merosi\" ro'yxatiga kiritilgan. Xiva XVII asr boshidan 1920-yilgacha Xiva xonligining poytaxti bo'lgan.",
        "## Shahrisabz",
        "Qashqadaryo viloyatidagi Shahrisabz o'tmishda Kesh deb atalgan; yam-yashil bog'lari uchun \"yashil shahar\" nomini olgan. Amir Temur tug'ilgan Xoja Ilg'or qishlog'i shu shahar yaqinida. Mustaqillik yillarida Temur qurdirgan Oqsaroy ta'mirlandi. Shahrisabz 1996-yilda \"Amir Temur\" ordeni bilan taqdirlangan, 2002-yilda 2700 yilligi nishonlanib, \"Jahon madaniy merosi\" ro'yxatiga kiritilgan.",
    ], [
        tf("Samarqandning 2750 yilligi 2007-yilda nishonlangan.", "T", "Shahar \"Amir Temur\" ordeni bilan taqdirlangan."),
        tf("Buxoro nomi \"yashil shahar\" degan ma'noni beradi.", "F", "Buxoro — \"Tangri jamoli\"; \"yashil shahar\" — Shahrisabz."),
        tf("Xivaning Ichan qal'asi \"Jahon madaniy merosi\" ro'yxatiga kiritilgan.", "T", "Asl holati saqlangan yagona shahar sifatida."),
        tf("Shahrisabzda 70 dan ortiq madrasa bor.", "N", "70 dan ortiq yirik yodgorlik Samarqand haqida aytilgan; Shahrisabz madrasalari soni berilmagan."),
        mcq("Samarqand go'zalligi uchun qanday ulug'langan?", ["\"Dunyoning husni\"", "\"Ming gumbaz shahri\"", "\"Ezgulik shahri\"", "\"Tosh shahar\""], "\"Dunyoning husni\"."),
        mcq("Shahrisabz o'tmishda qanday atalgan?", ["Kesh", "Marokanda", "Binkat", "Choch"], "Kesh."),
        mcq("Buxoro va Xivaning 2500 yilligi qachon nishonlangan?", ["1997-yilda", "2007-yilda", "2002-yilda", "2009-yilda"], "1997-yilda."),
        mcq("\"Ming gumbaz shahri\" qaysi shahar?", ["Xiva", "Samarqand", "Buxoro", "Shahrisabz"], "Xiva."),
    ], terms=[
        ("Marokanda", "Samarqandning qadimgi nomi"),
        ("Ichan qal'a", "Xivaning ichki, devor bilan o'ralgan qismi"),
        ("Jahon madaniy merosi", "YUNESKO muhofazasidagi noyob yodgorliklar ro'yxati"),
    ], dates=[
        ("1997-yil", "Buxoro va Xivaning 2500 yilligi"),
        ("2002-yil", "Shahrisabzning 2700 yilligi"),
        ("2007-yil", "Samarqandning 2750 yilligi"),
    ]),

    topic(36, "Toshkent — 2200 yoshda", [
        "Toshkent 2200 yillik tarixga ega. Arxeologlar shaharning qadimgi o'rni hozirgi temiryo'l vokzali yaqinida, Salor kanali bo'yida ekanini aniqladi. Bu joy \"Ming o'rik\" va \"Ming o'rik tepa\" deb atalgan — u yerda katta o'rikzor bo'lgan. VI asrda shahar Choch viloyatining markaziga aylandi.",
        "## Shahar nomlari",
        "Xitoy manbalarida Toshkent \"Shi\" — \"Tosh shahar\" deb tilga olingan. Abu Rayhon Beruniy \"Hindiston\" kitobida \"Toshkent\" nomini ishlatgan. Arablar shaharni \"Shosh\", \"Shoshkent\", \"Madinat ash-Shosh\" va \"Binkat\" (\"uzoqdan ko'rinib turuvchi shahar\") deb atashgan. Toshkent xalqaro karvon yo'lida joylashgani uchun hunarmandchilik rivojlangan; shahar hududidan turli mamlakatlar tangalari topilgani uning qizg'in savdo markazi bo'lganini tasdiqlaydi.",
        "## Mustaqil O'zbekiston poytaxti",
        "Bugun Toshkent dunyoning go'zal shaharlaridan biriga aylangan. 1991-yilda Alisher Navoiy nomidagi O'zbekiston Milliy bog'i barpo etilib, unda shoir haykali o'rnatildi. 1992-yilda Mustaqillik maydonida O'zbekiston xaritasi tasvirlangan Mustaqillik monumenti qad rostladi. 2005-yilda uning oldiga \"Baxtiyor ona\" haykali o'rnatilib, majmua \"Mustaqillik va ezgulik monumenti\" deb ataldi. Unga \"Ezgulik arkasi\" orqali kiriladi: tepadagi oq laylaklar tinchlik va farovonlik, qanot qoqayotgan turnalar esa kelajakka parvoz ramzi. 1993-yilda shahar markazidagi xiyobonda Amir Temur haykali o'rnatildi.",
        "2009-yilda Toshkentning 2200 yilligi nishonlanib, shahar davlatning oliy mukofoti — \"Mustaqillik\" ordeni bilan taqdirlandi.",
    ], [
        tf("Toshkentning qadimgi o'rni Salor kanali bo'yida bo'lgan.", "T", "Hozirgi temiryo'l vokzali yaqinida."),
        tf("Xitoy manbalarida Toshkent \"Binkat\" deb atalgan.", "F", "Xitoy manbalarida — \"Shi\"; \"Binkat\" — arablar bergan nom."),
        tf("2009-yilda Toshkent \"Mustaqillik\" ordeni bilan taqdirlangan.", "T", "2200 yillik yubiley munosabati bilan."),
        tf("\"Ming o'rik\" o'rikzori XX asrda kesib tashlangan.", "N", "O'rikzor taqdiri haqida matnda ma'lumot yo'q."),
        mcq("\"Shi\" nomi nimani anglatadi?", ["Tosh shahar", "Ming o'rik", "Uzoqdan ko'rinuvchi shahar", "Daryo bo'yi"], "\"Shi\" — \"Tosh shahar\"."),
        mcq("Mustaqillik monumentiga qaysi tasvir tushirilgan?", ["O'zbekiston xaritasi", "Amir Temur siymosi", "Laylak", "Davlat gerbi"], "O'zbekiston xaritasi."),
        mcq("\"Baxtiyor ona\" haykali qachon o'rnatilgan?", ["2005-yilda", "1992-yilda", "1993-yilda", "2009-yilda"], "2005-yilda."),
        mcq("Toshkent VI asrda qaysi viloyatning markazi bo'lgan?", ["Choch", "So'g'd", "Xorazm", "Baqtriya"], "Choch (Toshkent) viloyatining."),
    ], terms=[
        ("Binkat", "\"uzoqdan ko'rinib turuvchi shahar\" — Toshkentning arabcha nomlaridan"),
        ("Choch (Shosh)", "Toshkent vohasining qadimgi nomi"),
        ("Monument", "muhim voqeaga bag'ishlangan ulkan yodgorlik"),
    ], dates=[
        ("VI asr", "Toshkent Choch viloyati markaziga aylandi"),
        ("1992-yil", "Mustaqillik monumenti barpo etildi"),
        ("2009-yil", "Toshkentning 2200 yilligi nishonlandi"),
    ]),

    topic(37, "O'zbekistonning tarixiy-me'moriy yodgorliklari", [
        "O'zbekiston shaharlarida asrlar osha saqlanib kelgan noyob me'moriy obidalar ko'p. Ular ajdodlarimizning yuksak mahoratidan dalolat beradi.",
        "## Ismoil Somoniy maqbarasi va Minorayi Kalon",
        "Buxorodagi Ismoil Somoniy maqbarasini IX asrda Movarounnahrning mashhur hukmdori Ismoil Somoniy bunyod ettirgan. Uning to'rt tomoni deyarli bir xil; pishiq g'ishtdan terilgan devorlari bo'yra to'qimasini eslatadi, usti gumbaz bilan, atrofi to'rtta qubba bilan bezatilgan. Buxorodagi Minorayi Kalon (\"Katta minora\")ni 1127-yilda Arslonxon qurdirgan. Poydevori 9 metr chuqurlikda, balandligi 50 metr; tepasidagi 16 darchadan atrof kuzatilgan, unga ichkaridagi 104 pog'onali aylanma zina orqali chiqilgan.",
        "## Registon",
        "\"Registon\" — \"mayda tosh to'shalgan joy\", ya'ni shaharning markaziy maydoni; unda bayram va sayllar o'tkazilgan. Samarqand Registonida uchta madrasa bor. Ulug'bek madrasasi XV asrda qurilgan, ikki qavatli. Sherdor va Tillakori madrasalarini XVII asrda Samarqand hokimi Yalangto'sh Bahodir qurdirgan. Sherdor peshtoqida oq ohuni quvayotgan sher va odam yuzli quyosh tasvirlangan. Tillakori masjidi bezagiga ko'p oltin sarflangani uchun shunday atalgan. Bugun Registonda \"Sharq taronalari\" xalqaro musiqa festivali o'tkaziladi.",
        "## Ichan qal'a",
        "Xivaning ichki qismi — Ichan qal'a 26 gektar maydonni egallaydi va unda 54 ta noyob obida bor: Ko'hna Ark, madrasa, masjid, maqbaralar. 1961-yilda majmua muzeyga aylantirildi, 1990-yilda YUNESKO qarori bilan \"Jahon madaniy merosi\" ro'yxatiga kiritildi.",
    ], [
        tf("Ismoil Somoniy maqbarasi Buxoroda joylashgan.", "T", "IX asrda qurilgan."),
        tf("Minorayi Kalonni Ismoil Somoniy qurdirgan.", "F", "Minorayi Kalonni 1127-yilda Arslonxon qurdirgan."),
        tf("Sherdor va Tillakori madrasalarini Yalangto'sh Bahodir qurdirgan.", "T", "XVII asrda."),
        tf("Ulug'bek madrasasida 500 talaba o'qigan.", "N", "Talabalar soni matnda aytilmagan."),
        mcq("Minorayi Kalonning balandligi qancha?", ["50 metr", "104 metr", "9 metr", "26 metr"], "50 metr; poydevori 9 metr chuqurlikda."),
        mcq("\"Registon\" so'zi nimani anglatadi?", ["Mayda tosh to'shalgan joy", "Katta minora", "Oltin bilan bezatilgan", "Ichki qal'a"], "Registon — mayda tosh to'shalgan joy."),
        mcq("Tillakori madrasasi nima uchun shunday atalgan?", ["Masjid bezagiga ko'p oltin sarflangani uchun", "Peshtoqida sher tasvirlangani uchun", "Ulug'bek qurdirgani uchun", "Tilla tangalar zarb etilgani uchun"], "\"Tillakori\" — oltin bilan ishlangan."),
        mcq("Ichan qal'ada nechta noyob obida bor?", ["54 ta", "26 ta", "16 ta", "104 ta"], "26 gektarda 54 ta obida."),
    ], terms=[
        ("Maqbara", "marhum dafn etilgan me'moriy inshoot"),
        ("Minora", "tepaga torayib boradigan baland inshoot"),
        ("Registon", "Sharq shaharlarining markaziy maydoni"),
        ("Peshtoq", "binoning baland, bezakli kirish qismi"),
    ], dates=[
        ("IX asr", "Ismoil Somoniy maqbarasi qurildi"),
        ("1127-yil", "Minorayi Kalon qurildi"),
        ("1990-yil", "Ichan qal'a \"Jahon madaniy merosi\" ro'yxatiga kiritildi"),
    ], people=[
        ("Ismoil Somoniy", "Movarounnahr hukmdori"),
        ("Arslonxon", "Minorayi Kalonni qurdirgan hukmdor"),
        ("Yalangto'sh Bahodir", "Samarqand hokimi, Sherdor va Tillakori quruvchisi"),
    ]),

    topic(38, "Jahonning mumtoz tarixiy yodgorliklari", [
        "Dunyoning turli burchaklarida insoniyat madaniyatining ramziga aylangan mashhur obidalar bor. Ularning har biri o'z davrining mahorati va g'oyasini aks ettiradi.",
        "## Piza minorasi va Tauer ko'prigi",
        "Piza minorasi XII–XIV asrlarda Italiyaning Piza shahrida qurilgan. U 8 qavatli, oq marmardan, balandligi 54,5 metr; tepasiga 300 pog'onali zinadan chiqiladi. Zamin cho'kkani uchun minora bir tomonga og'ib qolgan va \"Qulayotgan minora\" deb ataladi. Londondagi Temza daryosi ustidagi Tauer ko'prigini muhandis G. Jons loyihalagan, qurilish 1894-yilda tugagan. Ko'prik ikki qavatli: kemalar o'tganda pastki qavat ikki tabaqaga bo'linib ko'tariladi, yuqori piyoda yo'laklaridan esa odamlar o'tishda davom etadi.",
        "## Tojmahal",
        "Hindistonning Agra shahri yaqinidagi Tojmahal maqbarasi jahon me'morchiligining betakror namunasi va dunyo mo'jizalaridan biri hisoblanadi. Uni Bobur avlodlaridan bo'lgan hukmdor Shoh Jahon sevimli rafiqasi Mumtoz Mahal xotirasiga qurdirgan; maqbara 1653-yilda qurib bitkazilgan.",
        "## Eyfel minorasi va Ozodlik haykali",
        "Parijdagi Eyfel minorasi metalldan ishlangan; uni muhandis Gustav Eyfel XIX asr texnikasi yutug'ining ramzi sifatida 1889-yilgi Jahon ko'rgazmasiga qurgan. Balandligi 300 metrga yaqin, og'irligi qariyb 9 ming tonna; kuchli shamolda tebranadi, ammo qulamaydi. Nyu-Yorkdagi Ozodlik haykalini fransuz haykaltaroshi F. Bartoldi yaratgan. Po'latdan yasalib, sirti mis bilan qoplangan haykal 1886-yilda AQShga olib kelindi va 28-oktabrda ochildi. U AQSh tashkil topganining 100 yilligi munosabati bilan fransuz xalqining do'stlik tuhfasi edi. Ma'buda qo'lidagi taxtachada 1776-yil 4-iyul — Mustaqillik Deklaratsiyasi qabul qilingan sana yozilgan; tojidagi 7 nur 7 dengiz va 7 qit'a ramzi.",
    ], [
        tf("Piza minorasi zamin cho'kkani uchun og'ib qolgan.", "T", "Shu sababli \"Qulayotgan minora\" deyiladi."),
        tf("Tojmahalni Zahiriddin Muhammad Bobur qurdirgan.", "F", "Tojmahalni Bobur avlodi Shoh Jahon qurdirgan."),
        tf("Ozodlik haykali fransuz xalqining Amerika xalqiga tuhfasi.", "T", "AQShning 100 yilligi munosabati bilan."),
        tf("Tauer ko'prigini qurishda 10 ming ishchi qatnashgan.", "N", "Ishchilar soni matnda aytilmagan."),
        mcq("Eyfel minorasi qaysi yili qurilgan?", ["1889-yilda", "1894-yilda", "1886-yilda", "1653-yilda"], "1889-yilgi Jahon ko'rgazmasi uchun (darslikda 1899-yil deb xato bosilgan)."),
        mcq("Tojmahal qaysi shahar yaqinida joylashgan?", ["Agra", "Dehli", "Piza", "Parij"], "Hindistonning Agra shahri yaqinida."),
        mcq("Ozodlik haykalini kim yaratgan?", ["F. Bartoldi", "G. Eyfel", "G. Jons", "Shoh Jahon"], "Fransuz haykaltaroshi Bartoldi."),
        mcq("Ozodlik ma'budasi tojidagi 7 nur nimaning ramzi?", ["7 dengiz va 7 qit'a", "Haftaning 7 kuni", "7 ta shtat", "Qadimgi dunyoning 7 mo'jizasi"], "7 dengiz va 7 qit'a."),
    ], terms=[
        ("Boburiylar", "1526-yildan Hindistonda hukmronlik qilgan Bobur avlodlari"),
        ("Deklaratsiya", "rasmiy bayonot, e'lon"),
        ("Marmar", "bezakli, qattiq tosh"),
    ], dates=[
        ("1653-yil", "Tojmahal qurib bitkazildi"),
        ("1776-yil 4-iyul", "AQSh Mustaqillik Deklaratsiyasi qabul qilindi"),
        ("1886-yil 28-oktabr", "Ozodlik haykali ochildi"),
        ("1889-yil", "Eyfel minorasi qurildi"),
        ("1894-yil", "Tauer ko'prigi ochildi"),
    ], people=[
        ("Shoh Jahon", "boburiy hukmdor, Tojmahal quruvchisi"),
        ("Gustav Eyfel", "fransuz muhandisi"),
        ("F. Bartoldi", "Ozodlik haykali muallifi"),
    ]),
]
