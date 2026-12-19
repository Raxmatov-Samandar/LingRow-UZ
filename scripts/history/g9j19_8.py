"""9-sinf «Jahon tarixi» (2019) — 33–34-mavzular (Afrika). Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Mahdiylar davlati 1889-yilda emas, 1898-yilda (Omdurman jangi) tor-mor etilgan. Xartum 1885-yil yanvarda olingan.
- Gambiya, Syerra-Leone, Oltin Qirg'oq, Nigeriya — Fransiyaning emas, Britaniyaning mustamlakalari.
- Kongo avval qirol Leopold II ning shaxsiy mulki (1885), 1908-yildan Belgiya mustamlakasi.
- Zuluslar 20 ming inglizni emas, 1879-yil yanvarda Isandlvana yonida mingdan ortiq askarni qirgan.
- Namalardan 140 ming kishi qirilgani noto'g'ri: gererolarning ko'pchiligi va namalarning yarmiga yaqini (o'n minglab) halok bo'lgan.
- Berlin konferensiyasi (1884–1885) darslikda yo'q — qo'shildi.
"""
from helpers import mcq, tf, topic

CHAPTER = "VI bob. XIX asr oxiri – XX asr boshlarida Afrika mamlakatlari"

TEXT = {
    33: [
        "## Misr: \"Misr misrliklarniki\"",
        "Suvaysh kanali qarzlari sabab Misr moliyasi Britaniya va Fransiya nazoratiga o'tdi. Jamoliddin al-Afg'oniy musulmonlarni birlashishga va konstitutsiyaga chaqirdi. Vatanparvarlar \"Misr misrliklarniki\" shiori ostida kurashdi, harakatga polkovnik Ahmad Orabi boshchilik qildi. 1882-yilda ingliz floti Iskandariyani to'pga tutdi, qo'shin Qohirani egalladi. Orabi surgun qilindi, Misr amalda Britaniya mustamlakasiga aylandi. 1888-yilgi xalqaro bitim Suvaysh kanalini barcha davlat kemalari uchun ochiq deb e'lon qildi.",
        "## Sudanda mahdiylar davlati",
        "1881-yilda Muhammad Ahmad o'zini Mahdiy deb e'lon qilib, Misr va yevropaliklar zulmiga qarshi qo'zg'olon boshladi. 1885-yilda qo'zg'olonchilar Xartumni olib, general Gordon qo'shinini yengdi. Mustaqil davlat tuzildi, Mahdiy vafotidan so'ng uni xalifa Abdulloh boshqardi. 1898-yilda Omdurman jangida inglizlar pulemyot va to'plar yordamida uni tor-mor etdi.",
        "## Fransiya va Italiya bosqini",
        "Fransiya 1881-yilda Tunisni, 1912-yilda Marokashni o'z protektoratiga aylantirdi; Marokashning kichik qismi Ispaniyaga tegdi. Jazoirda unumdor yerlar fransuz ko'chmanchilariga berildi, mahalliy aholi kamsituvchi qonunlarga bo'ysunardi. \"Yosh jazoirliklar\" teng huquq talab qildi. 1911–1912-yillarda Italiya Liviyani Usmonlilardan tortib oldi. Shunday qilib, Birinchi jahon urushi arafasida butun Shimoliy Afrika Yevropa davlatlari qo'l ostida edi.",
    ],
    34: [
        "## Afrikaning bo'lib olinishi",
        "Olmos va oltin konlari topilgach, Yevropa davlatlari qit'aga yopirildi. 1884–1885-yillarda Berlin konferensiyasi mustamlakalarni bo'lish qoidalarini belgiladi, afrikaliklarning fikri so'ralmadi. Fransiya G'arbiy Afrikani, Britaniya Nigeriya, Uganda va Janubni, Germaniya Togo, Kamerun, Sharqiy va Janubi-G'arbiy Afrikani, Portugaliya Angola va Mozambikni egalladi. Kongo Belgiya qiroli Leopold II mulkiga aylandi, aholi kauchuk yig'ishga shafqatsiz majburlandi.",
        "## Janubiy Afrika",
        "Ingliz sarmoyadori Sesil Rods olmos va oltin konlarini qo'lga kiritib, Keyptaundan Qohiragacha ingliz mulki bo'lishini orzu qildi. 1899–1902-yillardagi urushdan keyin Bur respublikalari bosib olindi, 1910-yilda Janubiy Afrika Ittifoqi tuzildi.",
        "## Qarshilik",
        "Samori Ture G'arbiy Afrikada fransuzlarga uzoq qarshilik ko'rsatdi. Zulus hukmdori Ketchvayo 1879-yilda ingliz qo'shinini bir jangda yengdi, lekin oxirida mag'lub bo'ldi. Janubi-G'arbiy Afrikada gerero va nama xalqlari 1904–1908-yillarda nemislarga qarshi qo'zg'oldi; Samuel Magarero va Xendrik Vitboy yetakchi edi. Germaniya qo'shini ularning katta qismini qirib tashladi. Bu XX asrning birinchi genotsidi deb ataladi.",
        "## Efiopiya va Madagaskar",
        "1896-yilda Madagaskar Fransiya mustamlakasi bo'ldi. Efiopiya esa Menelik II boshchiligida Aduada Italiyani yengib, mustaqilligini saqladi. Undan tashqari faqat Liberiya mustaqil qoldi.",
    ],
}

TOPICS = [
    topic(33, "Shimoliy Afrika mamlakatlari", TEXT[33], [
        tf("1882-yilda Britaniya Misrni egallagan.", "T", "Orabi qo'shini yengilgan."),
        tf("Mahdiylar Xartumni qo'lga kiritgan.", "T", "1885-yilda."),
        tf("Marokash 1912-yilda Fransiya protektorati bo'lgan.", "T", "Bir qismi Ispaniyaga tegdi."),
        tf("Suvaysh kanali faqat ingliz kemalari uchun ochiq edi.", "F", "1888-yilgi bitim uni hammaga ochiq qilgan."),
        mcq("Misr vatanparvar qo'shiniga kim boshchilik qilgan?", ["Ahmad Orabi", "Muhammad Ali", "Gordon", "Abdulqodir"], "Seylonga surgun qilingan."),
        mcq("Sudan qo'zg'oloni rahbari kim?", ["Muhammad Ahmad", "Jamoliddin al-Afg'oniy", "Samori Ture", "Menelik II"], "O'zini Mahdiy deb e'lon qilgan."),
        mcq("Mahdiylar davlati qaysi jangda yengildi?", ["Omdurman", "Adua", "Susima", "Mayvand"], "1898-yilda."),
        mcq("Liviyani kim bosib oldi?", ["Italiya", "Fransiya", "Britaniya", "Germaniya"], "1911–1912-yillarda."),
    ], terms=[
        ("Mahdiy", "oxirzamonda keladigan adolatli rahbar haqidagi tushuncha"),
        ("Protektorat", "kuchli davlat himoyasidagi qaram davlat"),
        ("Xadiv", "Misr hukmdori unvoni"),
    ], dates=[
        ("1882-yil", "Britaniya Misrni egalladi"),
        ("1881–1898-yillar", "Sudanda mahdiylar harakati"),
        ("1912-yil", "Marokash protektorati"),
    ], people=[
        ("Ahmad Orabi", "Misr polkovnigi, vatanparvar"),
        ("Jamoliddin al-Afg'oniy", "musulmonlarni birlikka chaqirgan mutafakkir"),
        ("Muhammad Ahmad", "Mahdiy"),
    ]),

    topic(34, "Tropik va Janubiy Afrika mamlakatlari", TEXT[34], [
        tf("Berlin konferensiyasida afrikaliklar ishtirok etmagan.", "T", "Yevropa davlatlari qaror qilgan."),
        tf("Efiopiya o'z mustaqilligini saqlab qolgan.", "T", "1896-yilda Italiyani yenggan."),
        tf("Nigeriya Germaniya mustamlakasi edi.", "F", "U Britaniya mustamlakasi edi."),
        tf("Gerero va nama xalqlari nemislarga qarshi qo'zg'olgan.", "T", "1904–1908-yillarda."),
        mcq("\"Keyptaundan Qohiragacha\" g'oyasi kimniki edi?", ["Sesil Rods", "Leopold II", "Gordon", "Ketchvayo"], "Olmos konlari egasi."),
        mcq("Kongo kimning mulkiga aylangan?", ["Leopold II", "Viktoriya", "Vilgelm II", "Menelik II"], "Belgiya qiroli."),
        mcq("Zuluslarga kim boshchilik qilgan?", ["Ketchvayo", "Samori Ture", "Vitboy", "Magarero"], "1879-yilgi urushda."),
        mcq("Janubiy Afrika Ittifoqi qachon tuzildi?", ["1910-yil", "1884-yil", "1896-yil", "1902-yil"], "To'rt mustamlaka birlashtirildi."),
    ], terms=[
        ("Genotsid", "xalqni ataylab qirib tashlash"),
        ("Tropik Afrika", "Sahroi Kabirdan janubdagi issiq iqlimli Afrika"),
    ], dates=[
        ("1884–1885-yillar", "Berlin konferensiyasi"),
        ("1896-yil", "Adua jangi"),
        ("1904–1908-yillar", "gerero va nama qo'zg'olonlari"),
    ], people=[
        ("Sesil Rods", "ingliz sarmoyadori va siyosatchisi"),
        ("Ketchvayo", "zuluslar hukmdori"),
        ("Menelik II", "Efiopiya imperatori"),
        ("Samori Ture", "G'arbiy Afrika qarshilik rahbari"),
    ]),
]
