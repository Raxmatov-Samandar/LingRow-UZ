"""11-sinf «O'zbekiston tarixi» (2018) — 5–7-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Sergeli metro yo'nalishi 2020-yilda ochilgan (darslikda reja sifatida berilgan).
- Darslikda irrigatsiya loyihalari qiymati «801,5 ming dollar» deyilgan, raqam shubhali — matnga kiritilmadi.
- Markaziy Osiyo aholisining deyarli yarmi O'zbekistonda yashaydi (darslikda «1/3 qismidan ko'prog'i») — matnga kiritilmadi.
- Narxlar, imtiyozlar va soliq stavkalari 2018-yilgi holat bo'yicha, hozir o'zgargan bo'lishi mumkin.
"""
from helpers import mcq, tf, topic

CHAPTER = "3-bob. O'zbekistonda iqtisodiy islohotlar va ijtimoiy siyosat"

TEXT = {
    5: [
        "## O'zbek modeli",
        "Mustaqil O'zbekiston rejali iqtisodiyotdan voz kechib, bozor iqtisodiyotini tanladi. Islom Karimov besh tamoyilni ishlab chiqdi: iqtisodiyot siyosatdan ustun, davlat bosh islohotchi, qonun hammadan ustun, kuchli ijtimoiy siyosat va islohotni bosqichma-bosqich o'tkazish.",
        "## Xususiylashtirish va valyuta",
        "Mulkni xususiylashtirish haqidagi qonun 1991-yil 18-noyabrda qabul qilindi. Mulk chek orqali tarqatilmadi, faqat sotildi. Kichik xususiylashtirish 1994-yilda tugadi. 1993-yil noyabrda so'm-kupon, 1994-yil 1-iyulda milliy valyuta — so'm muomalaga kiritildi.",
        "## Transport",
        "1992-yilda \"O'zbekiston havo yo'llari\" kompaniyasi tuzildi. Navoiy–Uchquduq–Nukus va G'uzor–Boysun–Qumqo'rg'on temir yo'llari qurildi. 2011-yildan Toshkent va Samarqand orasida \"Afrosiyob\" tezyurar poyezdi qatnaydi. 2016-yilda 123 kilometrlik Angren–Pop temir yo'li ochildi. Undagi Qamchiq tunneli 19,2 kilometr.",
        "## Avtomobil sanoati",
        "1992-yilda Janubiy Koreyaning DAEWOO kompaniyasi bilan shartnoma tuzildi. 1996-yilda Asakada zavod ochildi. Bu Markaziy Osiyodagi birinchi avtomobil zavodi edi. Dastlab Damas, Tico va Nexia ishlab chiqarildi. Keyin yuk mashinasi va avtobus ham yig'ildi.",
        "## Qishloq xo'jaligi",
        "Fermer xo'jaliklari haqida 1998-yilda qonun chiqdi. Paxta yakkahokimligi tugatildi, g'alla ekini ko'paytirildi va don mustaqilligiga erishildi. Tomchilatib sug'orish va intensiv bog'lar joriy qilindi. Sho'rlangan yerlarning holati yaxshilandi.",
    ],
    6: [
        "## Iqtisodiyotni yangilash",
        "2000-yildan davlatning iqtisodiyotga aralashuvi kamaytirila boshladi. 2002-yildan mahalliylashtirish dasturi ishladi: chetdan olinadigan mahsulotlar o'rniga o'zimizda ishlab chiqarish ko'paytirildi.",
        "## Tadbirkorlik bosqichlari",
        "Kichik biznes to'rt bosqichda rivojlandi. 1991–1996-yillarda kichik mulkdorlar paydo bo'ldi. 1996–2000-yillarda yirik xususiylashtirish o'tdi. 2000-yilda tadbirkorlik erkinligi kafolatlari haqidagi qonun qabul qilindi. 2016-yildan to'rtinchi bosqich boshlandi. 2018-yilda tadbirkorlarni tekshirish ikki yilga to'xtatildi.",
        "## Erkin iqtisodiy zonalar",
        "Erkin iqtisodiy zona — sarmoya jalb qilish uchun alohida imtiyoz berilgan hudud. Bu haqdagi qonun 1996-yilda chiqdi. 2008-yilda \"Navoiy\" zonasi tuzildi. Keyin \"Angren\" va \"Jizzax\", 2017-yildan boshlab \"Urgut\", \"G'ijduvon\", \"Qo'qon\" va \"Hazorasp\" zonalari ishga tushdi. Investorlar uch yildan yetti yilgacha soliq va bojdan ozod qilinardi. 2018-yilda 14 ta zona bor edi.",
        "## Valyuta erkinligi",
        "2017-yil 5-sentabrdan odamlar va korxonalar chet el valyutasini cheklovsiz almashtira boshladi. Bu konvertatsiya deyiladi. Islohot xorijiy sarmoyadorlar uchun juda muhim edi.",
        "## Soliq tizimi",
        "Soliq organlari 1991-yilda tashkil topdi. 2008-yilda yangi Soliq kodeksi kuchga kirdi. Kichik korxonalar uchun yagona soliq to'lovi bir necha bosqichda 5 foizgacha tushirildi. 2018-yildan soliq monitoringi joriy etildi: halol to'lovchilar bilan organlar o'zaro axborot almashadi.",
    ],
    7: [
        "## Mustaqillik arafasidagi ahvol",
        "1980-yillar oxirida aholi tez ko'payar, ish joyi esa yetishmasdi. 1991-yilda O'zbekistonda 20,7 million kishi yashardi. Maktab va kasalxonalarning 60 foizi noqulay binolarda edi. Qishloqlarda gaz va ichimlik suvi yetarli emasdi.",
        "## Ijtimoiy himoya",
        "O'tish davrida davlat ish haqi va nafaqalarni oshirib bordi, ichki bozorni himoya qildi, kam ta'minlangan oilalarga yordam berdi. 1994-yil sentabrdan bolali oilalarga yagona nafaqa joriy qilindi. Uni mahalla yig'inlari tarqatdi. 1997-yildan birinchi sinf o'quvchilariga o'quv anjomlari bepul berildi. Yordam eng muhtojlarga yo'naltirildi.",
        "## Keksalarga g'amxo'rlik",
        "Yolg'iz keksalar uylari ta'mirlandi, \"Nuroniy\" jamg'armasi ularga dori va davolanishda yordam berdi. 2015-yil \"Keksalarni e'zozlash yili\" bo'ldi. Har yili 9-may — Xotira va qadrlash kunida urush qatnashchilari mukofotlanadi.",
        "## Ona va bola salomatligi",
        "\"Ona va bola skriningi\" tizimi kasalliklarni erta aniqlaydi. Qishloqlarda uch mingga yaqin vrachlik punkti ochildi. Bolalar deyarli to'liq emlanadi. O'rtacha umr 1990-yilda 67 yosh edi, 2015-yilda 74 yoshga yetdi.",
        "## Uy-joy qurilishi",
        "1989–1990-yillarda bir yarim milliondan ortiq oilaga qo'shimcha yer berildi. 2009–2016-yillarda qishloqlarda 70 mingga yaqin namunaviy uy qurildi. 2017-yildan arzon, imtiyozli kreditli uylar dasturi boshlandi.",
    ],
}

TOPICS = [
    topic(5, "O'zbek modeli. Iqtisodiy islohotlarning boshlanishi", TEXT[5], [
        tf("O'zbekistonda davlat mulki chek orqali tarqatilgan.", "F", "Chek usulidan voz kechilgan, mulk sotilgan."),
        tf("Milliy valyuta so'm 1994-yil 1-iyulda muomalaga kiritilgan.", "T", "Undan oldin so'm-kupon ishlatilgan."),
        tf("Asakadagi zavod Markaziy Osiyodagi birinchi avtomobil zavodi.", "T", "1996-yilda ochilgan."),
        tf("\"Afrosiyob\" poyezdi 1994-yildan qatnaydi.", "F", "2011-yildan."),
        mcq("Iqtisodiy o'zgarishlarda davlatning o'rni besh tamoyilda qanday belgilangan?", ["Bosh islohotchi", "Faqat kuzatuvchi", "Yagona mulkdor", "Soliq yig'uvchi"], "Ikkinchi tamoyil."),
        mcq("Qamchiq tunneli qaysi temir yo'lda joylashgan?", ["Angren–Pop", "Navoiy–Uchquduq", "G'uzor–Boysun", "Toshkent–Samarqand"], "Farg'ona vodiysini boshqa hududlar bilan bog'laydi."),
        mcq("Avtomobil zavodi qaysi davlat kompaniyasi bilan qurilgan?", ["Janubiy Koreya", "Yaponiya", "Germaniya", "Fransiya"], "DAEWOO kompaniyasi."),
        mcq("\"Fermer xo'jaliklari to'g'risida\"gi qonun qachon qabul qilindi?", ["1998-yil", "1991-yil", "2003-yil", "2008-yil"], "Sohaning huquqiy asosi."),
    ], terms=[
        ("Xususiylashtirish", "davlat mulkini xususiy mulkka aylantirish"),
        ("So'm-kupon", "milliy valyutadan oldingi vaqtinchalik pul"),
        ("Magistral", "asosiy, bosh yo'l"),
    ], dates=[
        ("1991-yil 18-noyabr", "xususiylashtirish qonuni"),
        ("1994-yil 1-iyul", "so'm muomalaga kiritildi"),
        ("1996-yil iyul", "Asakadagi avtomobil zavodi"),
        ("2016-yil iyun", "Angren–Pop temir yo'li"),
    ]),

    topic(6, "Ishlab chiqarish salohiyatini oshirish va jahon iqtisodiyotiga kirish", TEXT[6], [
        tf("Mahalliylashtirish dasturi 2002-yildan ishlagan.", "T", "Import o'rnini bosuvchi mahsulotlar uchun."),
        tf("Valyutani erkin almashtirish 1996-yilda boshlangan.", "F", "2017-yil 5-sentabrda."),
        tf("2018-yilda tadbirkorlarni tekshirishga ikki yillik moratoriy e'lon qilingan.", "T", "Davlat dasturi asosida."),
        tf("Erkin iqtisodiy zonada investorlar ko'proq soliq to'laydi.", "F", "Ular ma'lum muddat soliqdan ozod qilinadi."),
        mcq("2008-yilda qaysi zona tashkil etildi?", ["\"Navoiy\"", "\"Urgut\"", "\"Angren\"", "\"Hazorasp\""], "Erkin industrial-iqtisodiy zona."),
        mcq("Konvertatsiya nima?", ["Milliy pulni chet el valyutasiga almashtirish", "Soliqni kamaytirish", "Korxonani sotish", "Yer ijarasi"], "2017-yilda erkinlashtirildi."),
        mcq("Yangi Soliq kodeksi qachon kuchga kirdi?", ["2008-yil", "1991-yil", "1998-yil", "2018-yil"], "Tadbirkorlikni rag'batlantirgan."),
        mcq("Kichik biznes rivojining to'rtinchi bosqichi qachon boshlandi?", ["2016-yil", "1991-yil", "2000-yil", "2008-yil"], "Tadbirkorlikni himoya qilish kuchaydi."),
    ], terms=[
        ("Erkin iqtisodiy zona", "investorlarga imtiyoz berilgan alohida hudud"),
        ("Konvertatsiya", "milliy valyutani boshqa valyutaga almashtirish"),
        ("Moratoriy", "biror ishni vaqtincha to'xtatish"),
        ("Logistika", "yuk va moddiy ta'minotni boshqarish tizimi"),
    ], dates=[
        ("1996-yil", "erkin iqtisodiy zonalar qonuni"),
        ("2008-yil", "\"Navoiy\" zonasi"),
        ("2017-yil 5-sentabr", "valyuta erkinlashtirildi"),
    ]),

    topic(7, "Ijtimoiy siyosat va uning bosqichlari", TEXT[7], [
        tf("2015-yil \"Keksalarni e'zozlash yili\" deb nomlangan.", "T", "Faxriylarga e'tibor kuchaygan."),
        tf("1994-yildan yagona nafaqani banklar taqsimlagan.", "F", "Mahalla fuqarolar yig'inlari."),
        tf("O'rtacha umr 2015-yilda 74 yoshga yetgan.", "T", "1990-yilda 67 yosh edi."),
        tf("Mustaqillik arafasida maktablarning hammasi yangi binolarda edi.", "F", "60 foizi noqulay binolarda joylashgan."),
        mcq("1991-yilda O'zbekiston aholisi qancha edi?", ["20,7 million", "32,6 million", "10 million", "45 million"], "Aholi tez o'sayotgan edi."),
        mcq("Xotira va qadrlash kuni qachon?", ["9-may", "1-sentabr", "14-yanvar", "1-oktabr"], "Urush qatnashchilari e'zozlanadi."),
        mcq("Skrining nima uchun o'tkaziladi?", ["Kasallikni erta aniqlash uchun", "Uy qurish uchun", "Nafaqa berish uchun", "Ro'yxat tuzish uchun"], "Onalar va chaqaloqlar tekshiriladi."),
        mcq("2009–2016-yillarda qishloqlarda qancha namunaviy uy qurildi?", ["70 mingga yaqin", "5 mingga yaqin", "1 million", "700 ming"], "Yangi loyihalar asosida."),
    ], terms=[
        ("Ijtimoiy himoya", "muhtoj aholiga davlat yordami"),
        ("Skrining", "kasallikni erta topish uchun ommaviy tekshiruv"),
        ("Infratuzilma", "hayot va ishlab chiqarish uchun zarur xizmatlar majmui"),
    ], dates=[
        ("1994-yil sentabr", "bolali oilalarga yagona nafaqa"),
        ("2007-yil", "Ijtimoiy himoya yili"),
        ("2016-yil", "Sog'lom ona va bola yili"),
    ]),
]
