"""5-sinf «Tarixdan hikoyalar» — I bob (1–7-mavzular). Matn o'z so'zlarimiz bilan."""
from helpers import mcq, tf, topic

CHAPTER = "I bob. Tarix — o'tmish guvohi va bugungi kun uchun ibrat maktabi"

TOPICS = [
    topic(1, "Tarix fani nimani o'rganadi?", [
        "\"Tarix\" so'zi arab tilidan kirgan bo'lib, \"o'tmish\", \"o'tgan voqealar haqidagi hikoya\" degan ma'noni beradi. Tarix fani odamlarning eng qadimgi zamonlardan bugungi kungacha bosib o'tgan yo'lini o'rganadi: ular qanday yashagan, nima bilan shug'ullangan va qanday voqealar sodir bo'lgan.",
        "## Tarixiy manbalar",
        "Tarixchilar o'z xulosalarini taxmin asosida emas, tarixiy manbalar asosida chiqaradi. Inson qo'li bilan yaratilgan har qanday buyum, yozib qoldirilgan har qanday ma'lumot va kitob tarixiy manba bo'la oladi. Manbalarni sinchiklab o'rganadigan olimlar manbashunoslar deb ataladi. Manbalar ikki katta guruhga bo'linadi: moddiy (ashyoviy) va yozma manbalar.",
        "## Moddiy manbalar",
        "Moddiy manbalarga qadimgi odamlarning suyak qoldiqlari, turar joylari, qal'a va shaharlar xarobalari, uy-ro'zg'or buyumlari, zeb-ziynatlar, mehnat qurollari, shuningdek qazish paytida topilgan tangalar, muhrlar va gerblar kiradi. Bunday manbalarni arxeologlar qidirib topadi: ular odamlar yashagan deb taxmin qilingan joylarda qazishma o'tkazadi va topilmaning qachon yaratilganini aniqlaydi.",
        "## Yozma manbalar",
        "Yozma manbalar tarixiy manbalarning eng muhim turi hisoblanadi. Taxminan besh ming yil oldin ayrim xalqlar o'z alifbosini yaratib, voqealarni qoyatosh va qattiq buyumlarga yoza boshlagan. Keyinchalik hayvon terisi, daraxt po'stlog'i va qog'ozga yozishgan, hujjatlarni arxivlarda saqlashgan. O'zbekiston tarixiga oid eng qadimgi yozma manba — \"Avesto\" kitobi. Qadimgi Xorazm, So'g'd, Baqtriya yozuvlari va turkiy bitiklar, shuningdek Eron hukmdorlarining bitiklari, yunon, rim va xitoy olimlarining asarlari ham Vatanimiz tarixi haqida qimmatli ma'lumot beradi.",
    ], [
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

    topic(2, "Amaliy dars: yurtingiz tarixini bilasizmi?", [
        "Tarixni faqat kitobdan emas, o'zimiz yashayotgan joydan ham o'rganish mumkin. Bunda toponimika yordam beradi — u viloyat, shahar, tuman va qishloq nomlari qanday paydo bo'lgani va nimani anglatishini o'rganadigan fan.",
        "## Amaliy darsda nima qilinadi",
        "O'quvchi o'z viloyati, shahri, tumani, qishlog'i va mahallasi qachon tashkil topganini aniqlaydi; ularning nomi qanday ma'noga ega ekanini yozadi; hududda qanday korxona, maktab, shifoxona va boshqa obyektlar borligini qayd etadi; mustaqillik yillarida nimalar qurilganini aniqlaydi.",
        "Shuningdek, shu hududdan chiqqan mashhur insonlar — O'zbekiston qahramonlari, olimlar, yozuvchilar, shoirlar, deputatlar haqida ma'lumot to'planadi. Oxirida o'quvchi kimga havas qilishini va Vatan ravnaqi uchun kim bo'lishni xohlashini yozadi. O'qituvchi sharoitga qarab topshiriqlarni o'zgartirishi mumkin.",
        "## Nega bu muhim?",
        "Katta tarix kichik joylardan boshlanadi. O'z mahallasi va qishlog'ining o'tmishini bilgan o'quvchi Vatan tarixini ham yaxshiroq tushunadi: qaysi voqealar uning yurtiga ta'sir qilganini, qaysi insonlar shu yerdan chiqib el-yurtga xizmat qilganini ko'radi. Bunday ma'lumotlarni keksalar bilan suhbat, mahalla idorasi va o'lkashunoslik muzeylari orqali to'plash mumkin.",
    ], [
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

    topic(3, "Kalendarlar tarixidan", [
        "\"Kalendar\" lotincha so'z bo'lib, \"har oyning birinchi kuni\" degan ma'noni bildiradi. Kalendar — vaqtni kun, hafta, oy va yillarga bo'lib hisoblash tizimi. O'zbek tilida uni \"taqvim\" ham deyishadi.",
        "## Birinchi kalendar — Misrda",
        "Ilk kalendar Qadimgi Misrda paydo bo'lgan. Misrliklarning hayoti Nil daryosiga bog'liq edi: toshqin kelishidan oldin kanallarni tozalab, to'g'onlarni tuzatib qo'yish kerak edi, aks holda suv ekinlarni yuvib ketardi. Kuzatishlar bir toshqindan keyingisigacha 365 kun o'tishini ko'rsatdi. Misrliklar yilni 30 kunlik 12 oyga bo'lishdi, ortib qolgan 5 kunni esa yil oxiriga bayram kunlari qilib qo'shishdi. Ammo ular yil uzunligida 6 soatga adashgan edi — bu har 4 yilda bir kunlik xatoga aylanardi.",
        "## Yuliy kalendari",
        "Rim hukmdori Yuliy Sezar miloddan avvalgi 46-yilda yangi kalendar joriy qildi va yil boshini 1-yanvarga ko'chirdi. To'planib qoladigan bir kunni hisobga olish uchun fevral har 4 yilda bir marta 29 kun bo'ladigan bo'ldi, o'sha yil 366 kun keldi. Biroq bu kalendar ham har 400 yilda 3 kunga orqada qolardi.",
        "## Grigoriy kalendari",
        "1582-yilga kelib bahorgi tengkunlik 21-mart o'rniga 11-martga tushib qolish xavfi paydo bo'ldi. Shu yili yangi kalendar kiritildi: 4-oktabrdan keyin birdaniga 15-oktabr boshlandi, ya'ni 10 kun tashlab yuborildi. Xato qaytmasligi uchun har 400 yilda fevral 100 marta emas, 97 marta 29 kun bo'ladigan qilindi. Kalendar cherkov rahbari Grigoriy boshchiligida tuzilgani uchun \"Grigoriy kalendari\" deb ataladi. Bugun O'zbekiston va dunyoning ko'p davlatlari shu kalendardan foydalanadi.",
    ], [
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

    topic(4, "Xronologiya haqida", [
        "Tarixni o'rganganda voqealar qachon va qanday sharoitda sodir bo'lganini bilish juda muhim. Har bir voqeaning sababi va natijasi bor, ular yillar davomida ketma-ket bog'lanib boradi. Sanalarni bilmay turib tarixni to'g'ri tushunib bo'lmaydi.",
        "## Xronologiya nima?",
        "\"Xronologiya\" yunoncha \"xronos\" — vaqt va \"logos\" — fan so'zlaridan tuzilgan. Bu tarixiy voqealar sodir bo'lgan vaqtni aniqlaydigan fan. Olimlar manbalarga tayanib voqea qachon bo'lganini belgilaydi va voqealarni vaqt tartibida ro'yxatga oladi.",
        "## Tarix davrlari",
        "O'tmish odatda to'rt katta davrga bo'lib o'rganiladi: Qadimgi davr, O'rta asrlar, Yangi davr va Eng yangi davr. Vaqt o'tgan sari tarixiy voqealar ko'payib boradi: insoniyat yangi kashfiyot va ixtirolar qiladi, tarix ularni o'z sahifalariga yozib boradi.",
        "## Asr va choraklar",
        "Bir asr 100 yilga teng. Masalan, I asr 1–100-yillarni, XXI asr esa 2001–2100-yillarni o'z ichiga oladi. Asrni to'rt chorakka bo'lib hisoblash ham mumkin: har bir chorak 25 yil. Masalan, XX asrning birinchi choragi — 1901–1925-yillar.",
    ], [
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

    topic(5, "Tarixda yil hisobi", [
        "Bugun O'zbekiston va dunyoning ko'p davlatlari milodiy yil hisobidan foydalanadi. Uning boshlanishi uchun Iso payg'ambar tug'ilgan yil asos qilib olingan. \"Milod\" arabcha \"tug'ilish\" degani. Kitoblarda \"milod\" o'rniga \"era\" so'zi ham ishlatiladi — u \"yil hisobining boshi\" degan ma'noni beradi. Milodiy yil 1-yanvardan boshlanadi.",
        "## Miloddan avvalgi davr",
        "Iso payg'ambar tug'ilishidan oldingi voqealar \"miloddan avvalgi\" (qisqacha: mil. avv.) deb yoziladi. Masalan: \"Mil. avv. IV–III asrlarda lotin alifbosi yaratilgan\". Milodgacha xalqlar yilni turlicha hisoblagan: ba'zilar hosil yig'ishtirilgan kundan, qadimgi yunonlar birinchi Olimpiya o'yinlari o'tkazilgan yildan, rimliklar esa Rim shahri asos solingan yildan boshlab hisoblagan.",
        "## Asrlar Rim raqamida",
        "Tarixda asrlar Rim raqamlarida yoziladi: I, II, III, IV, V ... XX, XXI. Biz yashayotgan XXI asr 2001-yil 1-yanvardan boshlangan.",
        "## Hijriy va boshqa yil hisoblari",
        "Hijriy yil hisobi Arabistonda yaratilgan. Unga Muhammad (s.a.v.) 622-yil 16-iyulda Makkadan Madinaga hijrat qilgan (ko'chib o'tgan) kun asos qilib olingan. O'zbekistonda hijriy hisobdan diniy bayramlar kunlarini belgilashda foydalaniladi. Ajdodlarimiz so'g'diy, xorazmiy, muchal va hijriy yil hisoblarini ham qo'llagan. Muchal — 12 hayvon nomi bilan ataladigan 12 yillik davriy hisob bo'lib, taxminan 2300 yil oldin qo'llanila boshlagan.",
    ], [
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

    topic(6, "Tarixni o'rganishda arxeologiyaning o'rni", [
        "Arxeologiya o'tmishni moddiy yodgorliklar orqali o'rganadigan fan. Bu so'z \"arxeo\" — qadimgi va \"logos\" — fan so'zlaridan tuzilgan, o'zbekcha \"qadimshunoslik\" deyiladi. Bu fan bilan shug'ullanadigan olimlar arxeologlar (qadimshunoslar) deb ataladi.",
        "## Arxeologlar qanday ishlaydi?",
        "Tarixda hech narsa izsiz yo'qolmaydi — shu izni topish arxeologlarning vazifasi. Ular mehnat qurollari, uy-ro'zg'or buyumlari, qurol-yarog', zeb-ziynat, uy-joy, ustaxona va sug'orish inshootlari qoldiqlarini o'rganadi. Avval qazish joyi belgilanadi, so'ng qazishma o'tkaziladi va topilmaning yoshi aniqlanadi. Arxeologik yodgorliklar ayniqsa yozuv paydo bo'lishidan oldingi davrni o'rganishda juda muhim.",
        "## O'zbekiston shaharlarining yoshi",
        "Arxeologik tadqiqotlar natijasida Samarqandning 2750, Qarshi va Shahrisabzning 2700, Buxoro va Xivaning 2500, Toshkentning esa 2200 yoshda ekani aniqlangan. O'zbekistonda arxeologiya fanining rivojida Muso Saidjonov va akademik Yahyo G'ulomovning xizmati katta bo'lgan.",
        "## Suvosti arxeologiyasi",
        "Suvosti arxeologiyasi — dengiz yoki daryo ostida qolib ketgan yodgorliklarni o'rganadigan soha. Uning tarixi XX asr boshida yunon baliqchilari haykal ortilgan cho'kib ketgan kemani topganidan boshlangan. Fransuz olimi Jak Iv Kusto yaratgan akvalang suv ostida ishlashni ancha osonlashtirdi.",
    ], [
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

    topic(7, "Dunyo xaritasi tarixi", [
        "Tarix va geografiyani xaritasiz o'rganish juda qiyin. Xarita — Yer yuzasi yoki osmonning qog'ozga kichraytirib tushirilgan tasviri. Savdoning o'sishi, harbiy yurishlar va uzoq sayohatlar xaritalar yaratilishiga sabab bo'ldi.",
        "## Dastlabki xaritalar",
        "Miloddan avvalgi III asrda yunon olimi Eratosfen birinchi bo'lib Yer yuzasining xaritasini tuzdi. Unda Janubiy Yevropa, Shimoliy Afrika va G'arbiy Osiyo tasvirlangan edi. Yunon olimi Ptolemey, bobolarimiz Muhammad al-Xorazmiy, Abu Rayhon Beruniy va Mahmud Koshg'ariy ham o'z davri uchun muhim xaritalar yaratgan.",
        "## Globus",
        "Globus — Yer sharining kichraytirilgan sharsimon nusxasi; lotincha \"shar\" degani. Birinchi globusni mil. avv. II asrda yunon olimi Krates yasagan. Abu Rayhon Beruniy o'z davri uchun ancha mukammal globus yaratgan. XV asrda Samarqandda, Mirzo Ulug'bek rasadxonasida yanada mukammal globus yasalgan, ammo Ulug'bek vafotidan keyin u yo'q qilib yuborilgan. XV asr oxirida nemis geografi Martin Bexaym \"Yer olmasi\" deb atalgan globusni yaratdi — unda Amerika kashf etilishidan oldingi dunyo tasvirlangan.",
        "## Zamonaviy xaritalar",
        "Tarix darslarida asosan dunyo siyosiy xaritasi, mavzuli xaritalar va O'zbekistonning siyosiy-ma'muriy xaritasi ishlatiladi. Siyosiy xaritada davlatlar, ularning chegaralari va poytaxtlari ko'rsatiladi. O'zbekistonning siyosiy-ma'muriy xaritasida Toshkent shahri, Qoraqalpog'iston Respublikasi va 12 viloyat hamda ularning markazlari aks etgan.",
    ], [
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
