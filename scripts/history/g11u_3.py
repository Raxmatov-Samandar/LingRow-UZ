"""11-sinf «O'zbekiston tarixi» (2025, A. Zamonov, O. Abdimo'minov, I. Bobojonov) — 10–13-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- 13-mavzu sarlavhasi darslik ichida xato bosilgan (12-mavzu nomi takrorlangan), mundarijadagi nom olindi.
"""
from helpers import mcq, tf, topic

CHAPTER = "3-bob. Ta'lim va ilm-fan"

TEXT = {
    10: [
        "## Ta'limning huquqiy asosi",
        "Mustaqil O'zbekistonning birinchi \"Ta'lim to'g'risida\"gi qonuni 1992-yil 2-iyulda qabul qilindi. 1997-yilda uning yangi tahriri va Kadrlar tayyorlash milliy dasturi tasdiqlandi. Maqsad ta'limni yangi jamiyat ehtiyojiga moslashtirish edi.",
        "## Bog'chalar",
        "Uzoq vaqt bog'chalarda o'rin yetishmadi. 2017-yildan davlat bog'chalari bilan birga xususiy va oilaviy bog'chalar ko'paydi. 2024-yilda bolalarning 76 foizi bog'chaga qamrab olindi. 2023-yilda Maktabgacha va maktab ta'limi vazirligi tuzildi.",
        "## Maktab",
        "1997-yilgi dastur asosida 9+3 tizimi joriy qilindi: to'qqiz yil maktab, keyin uch yil litsey yoki kollej. Kollej bitiruvchilarining ko'pi ish topa olmadi. Shu sababli 2017-yilda to'liq 11 yillik maktab ta'limiga qaytildi.",
        "## Yangi maktablar",
        "2019-yilda dastlabki Prezident maktablari ochildi, keyin ular barcha hududlarda paydo bo'ldi. Ulug'bek va Xorazmiy nomidagi maktablarda aniq fanlar chuqur o'qitiladi. Erkin Vohidov, Muhammad Yusuf va boshqa ijodkorlar nomidagi ijod maktablari adabiyotga qiziqqan bolalarni tarbiyalaydi. Xususiy maktablar ham ko'paydi.",
        "## Oliy ta'lim",
        "1992-yilda oltita oliygohda test sinovi tajriba qilindi. 1994-yilda Davlat test markazi tuzildi. 2016-yilda 77 ta oliygoh bor edi, 2025-yilda ular 202 taga yetdi. Xususiy universitetlar va xorijiy filiallar ochildi. Ilgari maktab bitiruvchilarining faqat 9 foizga yaqini talaba bo'lardi, keyin bu ko'rsatkich ancha oshdi. Endi asosiy maqsad — ta'lim sifatini jahon darajasiga yetkazish.",
    ],
    11: [
        "## Fanlar akademiyasi",
        "O'zbekiston Fanlar akademiyasi — mamlakatning eng yirik ilmiy tashkiloti. Uning tarkibida 30 dan ortiq ilmiy muassasa bor. Olimlar hosildor g'o'za navlarini yaratdi, biotexnologiya va fizika sohasida tadqiqotlar olib bordi. 1997-yilda Xorazm Ma'mun akademiyasi qayta tiklandi.",
        "## Til va tarix tadqiqotlari",
        "\"O'zbek tilining izohli lug'ati\" va \"Alisher Navoiy ensiklopediyasi\" nashr etildi. O'zbek davlatchiligi tarixi yangicha o'rganildi. Temuriylar tarixi davlat muzeyi kabi muzeylar ham ilmiy ish olib boradi. 1992-yilda ilmiy daraja beruvchi Oliy attestatsiya komissiyasi — OAK tuzildi.",
        "## Maydanak",
        "Qashqadaryodagi Maydanak rasadxonasi havosi toza va osmoni tiniqligi bilan mashhur. Bu yerda 80 dan ortiq asteroid kashf etilgan. Shu rasadxonada topilgan kichik sayyoraga \"Samarqand\" nomi berildi.",
        "## Olima ayollar",
        "O'zbekistonda ilm bilan shug'ullanuvchilarning 39 foizini ayollar tashkil etadi. Dunyoda bu ko'rsatkich 30 foizga yaqin. Mikrobiolog Dilfuza Egamberdiyeva sho'r tuproqda ekin yetishtirish bo'yicha ishlari uchun YUNESKO mukofotini oldi. 11-fevral — ilm-fandagi ayollar va qizlar kuni.",
        "## Xalqaro aloqalar",
        "2018-yilda \"El-yurt umidi\" jamg'armasi tuzildi. U iqtidorli yoshlar va mutaxassislarni xorijda o'qitadi, chet eldagi vatandosh olimlarni yurtdagi islohotlarga jalb qiladi. O'sha yili Urganchda Muhammad al-Xorazmiy nomidagi xalqaro matematika olimpiadasi birinchi marta o'tkazildi. Toshkentda dasturchilar uchun IT-park ochildi. Olimlarimiz Rossiya, Xitoy, AQSH va Yevropa ilmiy markazlari bilan birga ishlaydi. Yosh tadqiqotchilar uchun maxsus tanlov va grantlar mavjud.",
    ],
    12: [
        "## Sportga e'tibor",
        "Mustaqillikdan keyin O'zbekiston xalqaro sport tashkilotlariga a'zo bo'ldi. Maktab o'quvchilari uchun \"Umid nihollari\", kollej va litseylar uchun \"Barkamol avlod\", talabalar uchun \"Universiada\" musobaqalari o'tkazildi.",
        "## Olimpiada",
        "1994-yilgi qishki Olimpiadada Lina Cheryazova O'zbekistonga birinchi oltin medalni keltirdi. Yozgi o'yinlarda birinchi oltinni 2000-yilda Sidneyda bokschi Muhammadqodir Abdullayev oldi. 2024-yilda Parijda jamoamiz 8 oltin, jami 13 medal bilan 13-o'rinni egalladi. Dzyudochi Diyora Keldiyorova ham chempion bo'ldi. Gimnastikachi Oksana Chusovitina sakkizta Olimpiadada qatnashgan.",
        "## Paralimpiya",
        "Paralimpiya o'yinlarida imkoniyati cheklangan sportchilar bellashadi. O'zbekiston ularda 2004-yildan qatnashadi. Parij — 2024 da sportchilarimiz 26 medal, shundan 10 oltin oldi. Husniddin Norbekov uch karra chempion bo'ldi.",
        "## Shaxmat va kurash",
        "2004-yilda Rustam Qosimjonov jahon chempioni bo'ldi. 2022-yilda terma jamoa Butunjahon shaxmat olimpiadasida g'olib chiqdi. O'zbek kurashi bo'yicha birinchi jahon chempionati 1999-yilda Toshkentda o'tdi. \"Halol\", \"yonbosh\" kabi so'zlar xalqaro atamaga aylandi.",
        "## Futbol va boks",
        "1994-yilda futbolchilar Osiyo o'yinlarida oltin medal oldi. 2025-yilda milliy jamoa birinchi marta jahon chempionatiga yo'llanma oldi. 2023-yilda Toshkentdagi boks bo'yicha jahon chempionatida O'zbekiston beshta oltin bilan birinchi bo'ldi. Bahodir Jalolov va Hasanboy Do'smatov shu sport turining mashhur vakillaridir. 2025-yilda Toshkentda Olimpiya shaharchasi ochildi.",
    ],
    13: [
        "## Yoshlar kimlar",
        "O'zbekiston qonunlariga ko'ra, 14 yoshdan 30 yoshgacha bo'lganlar yoshlar hisoblanadi. Mamlakat aholisining katta qismi 30 yoshga to'lmagan. Shuning uchun ularning bilimi, ishi va sog'lig'i davlat uchun juda muhim.",
        "## Huquqiy asoslar",
        "2016-yilda \"Yoshlarga oid davlat siyosati to'g'risida\"gi yangi qonun qabul qilindi. Qonun millati, dini va jinsidan qat'i nazar barcha yoshlarga teng imkoniyat beradi. Yosh oilalarga imtiyoz bilan uy-joy ajratildi. Iqtidorli qizlar uchun 1999-yildan Zulfiya nomidagi davlat mukofoti bor.",
        "## Yoshlar tashkilotlari",
        "1996-yilda \"Kamolot\" jamg'armasi, 2001-yilda \"Kamolot\" yoshlar ijtimoiy harakati tuzildi. Uning qoshida bolalarning \"Kamalak\" tashkiloti ishladi. 2017-yil 30-iyunda uning o'rniga O'zbekiston Yoshlar ittifoqi tashkil etildi. Shundan beri 30-iyun Yoshlar kuni sifatida nishonlanadi.",
        "## Yangi imkoniyatlar",
        "2020-yilda Yoshlar ishlari agentligi tuzildi. Oliy Majlis qoshida Yoshlar parlamenti ishlaydi. \"Yosh kitobxon\" tanlovida 10 yoshdan 30 yoshgacha bo'lganlar qatnashadi, g'olibga avtomobil beriladi. Tadbirkor yoshlar uchun kredit va grantlar ajratiladi.",
        "## Xalqaro tashabbuslar",
        "2017-yilda O'zbekiston BMTda Yoshlar huquqlari to'g'risida xalqaro konvensiya qabul qilishni taklif etdi. 2022-yilda Buxoro turkiy dunyo yoshlar poytaxti, 2024-yilda Toshkent MDH yoshlar poytaxti bo'ldi. Bunday maqom shaharda xalqaro uchrashuv va festivallar o'tkazish imkonini beradi. Yoshlar u yerda tajriba almashadi va yangi do'stlar orttiradi. Lekin imkoniyatdan foydalanish har bir yigit-qizning o'ziga, o'qishi va mehnatiga bog'liq.",
    ],
}

TOPICS = [
    topic(10, "Ta'lim tizimidagi islohotlar", TEXT[10], [
        tf("Birinchi \"Ta'lim to'g'risida\"gi qonun 1992-yilda qabul qilingan.", "T", "2-iyulda."),
        tf("9+3 tizimida bola 12 yil maktabning o'zida o'qigan.", "F", "9 yil maktab, 3 yil litsey yoki kollej."),
        tf("2017-yilda 11 yillik maktab ta'limiga qaytilgan.", "T", "9+3 o'rniga."),
        tf("2025-yilda oliygohlar soni 2016-yildagidan kam.", "F", "77 dan 202 taga ko'paygan."),
        mcq("Dastlabki Prezident maktablari qachon ochildi?", ["2019-yil", "1997-yil", "2010-yil", "2024-yil"], "Keyin barcha hududlarda."),
        mcq("Davlat test markazi qachon tuzildi?", ["1994-yil", "1992-yil", "2001-yil", "2017-yil"], "Oliygohga qabul uchun."),
        mcq("Ijod maktablari kimlar nomi bilan atalgan?", ["Shoir va yozuvchilar", "Sportchilar", "Sarkardalar", "Kosmonavtlar"], "Erkin Vohidov, Muhammad Yusuf va boshqalar."),
        mcq("2024-yilda bolalarning necha foizi bog'chaga borgan?", ["76", "34", "9", "100"], "Qamrov yildan yilga oshgan."),
    ], terms=[
        ("9+3 tizimi", "9 yil maktab va 3 yil litsey yoki kollej"),
        ("Magistratura", "bakalavrdan keyingi oliy ta'lim bosqichi"),
        ("Davlat-xususiy sheriklik", "davlat va tadbirkorning birgalikdagi loyihasi"),
    ], dates=[
        ("1992-yil 2-iyul", "\"Ta'lim to'g'risida\"gi qonun"),
        ("1997-yil", "Kadrlar tayyorlash milliy dasturi"),
        ("2017-yil", "11 yillik ta'limga qaytish"),
    ]),

    topic(11, "Ilm-fanda erishilgan yutuqlar", TEXT[11], [
        tf("Maydanak — astronomiya rasadxonasi.", "T", "Qashqadaryoda joylashgan."),
        tf("Xorazm Ma'mun akademiyasi 2017-yilda qayta tiklangan.", "F", "1997-yilda."),
        tf("\"El-yurt umidi\" yoshlarni xorijda o'qitadi.", "T", "2018-yilda tuzilgan jamg'arma."),
        tf("O'zbekistonda olimalar ulushi dunyo o'rtachasidan past.", "F", "39 foiz, dunyoda 30 foiz."),
        mcq("Kichik sayyoraga qanday nom berildi?", ["\"Samarqand\"", "\"Buxoro\"", "\"Ulug'bek\"", "\"Navoiy\""], "Maydanakda topilgan."),
        mcq("Dilfuza Egamberdiyeva qaysi soha olimasi?", ["Mikrobiologiya", "Astronomiya", "Tarix", "Tilshunoslik"], "Sho'r tuproqni o'rgangan."),
        mcq("OAK nima qiladi?", ["Ilmiy daraja beradi", "Imtihon kitobi chiqaradi", "Maktab quradi", "Kredit beradi"], "Oliy attestatsiya komissiyasi."),
        mcq("Al-Xorazmiy nomidagi olimpiada qaysi fandan?", ["Matematika", "Kimyo", "Adabiyot", "Geografiya"], "2018-yil, Urganch."),
    ], terms=[
        ("Rasadxona", "osmon jismlarini kuzatadigan ilmiy joy"),
        ("Asteroid", "Quyosh atrofida aylanadigan kichik jism"),
        ("Innovatsiya", "amaliyotga kiritilgan yangilik"),
    ], dates=[
        ("1992-yil", "OAK tuzildi"),
        ("1997-yil", "Xorazm Ma'mun akademiyasi"),
        ("2018-yil", "\"El-yurt umidi\" jamg'armasi"),
    ], people=[("Dilfuza Egamberdiyeva", "mikrobiolog, YUNESKO mukofoti sohibi")]),

    topic(12, "Jismoniy tarbiya va sportning rivojlanishi", TEXT[12], [
        tf("O'zbekistonning birinchi olimpiya oltinini Lina Cheryazova olgan.", "T", "1994-yil, qishki Olimpiada."),
        tf("Parij — 2024 Olimpiadasida O'zbekiston bitta oltin olgan.", "F", "8 ta oltin."),
        tf("2022-yilda O'zbekiston shaxmat olimpiadasida g'olib chiqqan.", "T", "Hindistonda o'tgan."),
        tf("Kurash bo'yicha birinchi jahon chempionati Turkiyada o'tgan.", "F", "1999-yilda Toshkentda."),
        mcq("2000-yilda Sidneyda kim chempion bo'ldi?", ["Muhammadqodir Abdullayev", "Bahodir Jalolov", "Diyora Keldiyorova", "Rustam Qosimjonov"], "Boks."),
        mcq("Husniddin Norbekov qaysi o'yinlar chempioni?", ["Paralimpiya", "Qishki Olimpiada", "Universiada", "Shaxmat olimpiadasi"], "Uch karra."),
        mcq("Milliy futbol jamoasi jahon chempionatiga yo'llanmani qachon oldi?", ["2025-yil", "1994-yil", "2018-yil", "2010-yil"], "Tarixda birinchi marta."),
        mcq("\"Universiada\" kimlar uchun?", ["Talabalar", "Maktab o'quvchilari", "Harbiylar", "Murabbiylar"], "Yoshlar musobaqalari tizimida."),
    ], terms=[
        ("Paralimpiya o'yinlari", "imkoniyati cheklangan sportchilar Olimpiadasi"),
        ("Grossmeyster", "shaxmatdagi eng yuqori unvon"),
        ("Terma jamoa", "mamlakatning eng kuchli sportchilari jamoasi"),
    ], dates=[
        ("1994-yil", "birinchi olimpiya oltini"),
        ("1999-yil", "kurash bo'yicha birinchi jahon chempionati"),
        ("2024-yil", "Parij Olimpiadasi: 8 oltin"),
    ], people=[
        ("Lina Cheryazova", "qishki Olimpiada chempioni"),
        ("Oksana Chusovitina", "sakkiz Olimpiada qatnashchisi"),
        ("Rustam Qosimjonov", "shaxmat bo'yicha jahon chempioni"),
    ]),

    topic(13, "O'zbekistonda yoshlarga oid davlat siyosati", TEXT[13], [
        tf("Qonunga ko'ra 14–30 yoshdagilar yoshlar hisoblanadi.", "T", "O'zbekiston qonunchiligi."),
        tf("Yoshlar ittifoqi 1996-yilda tuzilgan.", "F", "2017-yil 30-iyunda."),
        tf("Zulfiya mukofoti iqtidorli qizlarga beriladi.", "T", "1999-yildan."),
        tf("Yoshlar kuni 14-yanvarda nishonlanadi.", "F", "30-iyunda."),
        mcq("2001-yilda qaysi harakat tuzildi?", ["\"Kamolot\"", "\"Yuksalish\"", "\"Hunarmand\"", "\"Olima\""], "Yoshlar ijtimoiy harakati."),
        mcq("\"Kamalak\" tashkiloti kimlar uchun edi?", ["Bolalar", "Talabalar", "Faxriylar", "Tadbirkorlar"], "10–14 yoshlilar."),
        mcq("O'zbekiston BMTga qaysi hujjatni taklif qildi?", ["Yoshlar huquqlari konvensiyasini", "Sport xartiyasini", "Yagona valyutani", "Harbiy paktni"], "2017-yil."),
        mcq("2022-yilda turkiy dunyo yoshlar poytaxti qaysi shahar bo'ldi?", ["Buxoro", "Toshkent", "Nukus", "Termiz"], "Toshkent 2024-yilda MDH yoshlar poytaxti bo'lgan."),
    ], terms=[
        ("Yosh oila", "er-xotin 30 yoshdan oshmagan oila"),
        ("Grant", "qaytarilmaydigan maqsadli mablag'"),
        ("Konvensiya", "biror masala bo'yicha xalqaro shartnoma"),
    ], dates=[
        ("1999-yil", "Zulfiya nomidagi davlat mukofoti"),
        ("2017-yil 30-iyun", "Yoshlar ittifoqi"),
        ("2020-yil", "Yoshlar ishlari agentligi"),
    ]),
]
