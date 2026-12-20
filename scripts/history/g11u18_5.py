"""11-sinf «O'zbekiston tarixi» (2018) — 10–11-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- 1992-yilgi bosqichlarda asosiy maktab 5–9-sinflar (darslikda «4–9-sinf», boshlang'ich ham 1–4).
- Oliy o'quv yurtlari soni va qabul tartibi 2018-yilgi holat bo'yicha, keyin o'zgargan.
"""
from helpers import mcq, tf, topic

CHAPTER = "5-bob. Ta'lim tizimi islohotlari va kadrlar tayyorlash"

TEXT = {
    10: [
        "## Birinchi qonun",
        "\"Ta'lim to'g'risida\"gi birinchi qonun 1992-yil 2-iyulda qabul qilindi. Maktab uch bosqichga bo'lindi: boshlang'ich 1–4-sinflar, asosiy 5–9-sinflar va yuqori 10–11-sinflar. O'qituvchilarga uy va yer ajratildi, kommunal to'lovda yengillik berildi. 1997-yildan 1-oktabr O'qituvchilar va murabbiylar kuni sifatida nishonlanadi.",
        "## Kadrlar tayyorlash milliy dasturi",
        "1997-yil 29-avgustda yangi ta'lim qonuni va Kadrlar tayyorlash milliy dasturi qabul qilindi. 1996–1997-o'quv yilidan birinchi sinflar lotin alifbosida o'qiy boshladi. Dastur uch bosqichda bajarildi. 2004–2009-yillarda maktablar qurildi, ta'mirlandi va laboratoriyalar jihozlandi.",
        "## Litsey va kollejlar",
        "To'qqizinchi sinfni tugatganlar akademik litsey yoki kasb-hunar kollejida o'qishi kerak edi. Shu maqsadda 1400 dan ortiq kollej va 200 ga yaqin litsey ochildi. 2009-yildan 12 yillik majburiy ta'lim to'liq joriy qilindi. Ammo kollej bitiruvchilarining ko'pi ish topa olmadi.",
        "## 11 yillik ta'limga qaytish",
        "2017-yilda ota-onalar o'rtasida so'rov o'tkazildi. Ularning 70 foizdan ortig'i 11 yillik ta'limni yoqladi. Shu yili maktablarda 10-sinflar yana ochildi. 288 ming o'quvchi 10-sinfda o'qishni davom ettirdi.",
        "## Bog'chalar",
        "Yigirma yilda bog'chalar soni 45 foizga kamaygan edi. 2017-yilda bolalarning atigi 30 foizi bog'chaga borardi. Shu yil 30-sentabrda Maktabgacha ta'lim vazirligi tuzildi.",
    ],
    11: [
        "## Yangi universitetlar",
        "1992-yilda Andijon, Buxoro, Termiz, Urganch, Qarshi va boshqa shaharlardagi pedagogika institutlari universitetga aylantirildi. Jahon iqtisodiyoti va diplomatiya universiteti, Bank-moliya akademiyasi kabi yangi oliygohlar ochildi. 2017-yilda mamlakatda 80 dan ortiq oliy o'quv yurti bor edi.",
        "## Test va kontrakt",
        "Test orqali qabul 1992-yilda oltita oliygohda sinab ko'rildi. 1994-yilda Davlat test markazi tuzilib, test hamma joyda joriy etildi. 1996-yildan kontrakt asosida o'qish boshlandi. 1997-yilgi qonundan keyin to'rt yillik bakalavriat va ikki yillik magistratura joriy qilindi.",
        "## Xorijiy filiallar",
        "Toshkentda 2002-yilda Vestminster universiteti, 2006-yilda Lomonosov nomidagi Moskva davlat universiteti filiali ochildi. Keyin Gubkin nomidagi neft va gaz universiteti, Singapur menejment instituti, Turin politexnika universiteti va Koreyaning Inha universiteti ish boshladi. Yoshlar xorijiy diplomni o'z yurtida olish imkoniga ega bo'ldi.",
        "## 2017-yilgi islohotlar",
        "Sirtqi ta'lim o'n yildan ortiq tanaffusdan keyin tiklandi. 2018-yildan test bir kunda emas, 15 kun davomida o'tkaziladigan, natija ertasiga e'lon qilinadigan bo'ldi. San'at va sport yo'nalishlariga ijodiy imtihon orqali qabul qilindi.",
        "## Ilmiy darajalar",
        "2012–2017-yillarda doktorantura bir bosqichli edi va olimlar soni kam ko'paydi. 2017-yil 1-iyuldan ikki bosqich joriy etildi. Birinchisida falsafa doktori — PhD, ikkinchisida fan doktori — DSc darajasi beriladi.",
    ],
}

TOPICS = [
    topic(10, "Umumiy va o'rta maxsus ta'lim tizimi", TEXT[10], [
        tf("Kadrlar tayyorlash milliy dasturi 1997-yilda qabul qilingan.", "T", "29-avgustda."),
        tf("2017-yilda 11 yillik ta'limdan 12 yillikka o'tilgan.", "F", "Aksincha, 11 yillikka qaytildi."),
        tf("Birinchi sinflar 1996–1997-o'quv yilidan lotin alifbosida o'qigan.", "T", "Yangi darsliklar yaratilgan."),
        tf("Ota-onalarning ko'pi 12 yillik ta'limni yoqlagan.", "F", "70 foizdan ortig'i 11 yillik ta'lim tarafdori edi."),
        mcq("O'qituvchilar va murabbiylar kuni qachon?", ["1-oktabr", "1-sentabr", "2-iyul", "29-avgust"], "1997-yildan nishonlanadi."),
        mcq("Maktabgacha ta'lim vazirligi qachon tuzildi?", ["2017-yil", "1992-yil", "1997-yil", "2009-yil"], "30-sentabrdagi farmon."),
        mcq("Birinchi \"Ta'lim to'g'risida\"gi qonun qachon qabul qilingan?", ["1992-yil 2-iyul", "1991-yil 18-noyabr", "1997-yil 29-avgust", "2004-yil may"], "Gerb qabul qilingan kun bilan bir kunda."),
        mcq("Kollej tizimining asosiy kamchiligi nima edi?", ["Bitiruvchilar ish topishi qiyin bo'lgan", "Bino yo'q edi", "Hamma chet elga ketgan", "Darslar faqat kechqurun bo'lgan"], "Shu sabab 10-sinflar qaytarildi."),
    ], terms=[
        ("Akademik litsey", "fanlar chuqur o'qitiladigan o'rta maxsus o'quv yurti"),
        ("Kasb-hunar kolleji", "o'rta ta'lim bilan birga kasb beradigan o'quv yurti"),
        ("Uzluksiz ta'lim", "bog'chadan malaka oshirishgacha bog'langan ta'lim tizimi"),
    ], dates=[
        ("1992-yil 2-iyul", "birinchi ta'lim qonuni"),
        ("1997-yil 29-avgust", "Kadrlar tayyorlash milliy dasturi"),
        ("2009-yil", "12 yillik majburiy ta'lim"),
        ("2017-yil", "11 yillik ta'limga qaytildi"),
    ]),

    topic(11, "Oliy ta'lim va undan keyingi ta'lim", TEXT[11], [
        tf("Davlat test markazi 1994-yilda tuzilgan.", "T", "Shundan keyin test hamma joyda joriy qilingan."),
        tf("Bakalavriat ikki yil davom etadi.", "F", "To'rt yil; ikki yil — magistratura."),
        tf("Vestminster universiteti Toshkentda 2002-yilda ochilgan.", "T", "Buyuk Britaniya oliygohi."),
        tf("Sirtqi ta'lim 2017-yilda tugatilgan.", "F", "Aksincha, qayta tiklangan."),
        mcq("2017-yildan doktoranturaning birinchi bosqichida qaysi daraja beriladi?", ["PhD", "DSc", "Bakalavr", "Professor"], "Falsafa doktori."),
        mcq("Kontrakt asosida o'qish qachon boshlandi?", ["1996-yil", "1992-yil", "2002-yil", "2017-yil"], "Shartnoma to'lovi."),
        mcq("Inha universiteti qaysi davlatniki?", ["Koreya Respublikasi", "Italiya", "Singapur", "Rossiya"], "Axborot texnologiyalari o'qitiladi."),
        mcq("1992-yilda viloyat universitetlari nima asosida tuzildi?", ["Pedagogika institutlari", "Kollejlar", "Zavodlar", "Harbiy bilim yurtlari"], "Andijon, Buxoro, Termiz va boshqalar."),
    ], terms=[
        ("Bakalavr", "oliy ta'limning birinchi bosqichini tugatgan mutaxassis"),
        ("Magistr", "bakalavriatdan keyingi ikki yillik bosqich darajasi"),
        ("Dissertatsiya", "ilmiy daraja olish uchun himoya qilinadigan ish"),
    ], dates=[
        ("1994-yil", "Davlat test markazi"),
        ("2002-yil", "Vestminster universiteti"),
        ("2017-yil 1-iyul", "ikki bosqichli doktorantura"),
    ]),
]
