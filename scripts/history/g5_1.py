"""5-sinf «Tarixdan hikoyalar» — I bob (1–7-mavzular). Matn o'z so'zlarimiz bilan."""
from helpers import mcq, tf, topic
from t5_1 import TEXT

CHAPTER = "I bob. Tarix — o'tmish guvohi va bugungi kun uchun ibrat maktabi"

TOPICS = [
    topic(1, "Tarix fani nimani o'rganadi?", TEXT[1], [
        tf("\"Tarix\" so'zi \"o'tmish haqida hikoya\" degan ma'noni bildiradi.", "T", "Arabcha \"tarix\" — o'tmish, o'tgan voqealar haqida hikoya."),
        tf("Tangalar va muhrlar yozma manbalar guruhiga kiradi.", "F", "Qazishda topilgan tangalar, muhrlar, gerblar — moddiy (ashyoviy) manbalar."),
        tf("Moddiy manbalarni asosan arxeologlar topadi.", "T", "Arxeologlar qazishma o'tkazib, moddiy manbalarni topadi va yoshini aniqlaydi."),
        tf("Dunyodagi eng birinchi alifbo Qadimgi Xorazmda yaratilgan.", "N", "Matnda besh ming yil oldin \"ayrim xalqlar\" alifbo yaratgani aytiladi, qaysi biri birinchi ekani aytilmagan."),
        mcq("O'zbekiston tarixiga oid eng qadimgi yozma manba qaysi?", ["\"Avesto\"", "\"Qutadg'u bilig\"", "\"Boburnoma\"", "\"Devonu lug'otit turk\""], "Eng qadimgi yozma manba — \"Avesto\"."),
        mcq("Quyidagilardan qaysi biri moddiy manba?", ["Qadimgi uy-ro'zg'or buyumi", "Qadimgi olimning kitobi", "Arxivdagi hujjat", "Hukmdorning yozma farmoni"], "Buyumlar, qurollar, xarobalar — moddiy manbalar; kitob va hujjatlar — yozma."),
        mcq("Tarixiy manbalarni sinchiklab o'rganadigan olimlar qanday ataladi?", ["Manbashunoslar", "Geograflar", "Astronomlar", "Tilshunoslar"], "Manbalarni o'rganadigan olimlar — manbashunoslar."),
        mcq("Taxminan qachon ayrim xalqlar o'z alifbosini yarata boshlagan?", ["Besh ming yil oldin", "Ming yil oldin", "Ikki yuz yil oldin", "O'n ming yil oldin"], "Matnga ko'ra, taxminan besh ming yil avval."),
    ], terms=[
        ("Tarixiy manba", "o'tmish haqida ma'lumot beradigan buyum, yozuv yoki kitob"),
        ("Arxiv", "eski hujjatlar va yozma yodgorliklar saqlanadigan joy"),
        ("Tarixiy hujjat", "voqea haqida guvohlik beruvchi yozuv yoki surat"),
    ]),

    topic(2, "Amaliy dars: yurtingiz tarixini bilasizmi?", TEXT[2], [
        tf("Toponimika joy nomlarining kelib chiqishi va ma'nosini o'rganadi.", "T", "Toponimika — viloyat, shahar, qishloq nomlarini o'rganadigan fan."),
        tf("Amaliy darsda o'quvchi faqat o'z shahrining yoshini aniqlaydi.", "F", "Viloyat, tuman, qishloq, mahalla — hammasi; nomlar, obyektlar, mashhur kishilar ham."),
        tf("Amaliy dars topshiriqlarini o'qituvchi o'zgartira oladi.", "T", "O'qituvchi mavjud sharoitdan kelib chiqib topshiriqlarni o'zgartirishi mumkin."),
        tf("Amaliy dars natijalari baho sifatida jurnalga qo'yiladi.", "N", "Baholash haqida matnda hech narsa aytilmagan."),
        mcq("Joy nomlarini o'rganadigan fan qanday ataladi?", ["Toponimika", "Arxeologiya", "Xronologiya", "Manbashunoslik"], "Toponimika — joy nomlari haqidagi fan."),
        mcq("Amaliy darsda qaysi davrda qurilgan obyektlar alohida aniqlanadi?", ["Mustaqillik yillarida", "Qadimgi davrda", "O'rta asrlarda", "Sovet davrida"], "Topshiriq: mustaqillik yillarida nimalar bunyod etilganini aniqlash."),
        mcq("Amaliy dars oxirida o'quvchi nimani yozadi?", ["Vatan ravnaqi uchun kim bo'lmoqchi ekanini", "Sevimli ovqatini", "Do'stlari ro'yxatini", "Yozgi ta'til rejasini"], "Oxirida — kimga havas qilishi va kim bo'lmoqchiligi."),
        mcq("Amaliy darsda qaysi hududiy birlik tilga olinmaydi?", ["Qit'a", "Viloyat", "Tuman", "Mahalla"], "Viloyat, shahar, tuman, qishloq va mahalla — qit'a emas."),
    ], terms=[
        ("Toponimika", "joy nomlarining kelib chiqishi va ma'nosini o'rganadigan fan"),
    ]),

    topic(3, "Kalendarlar tarixidan", TEXT[3], [
        tf("Dastlabki kalendar Qadimgi Rimda yaratilgan.", "F", "Birinchi kalendar Qadimgi Misrda yaratilgan."),
        tf("Misrliklar yilni 30 kunlik 12 oyga bo'lib, qolgan 5 kunni bayram qilishgan.", "T", "12 × 30 = 360 kun + 5 bayram kuni."),
        tf("Grigoriy kalendari kiritilganda 10 kun tashlab yuborilgan.", "T", "1582-yil 4-oktabrdan keyin birdaniga 15-oktabr keldi."),
        tf("Yuliy Sezar kalendarni o'zgartirgani uchun senatdan mukofot olgan.", "N", "Mukofot haqida matnda hech narsa yo'q."),
        mcq("Yuliy kalendari qachon joriy etilgan?", ["Mil. avv. 46-yilda", "Milodiy 46-yilda", "1582-yilda", "Mil. avv. 776-yilda"], "Yuliy Sezar mil. avv. 46-yilda yangi kalendar kiritdi."),
        mcq("Misr kalendaridagi xato nimadan iborat edi?", ["Yil uzunligida 6 soatga adashish", "Yilni 10 oyga bo'lish", "Fevralni 30 kun qilish", "Yil boshini kuzga qo'yish"], "6 soatlik farq har 4 yilda bir kunlik xatoga aylangan."),
        mcq("Grigoriy kalendari qaysi yili joriy etilgan?", ["1582-yilda", "1482-yilda", "1682-yilda", "1782-yilda"], "Shu yili 4-oktabrdan keyin birdaniga 15-oktabr boshlangan."),
        mcq("Kalendarning o'zbekcha nomi qaysi?", ["Taqvim", "Xronologiya", "Muchal", "Era"], "Kalendar o'zbek tilida taqvim ham deyiladi."),
    ], terms=[
        ("Kalendar (taqvim)", "vaqtni kun, hafta, oy va yillarga bo'lib hisoblash tizimi"),
        ("Tengkunlik", "kunduz va tun 12 soatdan teng bo'ladigan kun"),
    ], dates=[
        ("Mil. avv. 46-yil", "Yuliy kalendari joriy etildi"),
        ("1582-yil", "Grigoriy kalendari joriy etildi"),
    ], people=[
        ("Yuliy Sezar", "Rim hukmdori, Yuliy kalendarini joriy etgan"),
    ]),

    topic(4, "Xronologiya haqida", TEXT[4], [
        tf("\"Xronologiya\" so'zi yunon tilidan olingan.", "T", "Yunoncha \"xronos\" (vaqt) va \"logos\" (fan)."),
        tf("Tarix odatda uch davrga bo'linadi: qadimgi, o'rta va yangi.", "F", "To'rt davr: Qadimgi, O'rta asrlar, Yangi va Eng yangi davr."),
        tf("Asrning bir choragi 25 yilga teng.", "T", "100 yil ÷ 4 = 25 yil."),
        tf("Xronologiya fani XIX asrda paydo bo'lgan.", "N", "Fan qachon paydo bo'lgani matnda aytilmagan."),
        mcq("Xronologiya nimani aniqlaydi?", ["Tarixiy voqealar sodir bo'lgan vaqtni", "Joy nomlarining ma'nosini", "Qadimgi buyumlar yoshini faqat qazish orqali", "Davlatlar chegarasini"], "Xronologiya — voqealar vaqtini aniqlovchi fan."),
        mcq("XXI asr qaysi yillarni o'z ichiga oladi?", ["2001–2100", "2000–2099", "2100–2199", "1901–2000"], "Asr birinchi yildan boshlanadi: XXI asr — 2001–2100."),
        mcq("XX asrning birinchi choragi qaysi yillar?", ["1901–1925", "1900–1950", "1926–1950", "1801–1825"], "Har chorak 25 yil: 1901–1925."),
        mcq("Quyidagilardan qaysi biri tarix davrlaridan biri emas?", ["Kelajak davri", "O'rta asrlar", "Yangi davr", "Eng yangi davr"], "To'rt davr: Qadimgi, O'rta asrlar, Yangi, Eng yangi."),
    ], terms=[
        ("Xronologiya", "tarixiy voqealar vaqtini aniqlovchi fan"),
        ("Asr", "100 yillik davr"),
    ]),

    topic(5, "Tarixda yil hisobi", TEXT[5], [
        tf("Milodiy yil hisobiga Iso payg'ambar tug'ilgan yil asos qilingan.", "T", "Milod — \"tug'ilish\"; asos — Iso payg'ambar tug'ilgan yil."),
        tf("Qadimgi rimliklar yilni birinchi Olimpiya o'yinlaridan hisoblagan.", "F", "Olimpiya o'yinlaridan — yunonlar; rimliklar Rim shahri asos solingan yildan hisoblagan."),
        tf("XXI asr 2001-yil 1-yanvardan boshlangan.", "T", "Asr birinchi yildan boshlanadi."),
        tf("Muchal yil hisobi Xitoyda yaratilgan.", "N", "Muchal qayerda yaratilgani matnda aytilmagan."),
        mcq("Hijriy yil hisobi qaysi voqeadan boshlanadi?", ["Payg'ambarning Makkadan Madinaga hijrati", "Iso payg'ambarning tug'ilishi", "Rim shahrining asos solinishi", "Birinchi Olimpiya o'yinlari"], "Asos — 622-yil 16-iyuldagi hijrat."),
        mcq("Hijrat qaysi yili sodir bo'lgan?", ["Milodiy 622-yil", "Milodiy 570-yil", "Mil. avv. 622-yil", "Milodiy 1258-yil"], "Milodiy 622-yil 16-iyul."),
        mcq("\"Era\" so'zi nimani anglatadi?", ["Yil hisobining boshi", "Yuz yillik davr", "Payg'ambar", "Bayram kuni"], "Era — \"boshlang'ich raqam\", yil hisobining boshi."),
        mcq("Muchal yil hisobida necha hayvon nomi bor?", ["12", "10", "7", "24"], "12 hayvon nomi bilan ataladigan 12 yillik davr."),
    ], terms=[
        ("Milod", "\"tug'ilish\"; hozirgi yil hisobining boshi"),
        ("Era", "yil hisobining boshi"),
        ("Mil. avv.", "miloddan avvalgi — Iso payg'ambar tug'ilishidan oldingi davr"),
        ("Hijriy yil hisobi", "622-yildagi hijratdan boshlanadigan yil hisobi"),
        ("Muchal", "12 hayvon nomi bilan ataladigan 12 yillik davriy yil hisobi"),
    ], dates=[
        ("622-yil 16-iyul", "Hijrat — hijriy yil hisobining boshi"),
        ("2001-yil 1-yanvar", "XXI asr boshlandi"),
    ]),

    topic(6, "Tarixni o'rganishda arxeologiyaning o'rni", TEXT[6], [
        tf("Arxeologiya o'zbekcha \"qadimshunoslik\" deb ataladi.", "T", "Arxeo — qadimgi, logos — fan."),
        tf("Toshkent Samarqanddan qadimiyroq shahar.", "F", "Samarqand — 2750 yosh, Toshkent — 2200 yosh."),
        tf("Akvalangni fransuz olimi Jak Iv Kusto yaratgan.", "T", "Akvalang suv ostida ishlashni osonlashtirdi."),
        tf("Yahyo G'ulomov Samarqanddagi Afrosiyobda qazishma o'tkazgan.", "N", "Matnda uning xizmati katta ekani aytiladi, qaysi joyda qazigani aytilmagan."),
        mcq("Arxeologiya o'tmishni nima asosida o'rganadi?", ["Moddiy yodgorliklar asosida", "Faqat kitoblar asosida", "Afsonalar asosida", "Joy nomlari asosida"], "Arxeologiya — moddiy manbalar, yodgorliklar fani."),
        mcq("Arxeologlar aniqlashicha, Samarqand necha yoshda?", ["2750", "2200", "2500", "2700"], "Samarqand — 2750 yosh."),
        mcq("Buxoro va Xiva shaharlarining yoshi qancha?", ["2500", "2750", "2200", "3000"], "Buxoro va Xiva — 2500 yosh."),
        mcq("Suvosti arxeologiyasi tarixi nimadan boshlangan?", ["Yunon baliqchilari cho'kkan kemani topganidan", "Akvalang ixtiro qilinganidan", "Misr piramidalari ochilganidan", "Toshkentdagi qazishmalardan"], "XX asr boshida yunon baliqchilari haykal ortilgan cho'kkan kemani topgan."),
    ], terms=[
        ("Arxeologiya", "o'tmishni moddiy yodgorliklar asosida o'rganadigan fan (qadimshunoslik)"),
        ("Akvalang", "suv ostida nafas olib suzish va ishlash uchun havo ballonli qurilma"),
    ], people=[
        ("Muso Saidjonov", "O'zbekistonda arxeologiya fanining rivojiga hissa qo'shgan olim"),
        ("Yahyo G'ulomov", "akademik, taniqli o'zbek arxeologi"),
        ("Jak Iv Kusto", "fransuz olimi, akvalangni yaratgan"),
    ]),

    topic(7, "Dunyo xaritasi tarixi", TEXT[7], [
        tf("Yer yuzasining birinchi xaritasini Eratosfen tuzgan.", "T", "Mil. avv. III asrda yunon olimi Eratosfen."),
        tf("Birinchi globusni Abu Rayhon Beruniy yasagan.", "F", "Birinchi globus — mil. avv. II asrda Krates; Beruniy keyinroq mukammal globus yaratgan."),
        tf("Ulug'bek rasadxonasidagi globus bugungacha saqlanib qolgan.", "F", "Ulug'bek vafotidan keyin u yo'q qilib yuborilgan."),
        tf("Martin Bexaymning globusi oltin bilan bezatilgan edi.", "N", "Globus bezagi haqida matnda gap yo'q."),
        mcq("\"Yer olmasi\" deb atalgan globusni kim yaratgan?", ["Martin Bexaym", "Krates", "Ptolemey", "Eratosfen"], "XV asr oxirida nemis geografi Martin Bexaym."),
        mcq("O'zbekistonning siyosiy-ma'muriy xaritasida nechta viloyat bor?", ["12", "14", "10", "13"], "Toshkent shahri, Qoraqalpog'iston va 12 viloyat."),
        mcq("\"Globus\" so'zi nimani anglatadi?", ["Shar", "Xarita", "Dunyo", "Yo'l"], "Lotincha \"globus\" — shar."),
        mcq("Eratosfen xaritasida qaysi hudud tasvirlanmagan?", ["Amerika", "Janubiy Yevropa", "Shimoliy Afrika", "G'arbiy Osiyo"], "Amerika o'sha paytda ma'lum emas edi."),
    ], terms=[
        ("Xarita", "Yer yuzasi yoki osmonning kichraytirilgan tasviri"),
        ("Globus", "Yer sharining kichraytirilgan sharsimon nusxasi"),
        ("Rasadxona", "osmon jismlarini kuzatadigan ilmiy muassasa"),
    ], dates=[
        ("Mil. avv. III asr", "Eratosfen birinchi xaritani tuzdi"),
        ("Mil. avv. II asr", "Krates birinchi globusni yasadi"),
        ("XV asr", "Ulug'bek rasadxonasida globus yaratildi"),
    ], people=[
        ("Eratosfen", "yunon olimi, Yer yuzasining birinchi xaritasini tuzgan"),
        ("Krates", "yunon olimi, birinchi globusni yasagan"),
        ("Martin Bexaym", "nemis geografi, \"Yer olmasi\" globusi muallifi"),
    ]),
]
