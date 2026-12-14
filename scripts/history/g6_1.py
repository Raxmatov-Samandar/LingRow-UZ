"""6-sinf «Qadimgi dunyo tarixi» — I bo'lim (1–5-§). Matn o'z so'zlarimiz bilan, sarlavhalar darslik tartibida."""
from helpers import mcq, tf, topic

CHAPTER = "I bo'lim. Eng qadimgi tuzumdan sivilizatsiya sari"

TEXT = {
    1: [
        "Yurtimizning cho'l va tog'larida, vodiylarida bugun ham qadimgi shaharlar, qal'alar va ibodatxonalarning xarobalari uchraydi. Odamlar bu joylarni allaqachon tark etgan, lekin qadimshunoslar ularni tuproq ostidan ochib, uzoq o'tmish haqida \"so'zlatadi\". Kitob o'qish, sayohat qilish va muzeylarga borish orqali biz ham tarix va madaniyat yodgorliklarini yaxshiroq bilib olamiz.",
        "## Qadimgi tarixni o'rganish",
        "Insoniyatning qadimgi tarixini bir necha soha olimlari o'rganadi. Arxeologlar qadimda odamlar yashagan manzilgohlarda qazishma o'tkazadi. Antropologlar qadimgi odamlarning suyak qoldiqlarini — skelet va bosh chanoqlarini tekshirib, ularning tashqi qiyofasini tiklaydi va ming yillar davomida bu qiyofa qanday o'zgarganini o'rganadi. Etnograflar esa qadimgi urf-odatlar, xo'jalik va madaniy an'analarni saqlab qolgan, hozir yashayotgan qabila va elatlarni o'rganadi.",
        "## Qadimgi tarix bo'yicha manbalar",
        "Qadimgi davr haqidagi eng ko'p o'rganilgan manbalar — arxeologlar topgan moddiy (ashyoviy) manbalar: mehnat qurollari, sopol idishlar, qurol-aslaha, zeb-ziynat buyumlari, ya'ni inson qo'li bilan yaratilgan barcha narsalar. Lekin ular to'liq tasavvur bera olmaydi, shuning uchun olimlar yozma manbalarga ham murojaat qiladi.",
        "O'rta Osiyo tarixiga oid eng qadimgi yozma manba — \"Avesto\" kitobi, unda yurtimizning qadimgi tarixi va madaniyati hikoya qilinadi. Yana bir muhim manba — Erondagi Behistun qoyasidagi yozuvlar: fors shohi Doro I buyrug'i bilan o'yib yozilgan bu bitiklarda bosib olingan o'lkalar qatorida O'rta Osiyoning qadimgi davlatlari ham sanaladi. Yunon tarixchilari ham muhim ma'lumot qoldirgan: mil. avv. V asrda Gerodot \"Tarix\" kitobini, mil. avv. I asr oxirida Strabon \"Geografiya\" asarini, milodiy II asrda Arrian \"Aleksandrning harbiy yurishlari\" asarini yozgan.",
        "## Eng qadimgi tuzumni davrlashtirish",
        "Barcha xalqlar tarixi ibtidoiy jamoa tuzumidan boshlangan. Dastlab odamlar kichik guruhlarga birlashgan, keyin qarindoshlardan iborat urug' jamoalariga bo'lingan. Ilk urug'lar ayol — ona atrofida birlashgan; bu bosqich ona urug'i davri — matriarxat deyiladi. Mehnat qurollari va xo'jalik takomillashgani sari yetakchilik erkakka o'tgan; bu davr ota urug'i — patriarxat deb ataladi.",
        "Eng qadimgi odamlar mehnat qurollarini toshdan yasagani uchun tarixning boshlanishi \"tosh davri\" deyiladi. U bosqichlarga bo'linadi: paleolit — qadimgi tosh davri (yunoncha \"paleos\" — qadimgi, \"litos\" — tosh), mezolit — o'rta tosh davri (\"mezos\" — o'rta), neolit — yangi tosh davri (\"neos\" — yangi) va eneolit — mis-tosh davri (lotincha \"eneus\" — mis). Paleolit o'z navbatida ilk, o'rta va so'nggi paleolitga ajratiladi.",
    ],
    2: [
        "Odamning paydo bo'lishi haqida qadimdan turli afsona va rivoyatlar mavjud. Fan esa bu masalani antropologiya va arxeologiya ma'lumotlariga tayanib o'rganadi. Tarix fanida eng qadimgi odamlar ibtidoiy odamlar deb ataladi.",
        "## Eng qadimgi odamlar",
        "Dastlabki odamlar tik yurgan, mehnat qurollarini yasab, ular yordamida tabiatdan yegulik topgan. Eng qadimgi odam suyaklari Sharqiy Afrikadan topilgan, ularning yoshi 2 million yildan oshadi. Olimlar bu odamni toshdan juda sodda qurollar yasay olgani uchun \"ishbilarmon odam\" deb atagan. Ming yillar davomida odamning qiyofasi, ko'nikmalari va miya hajmi o'zgarib borgan.",
        "Keyingi bosqichda \"tik yuruvchi odam\" paydo bo'ldi. U baquvvat bo'lgan, turli tosh qurollar yasagan va chaqmoqdan yonib ketgan o'rmondagi tabiiy olovdan foydalanishni o'rgangan. \"Tik yuruvchi odamlar\" keng hududlarga tarqalgan: ularning makon va suyaklari Afrika, Yevropa va Osiyoning ko'p joylaridan topilgan. Iliq davrlarda odamlar daryo yoki buloq yaqinidagi tepaliklarda yashagan.",
        "## Muzlik davri",
        "Ilk paleolit oxirida Buyuk muzlik davri boshlandi. Kuchayib borayotgan sovuq oldida himoyasiz odamlar issiqroq va pana joy izlab olis yerlarga ko'chdi. Bu juda og'ir sinov edi: yo'lda kasal va zaif kishilar ortda qolib ketardi, faqat baquvvatlarigina omon qolgan.",
        "## Eng qadimgi odamlarning mashg'ulotlari",
        "O'rta Osiyodagi eng qadimgi tosh qurollar Farg'ona vodiysidagi Selungur va Toshkent viloyatidagi Ko'lbuloq makonlaridan topilgan. Ular bir tomoni urib o'tkirlangan qo'pol qurollar bo'lib, arxeologiyada chopper deb ataladi. Odamlar o'tkir tosh va tayoq bilan hayvon ovlagan, yeyiladigan ildizlarni kovlab olgan — tabiat nima bersa, shuni olgan. Shuning uchun meva-ildiz terish va ovchilik o'zlashtiruvchi xo'jalik deb ataladi.",
        "Boysun tog'laridagi Teshiktosh g'ori o'rta paleolit (mil. avv. 100–40-mingyilliklar) madaniyatining jahonga mashhur yodgorligi. U yerdan tosh qurollar, tog' echkisi, kiyik, yovvoyi ot, qoplon, quyon va qushlarning suyaklari topilgan. Eng mashhur topilma — 8–9 yashar neandertal bolaning suyak qoldiqlari: bola qabrga ko'milgan, atrofiga tog' echkisi shoxlari qadab chiqilgan. Qadimgi odamlar yirtqichlarga qarshi birgalikda turish kerakligini tushunib, guruh bo'lib yurgan.",
        "## Diniy e'tiqodlarning vujudga kelishi",
        "Odamlar tun va kunning, fasllarning almashinishi, vulqon, zilzila, momaqaldiroq va yashin kabi hodisalarni tushuna olmay, ularga sig'ina boshlagan; tabiatni jonli deb bilib, ezgu va yovuz kuchlar borligiga ishongan. Shunday e'tiqodlar paydo bo'lgan: totemizm — jamoaning biror hayvon yoki o'simlik bilan qarindoshligiga ishonish; animizm — har bir narsaning joni va ruhi borligiga ishonish; fetishizm — ayrim buyumlar omad keltirishi yoki balodan saqlashiga ishonish.",
        "So'nggi paleolitga oid g'or rasmlari diniy e'tiqodlar bo'lganini isbotlaydi. Eng qadimiylari Ispaniyadagi Altamira, Fransiyadagi Lasko va Boshqirdistondagi (Rossiya) Kapova g'orlaridan topilgan. Odamlar bu rasmlar ovda yordam beradi deb ishongan, ularning oldida raqs tushib, nayza otishni mashq qilgan. Altamira rasmlarini arxeologning qizchasi tasodifan ko'rib qolgan: shiftda qizil va boshqa ranglarda ishlangan buqa, to'ng'iz va bug'ular tasvirlangan edi. Rasmlar qadimgi odamlar nimani ovlagani va qanday qurol ishlatganini bilishga yordam beradi.",
    ],
    3: [
        "## So'nggi paleolit davri",
        "So'nggi paleolitda (mil. avv. 40–12-mingyilliklar) toshga ishlov berish va qurol yasash usullari o'zgardi, odamning aqliy qobiliyati va qiyofasi ham rivojlandi. Bu davrda zamonaviy qiyofadagi kromanyon odami yashagan. O'zbekistonda so'nggi paleolit manzilgohlari Samarqand shahri hududida, Toshkent viloyatida (Ko'lbuloq) va Farg'ona vodiysida topilgan.",
        "Odamlar qarindoshlardan iborat ixcham guruhlar — urug' jamoalariga birlashdi. Bir urug' a'zolari bitta manzilgohda yashagan, bir joydagi bir necha urug' esa qabilani tashkil etgan. Boshpana qurish bu davrning muhim ixtirosi bo'ldi; kiyimlar hayvon terisidan tikilgan. So'nggi paleolit odami olov hosil qilish, munchoq, tumor va uzuk kabi taqinchoqlar, kesuvchi va arralovchi qurollar yasashni o'rgandi.",
        "## Mezolit davri",
        "Mezolit — o'rta tosh davri mil. avv. 12–7-mingyilliklarni o'z ichiga oladi. Bu davr boshida muzlik davri tugab, iqlim iliqlashdi va odamlar turmushi o'zgardi. O'rta Osiyodagi mezolit manzilgohlari: Obishir (Farg'ona vodiysi), Qo'shilish (Toshkent vohasi) va Machay (Surxondaryo viloyati). Mezolitda inson o'q-yoy yasashni o'rgandi, hayvonlarni qo'lga o'rgata boshladi, ibtidoiy dehqonchilik va chorvachilik bilan shug'ullandi: tiriklayin tutilgan qo'zichoq va uloqlar endi so'yilmay, yegulik zaxirasi sifatida saqlangan.",
        "## Itning qo'lga o'rgatilishi",
        "Ovchilar birinchi bo'lib itni qo'lga o'rgatgan. Ehtimol, ochlik yovvoyi kuchuklarni odamlar tashlagan suyaklar uchun g'orlar yoniga yetaklagan. Vaqt o'tib it odamlarga o'rganib, ularni yirtqichlardan ogohlantiradigan va ovni osonlashtiradigan doimiy hamrohga aylangan.",
        "## Dehqonchilik va chorvachilikning rivojlanishi",
        "Neolit — yangi tosh davrida inson Qadimgi Sharqning turli hududlarida ishlab chiqaruvchi xo'jalikka — dehqonchilik va chorvachilikka o'ta boshladi. Termachilik, ovchilik va baliqchilik o'zlashtiruvchi xo'jalik bo'lsa, dehqonchilik va chorvachilik ishlab chiqaruvchi xo'jalikdir. O'rta Osiyoda neolit mil. avv. 6–4-mingyilliklarga to'g'ri keladi; arxeologlar uning boshlanishini sopol idish yasash kashf etilishi bilan belgilaydi.",
        "Mezolit va neolitda odam toshdan mayda qurollar — mikrolitlar yasagan, toshni silliqlash va teshik parmalashni o'rgangan. Neolitning muhim kashfiyotlari — kulolchilik (loydan idish yasab, olovda pishirish) va to'quvchilik (tola va jundan kiyim tayyorlash). Neolit odami doimiy turarjoylar qurib, o'troq turmushga o'tdi.",
    ],
    4: [
        "Neolit oxirida odamlar misdan foydalanish va undan mehnat qurollari yasashni o'rgandi. Bu o'sha davrning eng buyuk kashfiyotlaridan biri edi.",
        "## Metall davrining asosiy xususiyatlari",
        "Mis qurollar tosh qurollar bilan birga ishlatilgan davr eneolit — mis-tosh asri deyiladi; u mil. avv. 4–3-mingyilliklarning o'rtalariga to'g'ri keladi. Mil. avv. 4-mingyillikda Qadimgi Sharqda ilk shaharlar va davlatlar paydo bo'la boshladi. O'rta Osiyo janubida sun'iy sug'orishga asoslangan dehqonchilik vujudga keldi, xom g'ishtdan ko'p xonali uylar qurildi, idishlar kulolchilik o'choqlarida pishirilib, hayvon, qush va o'simlik naqshlari bilan bezatildi.",
        "Keyin odamlar misni qalay, qo'rg'oshin yoki rux bilan qo'shib eritib, bronza olishni o'rgandi. Bronza misdan ancha qattiq bo'lgani uchun mil. avv. 3-mingyillik o'rtalaridan mehnat qurollari, qurol-yarog' va zeb-ziynat uchun asosiy xomashyoga aylandi. Bronza qurollar bilan yerni yaxshiroq ishlash va ekin maydonini kengaytirish mumkin bo'ldi, natijada ortiqcha mahsulot paydo bo'ldi. Bronza davrida kulolchilik charxi va g'ildirak kashf etilib, ilk aravalar yuzaga keldi.",
        "## Patriarxatning boshlanishi",
        "Omoch bilan yer haydash, dehqonchilik, chorvachilik va hunarmandchilik rivojlangach, urug'ni mahsulot bilan ta'minlash erkaklar qo'liga o'tdi, uy yumushlari ayollar zimmasida qoldi. Qarindoshlik erkak nomi bilan belgilanadigan bo'ldi — patriarxat davri boshlandi. Oila ota tomonidan yaqin qarindoshlarning bir necha avlodidan tashkil topgan.",
        "## Bronza davri dehqonlarining manzilgohlari",
        "Bronza davri manzilgohlaridan biri Zarafshon havzasidagi Zamonbobo ko'li yaqinida (Buxoro viloyati, Qorako'l tumani) topilgan, Xorazm vohasida ham shunday manzilgohlar o'rganilgan. Surxondaryodagi Sopollitepa (Muzrabot tumani, mil. avv. 3-mingyillik oxiri – 2-mingyillik) qadimgi dehqonlar manzilgohidir. Bronza davrida O'rta Osiyo janubida dehqonchilik va hunarmandchilik asosida ilk shaharlar va davlatlar vujudga kelgan.",
        "Taxminan 4 ming yil oldin hozirgi Sherobod yaqinida Jarqo'ton (\"jarlik ustidagi qo'ton\") manzilgohi qurilgan. U shahar ko'rinishidagi qal'a bo'lib, ichida va atrofida hunarmand va dehqonlarning uylari joylashgan; qal'a ichidan jamoa sardorining saroyi, shuningdek, olov va suvga sig'inish bilan bog'liq ibodatxona qoldiqlari topilgan. Bronza davrida yurtimiz aholisi bilan Qadimgi Sharq elatlari o'rtasida keng madaniy aloqalar boshlangan, daryo vohalari bo'ylab savdo yo'llari o'tgan.",
        "## Bronza davriga sayohat",
        "Sopollitepa mudofaa devori bilan o'ralgan va unga yagona, mustahkam qo'riqlanadigan darvozadan kirilgan. Manzilgoh sakkizta mavzega bo'lingan, barcha ko'chalar markaziy maydonga olib borgan. Maydonda kulollar charxda yasalgan ko'za va xumchalarni, zargarlar bronza va nodir toshdan sirg'a, munchoq, tumor va ko'zgularni sotgan; dehqon va chorvadorlar bug'doy, arpa, teri va charm buyumlar olib chiqqan. Bronza davri aholisi hunarmandchilik, to'quvchilik, kulolchilik, zargarlik va binokorlikda katta yutuqlarga erishgan, lekin hayoti og'ir mehnat bilan o'tgan.",
    ],
    5: [
        "## Temirdan foydalanish",
        "Mis va bronzadan keyin, oradan ko'p asrlar o'tib, odamlar temirdan qurol yasashni o'rgandi. Bu oson bo'lmagan: temir misdan ancha yuqori haroratda — 1500 °C da eriydi, lekin mis va bronzadan qattiqroq. Sof temir tabiatda kam uchragani uchun undan dastlab bezaklar yasalgan; shunday bezaklar Misr fir'avni Tutanxamon maqbarasidan topilgan. Temirdan birinchi bo'lib Kichik Osiyodagi xettlar mil. avv. XIV–XIII asrlarda foydalana boshlagan.",
        "Temir qurollar avvalo dehqonchilikni rivojlantirdi: temir uchli omoch va boltalar paydo bo'lib, katta maydonlarda ekin ekish imkonini berdi. O'rta Osiyodan topilgan eng qadimgi temir mehnat qurollari mil. avv. IX–VIII asrlarga tegishli. Temir buyumlar asta-sekin ommalashgan.",
        "## Ijtimoiy tuzum",
        "Temir qurollar mehnat samaradorligini oshirib, ishlab chiqarishning yanada ilg'or usuliga o'tishga sharoit yaratdi. Temir asri boshida O'rta Osiyo aholisi turli guruhlarga bo'lingan: kohinlar, jangchilar, chorvadorlar, dehqonlar va hunarmandlar. \"Avesto\"dan bilamizki, jamiyatning asosi katta patriarxal oila bo'lgan. Bir necha shunday oila hududiy qo'shnichilik jamoasini tashkil etgan. Katta oila a'zolari alohida turarjoyda yashab, xo'jalik ishlarini birga bajargan, mehnat qurollari, mahsulot zaxirasi va chorva podalariga birgalikda egalik qilgan.",
        "Shu davrdan qolgan topilmalar orasida mil. avv. IX–VIII asrlarga oid tosh gurzi va Surxondaryo vohasidan topilgan, mil. avv. X–IX asrlarga oid kohin boshi tasvirlangan tosh haykalcha bor.",
    ],
}

TOPICS = [
    topic(1, "Qadimgi tarix ildizlari", TEXT[1], [
        tf("Antropologlar qadimgi odamlarning suyak qoldiqlarini o'rganib, tashqi qiyofasini tiklaydi.", "T", "Antropologlar skelet va bosh chanoqlarini tekshirib, odam qiyofasini tiklaydi."),
        tf("O'rta Osiyo tarixiga oid eng qadimgi yozma manba — Behistun yozuvlari.", "F", "Eng qadimgi yozma manba — \"Avesto\". Behistun yozuvlari — yana bir qimmatli manba."),
        tf("Matriarxat davrida urug' jamoasi ona atrofida birlashgan.", "T", "Ona urug'i davri — matriarxat."),
        tf("Gerodot \"Tarix\" kitobini Misr fir'avni buyrug'i bilan yozgan.", "N", "Gerodot sayohat qilib kitob yozgani aytiladi, kimning buyrug'i bilan yozgani haqida gap yo'q."),
        mcq("Behistun qoyasidagi bitiklar kimning buyrug'i bilan yozilgan?", ["Doro I", "Kir II", "Aleksandr Makedonskiy", "Xammurapi"], "Fors shohi Doro I buyrug'i bilan."),
        mcq("\"Neolit\" so'zi qanday ma'noni bildiradi?", ["Yangi tosh davri", "Qadimgi tosh davri", "O'rta tosh davri", "Mis-tosh davri"], "Yunoncha \"neos\" — yangi, \"litos\" — tosh."),
        mcq("Hozir yashayotgan qabilalarning urf-odatlarini o'rganib, qadimgi turmushni tiklaydigan olimlar kim?", ["Etnograflar", "Arxeologlar", "Antropologlar", "Astronomlar"], "Etnograflar qadimgi an'analarni saqlagan elatlarni o'rganadi."),
        mcq("\"Geografiya\" asarini yozgan yunon olimi kim?", ["Strabon", "Gerodot", "Arrian", "Gomer"], "Strabon mil. avv. I asr oxirida \"Geografiya\"ni yozgan."),
    ], terms=[
        ("Arxeolog", "qadimgi manzilgohlarda qazishma o'tkazadigan olim"),
        ("Antropolog", "odam suyak qoldiqlari asosida uning qiyofasini o'rganadigan olim"),
        ("Etnograf", "xalqlarning urf-odati va turmushini o'rganadigan olim"),
        ("Matriarxat", "ona urug'i davri"),
        ("Patriarxat", "ota urug'i davri"),
        ("Paleolit", "qadimgi tosh davri"),
    ], people=[
        ("Gerodot", "yunon tarixchisi, mil. avv. V asrda \"Tarix\" kitobini yozgan"),
        ("Strabon", "yunon tarixchisi va geografi, \"Geografiya\" muallifi"),
        ("Arrian", "yunon tarixchisi, \"Aleksandrning harbiy yurishlari\" muallifi"),
        ("Doro I", "fors shohi, Behistun yozuvlarini o'ydirgan"),
    ]),

    topic(2, "Eng qadimgi odamlarning rivojlanish bosqichlari", TEXT[2], [
        tf("Eng qadimgi odam suyaklari Sharqiy Afrikadan topilgan.", "T", "Ularning yoshi 2 million yildan oshadi."),
        tf("\"Tik yuruvchi odam\" olovni ishqalash orqali o'zi hosil qilgan.", "F", "U chaqmoqdan yonib ketgan o'rmondagi tabiiy olovdan foydalangan."),
        tf("Teshiktosh g'oridan 8–9 yashar neandertal bolaning suyaklari topilgan.", "T", "Bu g'orning eng mashhur topilmasi."),
        tf("Kapova g'oridagi rasmlarni maktab o'quvchilari kashf etgan.", "N", "Matnda faqat Altamira rasmlarini arxeologning qizchasi topgani aytiladi."),
        mcq("Teshiktosh g'ori qayerda joylashgan?", ["Boysun tog'larida", "Farg'ona vodiysida", "Toshkent viloyatida", "Xorazm vohasida"], "Teshiktosh — Boysun tog'larida."),
        mcq("Bir tomoni urib o'tkirlangan qo'pol tosh qurollar qanday ataladi?", ["Chopper", "Mikrolit", "Omoch", "Paykon"], "Arxeologiyada ular chopper deyiladi."),
        mcq("Har bir narsaning joni va ruhi borligiga ishonish qanday ataladi?", ["Animizm", "Totemizm", "Fetishizm", "Patriarxat"], "Animizm — narsalarda jon va ruh borligiga ishonch."),
        mcq("Qaysi g'or rasmlari Ispaniyada joylashgan?", ["Altamira", "Lasko", "Kapova", "Teshiktosh"], "Altamira — Ispaniyada, Lasko — Fransiyada, Kapova — Boshqirdistonda."),
    ], terms=[
        ("O'zlashtiruvchi xo'jalik", "terimchilik va ovchilik — tabiatdagi tayyor narsani olish"),
        ("Chopper", "bir tomoni o'tkirlangan qo'pol tosh qurol"),
        ("Totemizm", "jamoaning biror hayvon yoki o'simlik bilan qarindoshligiga ishonish"),
        ("Animizm", "har bir narsaning joni va ruhi borligiga ishonish"),
        ("Fetishizm", "buyumlar omad keltirishi yoki balodan saqlashiga ishonish"),
    ], dates=[
        ("2 million yildan oldin", "eng qadimgi odam (\"ishbilarmon odam\") yashagan"),
        ("Mil. avv. 100–40-mingyilliklar", "o'rta paleolit, Teshiktosh madaniyati"),
    ]),

    topic(3, "Urug'chilik jamiyati", TEXT[3], [
        tf("So'nggi paleolitda zamonaviy qiyofadagi kromanyon odami yashagan.", "T", "Kromanyon odami so'nggi paleolitda yashagan."),
        tf("Mezolit davrida muzlik davri boshlangan.", "F", "Mezolit boshida muzlik davri tugagan, iqlim iliqlashgan."),
        tf("Bir joyda yashagan bir necha urug' qabilani tashkil etgan.", "T", "Urug'lar birlashib qabila bo'lgan."),
        tf("It birinchi marta Machay g'orida qo'lga o'rgatilgan.", "N", "Matnda itni ovchilar qo'lga o'rgatgani aytiladi, joyi ko'rsatilmagan."),
        mcq("Mezolit davri qaysi vaqtni o'z ichiga oladi?", ["Mil. avv. 12–7-mingyilliklar", "Mil. avv. 40–12-mingyilliklar", "Mil. avv. 6–4-mingyilliklar", "Mil. avv. 4–3-mingyilliklar"], "Mezolit — mil. avv. 12–7-mingyilliklar."),
        mcq("Arxeologlar neolit boshlanishini qaysi kashfiyot bilan belgilaydi?", ["Sopol idish yasash", "O'q-yoy", "Misdan qurol yasash", "G'ildirak"], "Neolit boshi sopol idish yasash bilan belgilanadi."),
        mcq("Quyidagilardan qaysi biri ishlab chiqaruvchi xo'jalik?", ["Dehqonchilik", "Termachilik", "Ovchilik", "Baliqchilik"], "Dehqonchilik va chorvachilik — ishlab chiqaruvchi xo'jalik."),
        mcq("Machay mezolit manzilgohi qayerda?", ["Surxondaryo viloyatida", "Farg'ona vodiysida", "Toshkent vohasida", "Buxoro viloyatida"], "Obishir — Farg'onada, Qo'shilish — Toshkent vohasida, Machay — Surxondaryoda."),
    ], terms=[
        ("Urug'", "qarindoshlardan iborat jamoa"),
        ("Qabila", "bir joyda yashagan bir necha urug' birlashmasi"),
        ("Mikrolit", "toshdan yasalgan mayda qurol"),
        ("Ishlab chiqaruvchi xo'jalik", "dehqonchilik va chorvachilik"),
    ], dates=[
        ("Mil. avv. 40–12-mingyilliklar", "so'nggi paleolit"),
        ("Mil. avv. 12–7-mingyilliklar", "mezolit"),
        ("Mil. avv. 6–4-mingyilliklar", "O'rta Osiyoda neolit"),
    ]),

    topic(4, "Eneolit va bronza davri", TEXT[4], [
        tf("Eneolit — mis qurollar tosh qurollar bilan birga ishlatilgan davr.", "T", "Eneolit — mis-tosh asri."),
        tf("Bronza misga temir qo'shib olinadi.", "F", "Bronza misga qalay, qo'rg'oshin yoki rux qo'shib olinadi."),
        tf("Bronza davrida kulolchilik charxi va g'ildirak kashf etilgan.", "T", "G'ildirak bilan ilk aravalar paydo bo'ldi."),
        tf("Sopollitepa aholisi temirdan qurol yasagan.", "N", "Matnda Sopollitepada bronza buyumlar tilga olinadi, temir haqida gap yo'q."),
        mcq("Jarqo'ton qaysi hozirgi shahar yaqinida joylashgan?", ["Sherobod", "Termiz", "Qarshi", "Buxoro"], "Jarqo'ton — Sherobod yaqinida, Surxondaryoda."),
        mcq("Sopollitepa necha mavzega bo'lingan?", ["Sakkizta", "To'rtta", "O'nta", "Ikkita"], "Manzilgoh sakkizta mavzedan iborat bo'lgan."),
        mcq("Zamonbobo manzilgohi qaysi viloyatda?", ["Buxoro", "Xorazm", "Surxondaryo", "Samarqand"], "Zamonbobo ko'li — Buxoro viloyati, Qorako'l tumani."),
        mcq("Patriarxat davrida qarindoshlik nima bilan belgilangan?", ["Erkak nomi bilan", "Ona nomi bilan", "Qishloq nomi bilan", "Kasb nomi bilan"], "Qarindoshlik erkak nomi bilan belgilanadigan bo'ldi."),
    ], terms=[
        ("Eneolit", "mis-tosh asri"),
        ("Bronza", "mis bilan qalay (yoki qo'rg'oshin, rux) qotishmasi"),
        ("Jarqo'ton", "\"jarlik ustidagi qo'ton\", Sherobod yaqinidagi bronza davri qal'asi"),
    ], dates=[
        ("Mil. avv. 4-mingyillik", "Qadimgi Sharqda ilk shahar va davlatlar"),
        ("Mil. avv. 3-mingyillik o'rtasi", "bronza asosiy xomashyoga aylandi"),
        ("Taxminan 4 ming yil oldin", "Jarqo'ton qurildi"),
    ]),

    topic(5, "O'rta Osiyo temir asriga o'tish davrida", TEXT[5], [
        tf("Temir misdan ancha yuqori haroratda eriydi.", "T", "Temir taxminan 1500 °C da eriydi."),
        tf("Temirdan birinchi bo'lib misrliklar foydalangan.", "F", "Birinchi bo'lib Kichik Osiyodagi xettlar mil. avv. XIV–XIII asrlarda foydalangan."),
        tf("Temir asri boshida jamiyat asosini katta patriarxal oila tashkil etgan.", "T", "Bu \"Avesto\"dan ma'lum."),
        tf("O'rta Osiyoda temir qurollarni xettlardan kelgan ustalar yasagan.", "N", "Bunday ma'lumot matnda yo'q."),
        mcq("O'rta Osiyodagi eng qadimgi temir mehnat qurollari qaysi davrga tegishli?", ["Mil. avv. IX–VIII asrlar", "Mil. avv. XIV–XIII asrlar", "Mil. avv. 3-mingyillik", "Milodiy I asr"], "O'rta Osiyoda — mil. avv. IX–VIII asrlar."),
        mcq("Dastlab sof temirdan nima yasalgan?", ["Bezaklar", "Omochlar", "Qilichlar", "Aravalar"], "Sof temir kam bo'lgani uchun avval bezaklar yasalgan."),
        mcq("Temir bezaklar qaysi fir'avn maqbarasidan topilgan?", ["Tutanxamon", "Xeops", "Ramzes II", "Exnaton"], "Tutanxamon maqbarasidan."),
        mcq("Temir asri boshida O'rta Osiyo aholisi qaysi guruhlarga bo'linmagan?", ["Senatorlar", "Kohinlar", "Jangchilar", "Hunarmandlar"], "Kohinlar, jangchilar, chorvadorlar, dehqonlar va hunarmandlar; senator — Rim tushunchasi."),
    ], terms=[
        ("Kohin", "diniy marosimlarni boshqaruvchi ruhoniy"),
        ("Qo'shnichilik jamoasi", "bir hududda yashovchi bir necha katta oila birlashmasi"),
    ], dates=[
        ("Mil. avv. XIV–XIII asrlar", "xettlar temirdan foydalana boshladi"),
        ("Mil. avv. IX–VIII asrlar", "O'rta Osiyodagi ilk temir mehnat qurollari"),
    ]),
]
