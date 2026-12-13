"""5-sinf «Tarixdan hikoyalar» — VIII bob (35–38-mavzular). Matn o'z so'zlarimiz bilan."""
from helpers import mcq, tf, topic
from t5_6 import TEXT

CHAPTER = "VIII bob. O'zbekistonning qadimgi shaharlari, tarixiy yodgorliklari"

TOPICS = [
    topic(35, "O'zbekistonning tarixiy shaharlari", TEXT[35], [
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

    topic(36, "Toshkent — 2200 yoshda", TEXT[36], [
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

    topic(37, "O'zbekistonning tarixiy-me'moriy yodgorliklari", TEXT[37], [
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

    topic(38, "Jahonning mumtoz tarixiy yodgorliklari", TEXT[38], [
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
