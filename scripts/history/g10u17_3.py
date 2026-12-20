"""10-sinf «O'zbekiston tarixi» (2017, Q. Rajabov, A. Zamonov) — 16–19-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Surgun qilingan xalqlar soni yaxlitlab berildi (manbalarda farq qiladi).
"""
from helpers import mcq, tf, topic

CHAPTER = "3-bob. O'zbekiston Ikkinchi jahon urushi yillarida (1939–1945)"

TEXT = {
    16: [
        "## Urush arafasi",
        "1939-yil 23-avgustda Germaniya va SSSR bir-biriga hujum qilmaslik haqida shartnoma tuzdi. Uning maxfiy ilovasida Sharqiy Yevropa ikki davlat o'rtasida bo'lib olingan edi. 1-sentabrda Germaniya Polshaga bostirib kirdi va Ikkinchi jahon urushi boshlandi. 17-sentabrda sovet qo'shinlari ham Polshaga kirdi.",
        "## Sovet-fin urushi",
        "1939-yil 30-noyabrda SSSR Finlandiyaga hujum qildi. Shu sababli u Millatlar Ligasidan chiqarildi. Urush 1940-yil martda tugadi, unda o'zbekistonlik askarlar ham halok bo'ldi. 1940-yilda Boltiqbo'yi davlatlari SSSRga majburan qo'shib olindi.",
        "## Germaniyaning hujumi",
        "1941-yil 22-iyunda Germaniya SSSRga bostirib kirdi. 30-iyunda barcha hokimiyat Stalin boshchiligidagi Davlat Mudofaa Qo'mitasiga o'tdi. O'zbekistonga o'sha paytda Usmon Yusupov rahbarlik qilardi. Minglab kishi frontga o'z ixtiyori bilan ariza berdi. Umumiy safarbarlik e'lon qilindi.",
        "## Mudofaa jamg'armasi",
        "Respublika aholisi mudofaa uchun qariyb 650 million rubl, 22 kilogramm oltin va kumush topshirdi. San'atkor Tamaraxonim ham o'z jamg'armasidan katta mablag' berdi. Odamlar frontga issiq kiyim va oziq-ovqat jo'natdi.",
        "## Ko'chirilgan korxonalar",
        "Germaniya hujum qilgan hududlardan zavodlar sharqqa ko'chirildi. Ulardan yuzdan ortig'i O'zbekistonga joylashdi. Yarmiga yaqini 1941-yil oxiridayoq ishlay boshladi. Moskva yaqinidagi Ximki shahridan kelgan aviatsiya zavodi Toshkentda harbiy-transport samolyotlarini chiqardi.",
    ],
    17: [
        "## Sanoat urush izida",
        "1941-yil oxiriga kelib O'zbekistonning 230 ta korxonasi front uchun mahsulot chiqarardi. Ish kuni uzaytirildi, ta'til bekor qilindi. Ishni o'zboshimcha tashlab ketgan kishi qamalardi. Erkaklar o'rnini ayollar va o'smirlar egalladi.",
        "## Yangi quvvatlar",
        "Urush yillarida bir nechta yirik gidroelektr stansiya qurildi, ulardan biri Farhod GESi edi. 1944-yil martda Bekobodda O'rta Osiyodagi birinchi metallurgiya zavodi ishga tushdi. Respublika frontga ikki mingdan ortiq samolyot, millionlab mina va yuz minglab snaryad yubordi.",
        "## Qishloq mehnati",
        "Dalalarda asosan ayollar, qariyalar va bolalar ishladi. Texnika ham yetishmasdi. Shunga qaramay, dehqonlar davlatga to'rt million tonna paxta va 82 million pud don topshirdi. Qand lavlagi ekilib, qand zavodlari qurildi.",
        "## Turmush",
        "Non va boshqa mahsulotlar kartochka bilan taqsimlandi. Ishchiga kuniga 400–500 gramm non tegardi. Qishloqda ko'p odam och qoldi.",
        "## Bag'rikenglik",
        "O'zbekiston bir millionga yaqin kishini, jumladan 200 mingga yaqin bolani qabul qildi. Toshkentlik temirchi Shoahmad Shomahmudov va Bahri Akramova 15 bolani asrab oldi. Kattaqo'rg'onlik Hamid Samadov oilasi 13 bolani tarbiyaladi. Gospitallarda yaradorlar davolandi.",
        "## Surgun qilingan xalqlar",
        "1944-yilda qrim tatarlari va mesxeti turklari vatanidan O'zbekistonga majburan ko'chirildi. Ular og'ir sharoitga tushdi. Mahalliy aholi ularga non va boshpana berdi.",
    ],
    18: [
        "## Milliy qo'shilmalar",
        "1941-yil noyabrda O'zbekistonda otliq diviziyalar va o'qchi brigadalar tuzish haqida qaror qabul qilindi. Ularda o'zbek, tojik va boshqa millat vakillari xizmat qildi. Qurol va tayyorgarlik yetishmagani uchun dastlabki janglarda yo'qotish katta bo'ldi.",
        "## Moskva va Stalingradda",
        "O'zbekistonliklar Moskva, Leningrad va Stalingrad uchun janglarda qatnashdi. Snayper qiz Zebo G'aniyeva o'nlab dushman askarini yo'q qildi. Qo'chqor Turdiyev o'zbeklardan birinchi bo'lib Sovet Ittifoqi Qahramoni unvonini oldi.",
        "## Dneprdan Berlingacha",
        "1943-yil kuzida Dnepr daryosini kechib o'tishda ko'rsatgan jasorati uchun 26 o'zbekistonlik Qahramon bo'ldi. Shoir Sulton Jo'ra shu yili jangda halok bo'ldi. General Sobir Rahimov 1945-yil martda Gdansk uchun jangda yiqildi. Unga Qahramon unvoni vafotidan yigirma yil keyin berildi.",
        "## Asirlar taqdiri",
        "Ko'p askar dushmanga asir tushdi. Stalin ularni xoin deb hisoblardi. Nemislar 1942-yilda asirlardan Turkiston legionini tuzdi. Ba'zilar unga ochlikdan qutulish uchun kirdi, ba'zilar Turkistonni ozod qilishga umid bog'ladi. Urushdan keyin ularning ko'pi sovet lagerlariga tushdi.",
        "## Yo'qotishlar va xotira",
        "Urushda bir yarim millionga yaqin o'zbekistonlik qatnashdi. Yarim millionga yaqini halok bo'ldi yoki bedarak yo'qoldi. 120 mingdan ortiq jangchi orden va medal bilan mukofotlandi. Halok bo'lganlarning nomlari ko'p jildli \"Xotira\" kitobiga yozilgan. 9-may 1999-yildan Xotira va Qadrlash kuni sifatida nishonlanadi.",
    ],
    19: [
        "## Adabiyot qurol bo'lganda",
        "Urush yillarida shoir va yozuvchilar xalqni g'alabaga chorladi. Hamid Olimjon, G'afur G'ulom, Oybek, Abdulla Qahhor, Zulfiya va Maqsud Shayxzoda vatanparvarlik ruhidagi asarlar yozdi. Teatrlarda \"Muqanna\", \"Jaloliddin Manguberdi\", \"Mahmud Torobiy\" va \"Alisher Navoiy\" kabi tarixiy dramalar qo'yildi. Ajdodlar jasorati tomoshabinga kuch berdi.",
        "## San'atkorlar frontda",
        "O'zbek san'atkorlari o'ttizta konsert brigadasiga birlashdi. Ular frontda 35 ming, gospitallarda 26 ming konsert berdi. Brigadalarda Tamaraxonim, Halima Nosirova, Sora Eshonto'rayeva, Mukarrama Turg'unboyeva va Abror Hidoyatov bor edi.",
        "## Fanlar akademiyasi",
        "1943-yil 4-noyabrda Toshkentda O'zbekiston SSR Fanlar akademiyasi tashkil topdi. Uning birinchi prezidenti matematik Toshmuhammad Qori-Niyoziy bo'ldi. Olimlar yangi konlar topish, mudofaa sanoati va dehqonchilik muammolari ustida ishladi.",
        "## Ilm-fan boshpanasi",
        "O'zbekistonga 31 ta oliy o'quv yurti va 7 ta harbiy akademiya ko'chirildi. Toshkentning o'ziga 375 nafar taniqli olim keldi. Ular mahalliy yoshlarga dars berib, ilmiy kadrlar tayyorladi.",
        "## Ko'chib kelgan ijodkorlar",
        "Ikki yuzdan ortiq yozuvchi va adabiyotshunos ham shu yerda panoh topdi. Ular orasida Anna Axmatova, Aleksey Tolstoy, Yakub Kolas va Vladimir Yan bor edi. O'zbek adiblari ular bilan birga kitoblar chiqardi, asarlarini tarjima qildi. Urush paytida Toshkent minglab fan va madaniyat namoyandasi hayotini saqlab qoldi.",
    ],
}

TOPICS = [
    topic(16, "Ikkinchi jahon urushining boshlanishi va O'zbekistonning urush girdobiga tortilishi", TEXT[16], [
        tf("Ikkinchi jahon urushi 1939-yil 1-sentabrda boshlangan.", "T", "Germaniya Polshaga hujum qilgan."),
        tf("SSSR Finlandiya bilan urushmagan.", "F", "1939–1940-yillarda urush bo'lgan."),
        tf("O'zbekistonga yuzdan ortiq korxona ko'chirilgan.", "T", "Frontga yaqin hududlardan."),
        tf("Aholi mudofaa jamg'armasiga hech narsa bermagan.", "F", "650 million rublga yaqin mablag' bergan."),
        mcq("Germaniya SSSRga qachon hujum qildi?", ["1941-yil 22-iyun", "1939-yil 1-sentabr", "1940-yil 12-mart", "1941-yil 7-dekabr"], "Urush SSSR hududiga o'tdi."),
        mcq("Urush davrida O'zbekistonga kim rahbarlik qildi?", ["Usmon Yusupov", "Akmal Ikromov", "Sharof Rashidov", "Fayzulla Xo'jayev"], "Kompartiya birinchi kotibi."),
        mcq("Ximkidan Toshkentga qanday zavod ko'chirildi?", ["Aviatsiya zavodi", "Qand zavodi", "Traktor zavodi", "Sement zavodi"], "Transport samolyotlari chiqargan."),
        mcq("SSSR Millatlar Ligasidan nima uchun chiqarildi?", ["Finlandiyaga hujumi uchun", "Qarzlari uchun", "Polsha bilan ittifoqi uchun", "Yaponiya bilan urushi uchun"], "1939-yil dekabrda."),
    ], terms=[
        ("Safarbarlik", "aholini harbiy xizmatga chaqirish"),
        ("Evakuatsiya", "aholi va korxonalarni xavfsiz joyga ko'chirish"),
        ("Mudofaa jamg'armasi", "front uchun yig'ilgan mablag' va buyumlar"),
    ], dates=[
        ("1939-yil 1-sentabr", "Ikkinchi jahon urushi boshlandi"),
        ("1941-yil 22-iyun", "Germaniya SSSRga hujum qildi"),
        ("1941-yil 30-iyun", "Davlat Mudofaa Qo'mitasi"),
    ], people=[("Usmon Yusupov", "O'zbekiston rahbari, 1937–1950")]),

    topic(17, "O'zbekiston sanoati va qishloq xo'jaligi front xizmatida", TEXT[17], [
        tf("Bekobod metallurgiya zavodi 1944-yilda ishga tushgan.", "T", "Mart oyida."),
        tf("Shomahmudovlar oilasi 15 bolani asrab olgan.", "T", "Turli millat bolalarini."),
        tf("Urush yillarida oziq-ovqat erkin sotilgan va mo'l bo'lgan.", "F", "Kartochka joriy qilingan."),
        tf("Qrim tatarlari O'zbekistonga o'z xohishi bilan kelgan.", "F", "Majburan surgun qilingan."),
        mcq("Urush yillarida qaysi GES qurildi?", ["Farhod GESi", "Chorvoq GESi", "Norak GESi", "To'xtamuyin GESi"], "Sirdaryoda."),
        mcq("O'zbekistonga nechta bola ko'chirib keltirildi?", ["200 mingga yaqin", "20 mingga yaqin", "2 mingga yaqin", "2 millionga yaqin"], "Ko'pi yetim edi."),
        mcq("Hamid Samadov qayerlik edi?", ["Kattaqo'rg'onlik", "Xivalik", "Namanganlik", "Termizlik"], "13 bolani tarbiyalagan."),
        mcq("Dalada asosan kimlar ishladi?", ["Ayollar, qariyalar va bolalar", "Askarlar", "Chet ellik ishchilar", "Talabalar"], "Erkaklar frontda edi."),
    ], terms=[
        ("Gospital", "harbiy kasalxona"),
        ("Kartochka tizimi", "mahsulotni cheklangan miqdorda taqsimlash"),
        ("Deportatsiya", "xalqni majburan ko'chirish"),
    ], dates=[
        ("1944-yil mart", "Bekobod metallurgiya zavodi"),
        ("1944-yil", "qrim tatarlari va mesxeti turklari surguni"),
    ], people=[
        ("Shoahmad Shomahmudov", "15 bolani asrab olgan temirchi"),
        ("Hamid Samadov", "13 bolani tarbiyalagan"),
    ]),

    topic(18, "O'zbekistonliklarning frontdagi jasorati va qahramonliklari", TEXT[18], [
        tf("Urushda 1,5 millionga yaqin o'zbekistonlik qatnashgan.", "T", "Yarim millioni qaytmagan."),
        tf("Sobir Rahimov Berlinda halok bo'lgan.", "F", "Gdansk uchun jangda."),
        tf("Zebo G'aniyeva snayper bo'lgan.", "T", "Frontga ko'ngilli ketgan."),
        tf("Stalin asirlarga g'amxo'rlik qilgan.", "F", "Ularni xoin deb hisoblagan."),
        mcq("Birinchi o'zbek Sovet Ittifoqi Qahramoni kim?", ["Qo'chqor Turdiyev", "Sobir Rahimov", "Sulton Jo'ra", "Zebo G'aniyeva"], "Urushning dastlabki davrida."),
        mcq("Xotira va Qadrlash kuni qachon?", ["9-may", "31-avgust", "1-sentabr", "8-dekabr"], "1999-yildan."),
        mcq("Dneprdagi jasorati uchun nechta o'zbekistonlik Qahramon bo'ldi?", ["26", "6", "75", "280"], "1943-yil kuzi."),
        mcq("Sulton Jo'ra kim edi?", ["Shoir", "General", "Uchuvchi", "Shifokor"], "1943-yilda halok bo'lgan."),
    ], terms=[
        ("Diviziya", "bir necha polkdan iborat yirik harbiy birlashma"),
        ("Snayper", "uzoqdan aniq otuvchi mergan"),
        ("Legion", "bu yerda: nemislar asirlardan tuzgan qism"),
    ], dates=[
        ("1941-yil noyabr", "milliy qo'shilmalar haqidagi qaror"),
        ("1945-yil mart", "Sobir Rahimov halok bo'ldi"),
        ("1945-yil 9-may", "g'alaba"),
    ], people=[
        ("Sobir Rahimov", "o'zbek generali"),
        ("Qo'chqor Turdiyev", "Sovet Ittifoqi Qahramoni"),
        ("Zebo G'aniyeva", "snayper, keyin olima"),
    ]),

    topic(19, "O'zbekiston fani va madaniyati – g'alaba uchun xizmatda", TEXT[19], [
        tf("O'zbekiston Fanlar akademiyasi 1943-yilda tuzilgan.", "T", "4-noyabrda."),
        tf("San'atkorlar frontga bormagan.", "F", "Frontda 35 ming konsert berilgan."),
        tf("Anna Axmatova urush yillarida Toshkentda yashagan.", "T", "Ko'chirib keltirilgan."),
        tf("Ko'chirilgan oliy o'quv yurtlari soni bitta edi.", "F", "31 ta."),
        mcq("Akademiyaning birinchi prezidenti kim?", ["Toshmuhammad Qori-Niyoziy", "Habib Abdullayev", "Oybek", "Yahyo G'ulomov"], "Matematik olim."),
        mcq("\"Muqanna\" dramasini kim yozgan?", ["Hamid Olimjon", "Oybek", "Maqsud Shayxzoda", "Abdulla Qahhor"], "Urush yillarida sahnalashtirilgan."),
        mcq("\"Jaloliddin Manguberdi\" dramasi muallifi kim?", ["Maqsud Shayxzoda", "Uyg'un", "Sulton Jo'ra", "Izzat Sulton"], "1944-yil."),
        mcq("Frontga nechta konsert brigadasi tuzildi?", ["30", "3", "130", "300"], "San'at ustalaridan."),
    ], terms=[
        ("Akademiya", "mamlakatning oliy ilmiy muassasasi"),
        ("Publitsistika", "dolzarb ijtimoiy mavzudagi maqola va asarlar"),
        ("Repertuar", "teatrda qo'yiladigan asarlar to'plami"),
    ], dates=[("1943-yil 4-noyabr", "O'zbekiston Fanlar akademiyasi")], people=[
        ("Toshmuhammad Qori-Niyoziy", "akademiyaning birinchi prezidenti"),
        ("Hamid Olimjon", "shoir va dramaturg"),
        ("Maqsud Shayxzoda", "shoir va dramaturg"),
    ]),
]
