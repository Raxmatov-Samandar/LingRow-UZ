"""7-sinf «Jahon tarixi» (2017) — V bob, 40–44-§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Muhammad Tug'luq Xiljiyning emas, o'z otasi G'iyosiddin Tug'luqning vorisi.
- Tenochtitlan taxminan 1325-yilda qurilgan (darslikda XII asr).
- Amerikada it qadimdan boqilgan, banan esa yevropaliklardan keyin kelgan.
- Pulguksa ibodatxonasi VIII asrda (Silla davrida) qurilgan, Sechjon davrida emas.
- Sechjon davri asbobi yomg'ir miqdorini o'lchagan (oldindan aytmagan).
- Inklarning tugunli xati — kipu (darslikda «kiru»).
- Lalibela qoya ibodatxonalari Aksum davridan keyin qurilgan.
"""
from helpers import mcq, tf, topic

CHAPTER = "V bob. Osiyo, Amerika va Afrika xalqlari"

TEXT = {
    40: [
        "## \"Tonggi tarovat\" mamlakati",
        "Koreyslarning ilk davlati Choson deb atalgan. Bu so'z \"tonggi tarovat\" degan ma'noni beradi. Rivoyatga ko'ra, unga Tangun asos solgan. Miloddan avvalgi davr oxirida uning o'rnida uchta qirollik paydo bo'ldi: Koguryo, Pekche va Silla.",
        "## Uch qirollik",
        "Koguryo shimolda joylashgan va jangovar qo'shini bilan mashhur edi. U xitoyliklarni o'z yeridan siqib chiqardi. Pekche janubi-g'arbda edi. Uning olimlari Yaponiyaga yozuv va buddizmni olib borgan. Pekchelik olim yapon shahzodasiga ustoz bo'lgan. Silla esa avval eng kuchsizi edi.",
        "## Birlashish",
        "Silla Xitoyning Tan sulolasi bilan ittifoq tuzdi. 668-yilda yarimorol birlashdi. Urushlar to'xtab, xo'jalik va savdo rivojlandi. VIII asr Sillaning oltin davri bo'ldi. Shimolda esa Parxe davlati yashadi. X asrda uni ko'chmanchi kidanlar yo'q qildi.",
        "## Koryo davlati",
        "918-yilda sarkarda Van Gon Koryo sulolasiga asos soldi. Koreya nomi shu so'zdan chiqqan. Poytaxt hozirgi Keson shahri edi. 1231-yilda mo'g'ullar bostirib kirdi. Koreyslar uzoq qarshilik ko'rsatdi, lekin mamlakat mo'g'ullarga qaram bo'lib qoldi. XIV asr ikkinchi yarmida ular haydaldi.",
        "## Yangi Choson",
        "1392-yilda sarkarda Li Son Ge taxtni oldi va Li sulolasiga asos soldi. Mamlakat yana Choson deb ataldi. Poytaxt Xansonga, ya'ni hozirgi Seulga ko'chdi. XV asr o'rtasida Choson xo'jaligi va madaniyati gullab-yashnadi.",
    ],
    41: [
        "## Dehli sultonligi",
        "XII asr oxirida Shimoliy Hindistonni turk va afg'on qo'shinlari egalladi. 1206-yilda Dehli sultonligi tuzildi. Birinchi sulton Qutbiddin Oybek edi. Uning qo'shini asosan turkiy otliqlardan iborat bo'lgan. Sultonlik 1526-yilgacha yashadi. Eltutmish (1211–1236) Panjob, Sind va Bengaliyani bo'ysundirdi.",
        "## Yer egaligi",
        "Barcha yer sultonniki hisoblangan. Amaldorlarga xizmati uchun iqto berilgan. Ular soliqning bir qismini o'ziga olib, sultonga qo'shin yetkazgan. Xolisa yerlaridan tushgan daromad davlat xazinasiga ketgan. Mahalliy hind zamindorlari va masjidlarning ham yerlari bo'lgan.",
        "## Xiljiy va Tug'luqlar",
        "Alouddin Xiljiy kuchli qo'shin tuzib, mo'g'ullar hujumini qaytardi. 1325-yilda taxtga Muhammad Tug'luq keldi. U deyarli butun yarimorolni birlashtirdi. U mis tangani kumush bilan teng qilmoqchi bo'ldi. Lekin odamlar qalbaki tanga yasadi va pul qadrsizlandi. Keyingi sulton Feruzshoh soliqlarni kamaytirdi. Dehqonchilik va hunarmandchilik jonlandi.",
        "## Amir Temur yurishi",
        "XIV asr oxirida sultonlik zaiflashdi, knyazlar mustaqil bo'la boshladi. 1398-yilda Amir Temur sulton Mahmud qo'shinini yengib, Dehlini oldi. U Samarqandga ko'p hind ustasini olib ketdi.",
        "## So'nggi sulolalar",
        "Keyin Sayyidlar (1414–1451), so'ng afg'on Lo'diylar sulolasi hukmronlik qildi. Sultonlik ancha kichrayib qolgan edi. So'nggi sulton Ibrohim Lo'diy 1526-yilda Panipat jangida Boburdan yengildi. Shu bilan Dehli sultonligi tugadi va Boburiylar davlati boshlandi.",
    ],
    42: [
        "## Amerikaning tub aholisi",
        "Odamlar Amerikaga Osiyodan, hozirgi Bering bo'g'ozi orqali o'tgan. Ko'p qabilalar ovchilik qilgan. Markaziy va Janubiy Amerikada dehqonchilik rivojlangan. Ular makkajo'xori, kartoshka, pomidor, kakao va kungaboqar ekkan. Bu ekinlar boshqa qit'alarda noma'lum edi. Hindular temir asbob va g'ildirakli aravani bilmagan.",
        "## Mayyalar",
        "Mayyalar Yukatan yarimorolida yashagan. Ular ko'plab shahar-davlat tuzgan. Har birini \"buyuk kishi\" degan hukmdor boshqargan. Hokimiyat meros bo'lib o'tgan.",
        "## Asteklar",
        "Asteklar hozirgi Meksikada yashagan. Ular XIV asrda ko'l o'rtasidagi orolda Tenochtitlan shahrini qurdi. Yer kam bo'lgani uchun ko'lda \"suzuvchi dalalar\" yasagan. Ulardan yiliga bir necha marta hosil olingan. Oliy hukmdor tlatoani deb atalgan. Ustalar oltin taqinchoqlar va qush patidan kashtalar yasagan.",
        "## Inklar",
        "Inklar And tog'larida katta davlat tuzdi. Poytaxti Kusko edi. Hukmdor Oliy Inka \"Quyoshning o'g'li\" deb hisoblangan. Tog' yonbag'rida zinapoya shaklida dalalar qilingan. Hosilning uchdan ikki qismi davlat va ibodatxonalarga berilgan. Yomon yillarda xalqqa davlat omboridan don tarqatilgan.",
        "## Yo'llar va chorva",
        "Inklar yuk tashish va jun uchun lama va alpaka boqqan. Ular minglab kilometr tosh yo'l qurgan. Maxsus choparlar xabarni bir-biriga yugurib yetkazgan. Shunday qilib, ulkan davlatda buyruqlar juda tez tarqalgan. Yevropaliklar kelgunga qadar bu xalqlar o'ziga xos yuksak madaniyat yaratgan.",
    ],
    43: [
        "## Qit'a va xo'jaligi",
        "Afrikaning o'rmon va cho'llarida ovchi qabilalar yashagan. Savannada dehqonlar yerni temir chopqi bilan ishlagan. Sahroi Kabir atrofida barbar va tuareglar mol boqqan. VII asrdan arab savdogarlari tuz olib kelib, oltinga almashgan. Savdo yo'llarida shaharlar o'sgan.",
        "## Gana",
        "G'arbiy Afrikadagi birinchi yirik davlat Gana edi. U X asrda eng kuchli bo'ldi. Boyligi oltin savdosi va bojdan kelgan. Podshoning ulkan qo'shini bo'lgan. 1076-yilda Marokash hukmdori Ganani bosib oldi. Keyin davlat parchalandi.",
        "## Mali",
        "XIII asrda Mali kuchaydi. Sundiata Keyta (1230–1255) karvon yo'llari va oltin konlarini egalladi. Hukmdor Muso I 1324-yilda Makkaga haj qildi. U yo'lda juda ko'p oltin tarqatgan. Aytishlaricha, shundan keyin arab yurtlarida oltin arzonlashib ketgan. XV asrda Mali zaiflashdi.",
        "## Songai",
        "Songai davlatining poytaxti Niger bo'yidagi Gao shahri edi. U XIV asr oxirida Malidan ajralib chiqdi. Davlat savdo va oltindan boyidi. Maxsus yollanma qo'shin tuzildi. Amaldorlarning yerlarida qullar ishlagan. XVI asr oxirida Marokash sultoni uni bosib oldi.",
        "## Aksum",
        "Aksum hozirgi Efiopiya shimolida joylashgan. U IV–V asrlarda eng kuchli bo'ldi. Rim va Vizantiya bilan savdo qilgan. Shu aloqalar ta'sirida podshosi xristian dinini qabul qildi. Afsonaga ko'ra, birinchi podsho Sulaymonning o'g'li bo'lgan. VII asrda arablar uni Arabiston sohillaridan siqib chiqardi. Keyin davlat zaiflashib, parchalanib ketdi.",
    ],
    44: [
        "## Turklar",
        "Usmonlilar davrida me'morchilik yuksaldi. Me'mor Xoja Sinon 300 dan ortiq bino qurdi: masjid, madrasa, saroy va ko'priklar. Dengizchi Piri Rais O'rta yer dengizi xaritalarini tuzdi. Evliya Chalabiy ko'p yurtlarni kezib, \"Sayohatnoma\" yozdi.",
        "## Koreya",
        "Qirol Sechjon (1418–1450) ilm va madaniyatni qo'lladi. Uning davrida olimlar koreys alifbosini yaratdi. Quyosh va suv soatlari, yomg'ir miqdorini o'lchaydigan asbob yasaldi. Yulduzlar xaritasi tuzildi. Koreyadagi qadimgi Pulguksa ibodatxonasi hozir ham mashhur.",
        "## Mayya va asteklar",
        "Mayyalar o'z yozuvini yaratgan va nol belgisini ishlatgan. Kohinlar rasadxonada osmonni kuzatib, juda aniq taqvim tuzgan. Ular Quyosh tutilishini oldindan aytgan. Ibodatxonalar zinapoyali ehromlar ustiga qurilgan. Asteklar rasmli yozuvdan foydalangan. Poytaxtda zodagonlar va oddiy bolalar uchun alohida maktablar bo'lgan. Har yili shoirlar musobaqasi o'tkazilgan.",
        "## Inklar",
        "Inklarda harfli yozuv bo'lmagan. Ular ma'lumotni arqondagi tugunlar bilan saqlagan. Bu tugunli xat kipu deb ataladi. Tabiblar bosh suyagida ham jarrohlik qila olgan.",
        "## Afrika",
        "Afrikada tarix afsona va ertaklarda avloddan avlodga o'tgan. Aksumning o'z yozuvi bo'lgan, u Efiopiyada hozir ham ishlatiladi. Tombuktu madrasasida tarix, matematika va astronomiya o'qitilgan. Ustalar yog'och niqoblar va jez haykallar yasagan. Benin saroyidagi jez rasmlar ayniqsa mashhur. Ularda ov, urush va saroy hayoti tasvirlangan.",
    ],
}

TOPICS = [
    topic(40, "Koreya", TEXT[40], [
        tf("Koreya nomi Koryo so'zidan chiqqan.", "T", "Koryoga Van Gon asos solgan."),
        tf("Uch qirollikni Pekche birlashtirdi.", "F", "Silla birlashtirdi, 668-yilda."),
        tf("Choson \"tonggi tarovat\" degani.", "T", "Ilk koreys davlati."),
        tf("Li sulolasiga Tangun asos solgan.", "F", "Asoschisi Li Son Ge."),
        mcq("Silla kim bilan ittifoq tuzdi?", ["Tan sulolasi bilan", "Yaponiya bilan", "Mo'g'ullar bilan", "Kidanlar bilan"], "Xitoy sulolasi."),
        mcq("Yangi Choson poytaxti qaysi?", ["Xanson (Seul)", "Keson", "Pxenyan", "Kioto"], "1392-yildan keyin."),
        mcq("Pekche Yaponiyaga nimani olib borgan?", ["Yozuv va buddizmni", "Islomni", "Paxtani", "Poroxni"], "Olimlari u yerda ustoz bo'lgan."),
        mcq("Mo'g'ullar Koryoga qachon bostirib kirdi?", ["1231-yil", "918-yil", "1392-yil", "668-yil"], "Uzoq qarshilik bo'lgan."),
    ], terms=[
        ("Uch qirollik", "Koguryo, Pekche va Silla"),
        ("Kidanlar", "X asrda Parxeni yo'q qilgan ko'chmanchilar"),
    ], dates=[
        ("668-yil", "Silla yarimorolni birlashtirdi"),
        ("918–1392-yillar", "Koryo davlati"),
        ("1392-yil", "Li sulolasi"),
    ], people=[
        ("Tangun", "afsonaviy asoschi"),
        ("Van Gon", "Koryo asoschisi"),
        ("Li Son Ge", "Li sulolasi asoschisi"),
    ]),

    topic(41, "Hindiston", TEXT[41], [
        tf("Dehli sultonligi 1206-yilda tuzildi.", "T", "Birinchi sulton Qutbiddin Oybek."),
        tf("Mis tanga islohoti muvaffaqiyatli bo'ldi.", "F", "Pul qadrsizlanib ketdi."),
        tf("Amir Temur 1398-yilda Dehlini oldi.", "T", "Sulton Mahmudni yengdi."),
        tf("So'nggi sulton Eltutmish edi.", "F", "So'nggisi Ibrohim Lo'diy."),
        mcq("Mo'g'ullar hujumini qaysi sulton qaytardi?", ["Alouddin Xiljiy", "Ibrohim Lo'diy", "Mahmud", "Feruzshoh"], "Kuchli qo'shin tuzgan."),
        mcq("Xolisa nima?", ["Davlat yeri", "Masjid", "Qo'shin", "Kema"], "Daromadi xazinaga tushgan."),
        mcq("Feruzshoh nima qildi?", ["Soliqlarni kamaytirdi", "Poytaxtni yoqdi", "Dinni taqiqladi", "Mis tanga chiqardi"], "Xalq homiysi deb atalgan."),
        mcq("Ibrohim Lo'diyni kim yengdi?", ["Bobur", "Amir Temur", "Chingizxon", "Boyazid"], "1526-yil, Panipat."),
    ], terms=[
        ("Sultonlik", "sulton boshqargan davlat"),
        ("Xolisa", "davlat ixtiyoridagi yer"),
        ("Zamindor", "hind yer egasi"),
    ], dates=[
        ("1206–1526-yillar", "Dehli sultonligi"),
        ("1398-yil", "Amir Temur yurishi"),
    ], people=[
        ("Qutbiddin Oybek", "birinchi sulton"),
        ("Muhammad Tug'luq", "mis tanga chiqargan sulton"),
        ("Alouddin Xiljiy", "islohotchi sulton"),
    ]),

    topic(42, "Amerika o'rta asrlarda", TEXT[42], [
        tf("Inklar poytaxti Kusko edi.", "T", "And tog'larida."),
        tf("Asteklar Yukatanda yashagan.", "F", "Yukatanda mayyalar yashagan."),
        tf("Kartoshka va makkajo'xorining vatani Amerika.", "T", "Keyin boshqa qit'alarga tarqalgan."),
        tf("Hindular temir omoch ishlatgan.", "F", "Temirni bilmagan."),
        mcq("\"Suzuvchi dalalar\"ni kimlar yasagan?", ["Asteklar", "Inklar", "Mayyalar", "Vikinglar"], "Tenochtitlan atrofidagi ko'lda."),
        mcq("Inklar yukni nimada tashigan?", ["Lamada", "Otda", "Filda", "Tuyada"], "Ot Amerikada yo'q edi."),
        mcq("Tlatoani kim?", ["Asteklar hukmdori", "Inklar chopari", "Mayya kohini", "Dehqon"], "Oliy hukmdor va bosh kohin."),
        mcq("Inklar xabarni qanday yetkazgan?", ["Choparlar yugurib", "Kabutar bilan", "Kemada", "Otda"], "Tosh yo'llar bo'ylab."),
    ], terms=[
        ("Suzuvchi dala", "ko'l ustidagi sun'iy ekinzor"),
        ("Oliy Inka", "inklar hukmdori"),
        ("Lama", "tuyasimon yuk hayvoni"),
    ], dates=[
        ("I ming yillik", "mayya shahar-davlatlari"),
        ("XIV asr", "Tenochtitlan qurildi"),
    ]),

    topic(43, "Afrika xalqlari o'rta asrlarda", TEXT[43], [
        tf("Gana oltin savdosidan boyigan.", "T", "Boj ham olgan."),
        tf("Songai poytaxti Aksum shahri edi.", "F", "Poytaxti Gao."),
        tf("Muso I Makkaga haj qilgan.", "T", "1324-yilda."),
        tf("Aksum islomni qabul qilgan birinchi davlat.", "F", "U xristianlikni qabul qilgan."),
        mcq("Mali qudratini kim yaratdi?", ["Sundiata Keyta", "Abu Bakr", "Manelik", "Eltutmish"], "1230–1255-yillar."),
        mcq("Aksum qayerda joylashgan?", ["Hozirgi Efiopiyada", "Marokashda", "Senegalda", "Misrda"], "Qizil dengiz yaqinida."),
        mcq("Songaini kim bosib oldi?", ["Marokash sultoni", "Mo'g'ullar", "Vizantiya", "Fransiya"], "XVI asr oxirida."),
        mcq("Arab savdogarlari Afrikaga nima olib kelgan?", ["Tuz", "Kartoshka", "Kahrabo", "Choy"], "Uni oltinga almashgan."),
    ], terms=[
        ("Savanna", "daraxti siyrak issiq dasht"),
        ("Tranzit savdo", "boshqa yurtdan o'tib ketadigan mol savdosi"),
    ], dates=[
        ("X asr", "Gananing gullagan davri"),
        ("1324-yil", "Muso I ning haji"),
        ("IV–V asrlar", "Aksum yuksalishi"),
    ], people=[
        ("Sundiata Keyta", "Mali hukmdori"),
        ("Muso I", "boyligi bilan mashhur Mali hukmdori"),
    ]),

    topic(44, "Osiyo, Amerika va Afrika xalqlari madaniyati", TEXT[44], [
        tf("Koreys alifbosi Sechjon davrida yaratildi.", "T", "XV asrda."),
        tf("Inklar kitobni harflar bilan yozgan.", "F", "Ular tugunli xat — kipudan foydalangan."),
        tf("Mayyalar nol belgisini bilgan.", "T", "Taqvimi ham juda aniq bo'lgan."),
        tf("Xoja Sinon shoir edi.", "F", "U mashhur me'mor."),
        mcq("\"Sayohatnoma\" muallifi kim?", ["Evliya Chalabiy", "Piri Rais", "Sechjon", "Marko Polo"], "Turk sayyohi."),
        mcq("Tombuktu nimasi bilan mashhur?", ["Madrasasi bilan", "Qilichlari bilan", "Chinnisi bilan", "Vitrajlari bilan"], "G'arbiy Afrika shahri."),
        mcq("Asteklar qanday yozuv ishlatgan?", ["Rasmli", "Arab", "Lotin", "Kirill"], "Piktografik yozuv."),
        mcq("Benin ustalari nimadan rasm yasagan?", ["Jezdan", "Shishadan", "Qog'ozdan", "Muzdan"], "Saroy devorlarini bezagan."),
    ], terms=[
        ("Kipu", "inklarning tugunli xati"),
        ("Piktografiya", "rasmli yozuv"),
        ("Rasadxona", "osmonni kuzatish joyi"),
    ], dates=[("1418–1450-yillar", "Sechjon hukmronligi")], people=[
        ("Xoja Sinon", "turk me'mori"),
        ("Piri Rais", "dengizchi, xaritachi"),
        ("Sechjon", "koreys qiroli"),
    ]),
]
