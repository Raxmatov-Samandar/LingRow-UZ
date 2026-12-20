"""8-sinf «Jahon tarixi» (2019) — V bob, 30–32-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Usmoniylarda 1839-yilda Tanzimat islohotlari boshlangan (darslikda islohotlar amalga oshmagan deyilgan).
- Abdulqodir 1847-yilda halok bo'lmagan, taslim bo'lib, keyin Damashqda yashagan.
- Efiopiya imperatori Kassa (Tevodros II) hokimiyati 1868-yilda qulagan (darslikda 1867).
"""
from helpers import mcq, tf, topic

CHAPTER = "V bob. 1800–1870-yillarda Osiyo va Afrika mamlakatlari"

TEXT = {
    30: [
        "## Davlat tuzumi",
        "XIX asrda Usmoniylar imperiyasi mutlaq monarxiya bo'lib qoldi, sulton hokimiyati hech narsa bilan cheklanmagandi. 1839-yilda Tanzimat deb atalgan islohotlar boshlandi, biroq mutaassib ruhoniylar qarshiligi va chet davlatlar aralashuvi tufayli ular kutilgan natijani bermadi.",
        "## Sharq masalasi",
        "Yevropa davlatlarining zaiflashgan imperiya yerlarini bo'lib olish uchun kurashi \"Sharq masalasi\" deb ataladi. Britaniya va Fransiya Turkiyani o'z ta'sirida saqlamoqchi edi. Rossiya Bolqonda mustahkamlanib, Bosfor va Dardanell bo'g'ozlarini egallashga intildi. 1827-yilda uch davlat Gretsiyaga muxtoriyat berish haqida kelishdi, 1830-yilda Fransiya Jazoirni bosib oldi.",
        "## Muhammad Ali",
        "Misr hukmdori Muhammad Ali sultonga bosh ko'tarib, qo'shinini tor-mor etdi va Istanbulga yaqinlashdi. Kuchli qo'shnidan kuchsiz sultonni afzal ko'rgan Rossiya Turkiyaga yordam berdi. 1840-yilda Muhammad Ali Misr va Sudanni meros qilib qoldirish huquqini oldi.",
        "## Qrim urushi",
        "Nikolay I sultondan imperiyadagi pravoslavlarga homiylik huquqini talab qildi, rad javobidan keyin 1853-yilda urush boshlandi. Britaniya va Fransiya Turkiya tomonida turib, Rossiyani yengdi. Urush 1856-yilgi Parij shartnomasi bilan tugadi.",
        "## Yarimmustamlaka",
        "G'alaba Turkiyani kuchaytirmadi. Chet elliklar yer va mulk sotib olish huquqini, korxonalar uchun konsessiyalar oldi. Davlat qarzi ko'payib, siyosat kreditorlarga bog'liq bo'ldi. Bir paytlar uch qit'ani egallagan imperiya Yevropaning yarimmustamlakasiga aylandi.",
    ],
    31: [
        "## Eron tuzumi va urushlar",
        "XIX asrda Eronda mutlaq monarxiya saqlanib, viloyatlarni beklarbegilar boshqarardi. 1826–1828-yillarda Rossiya bilan urushda yengilgan Eron Kavkazdan voz kechdi. Britaniya bundan foydalanib, savdo imtiyozlarini oldi va bozorni o'z mollari bilan to'ldirdi. Dehqon va hunarmandlar xonavayron bo'ldi, mansablar ochiq sotila boshladi.",
        "## Bobiylar qo'zg'oloni",
        "1848-yilda shoh zulmiga qarshi qo'zg'olon boshlandi. Uning ishtirokchilari Bob — \"eshik\" taxallusini olgan Ali Muhammad ta'limotiga ergashardi. Asosan hunarmand, mayda savdogar va kambag'allar qatnashgan harakat bostirildi, Ali Muhammad qatl etildi. 1856-yilda Eron Hirotni oldi, ammo Britaniyadan yengilib, 1857-yilgi Parij shartnomasi bo'yicha undan voz kechdi.",
        "## Afg'onistonning tashkil topishi",
        "1709-yilda afg'onlar Qandahorda Eronga qarshi qo'zg'oldi. Nodirshoh o'ldirilgach, 1747-yilda qabila xonlari jirg'asi Ahmadxonni shoh deb sayladi. U mamlakatni birlashtirib, \"Durri durron\" unvonini oldi va durroniylar sulolasiga asos soldi.",
        "## Do'st Muhammadxon",
        "Vorislar kurashidan so'ng 1826-yilda Kobulda hokimiyat barakzaylardan bo'lgan Do'st Muhammadxon qo'liga o'tdi. U Afg'onistonni kuchli va yagona davlatga aylantirishga intildi.",
        "## Inglizlar bilan urush",
        "1838-yilda Britaniya Afg'onistonga bostirib kirib, taxtga durroniylardan Shujuni o'tqazdi. Biroq Kobul aholisi qo'zg'oldi, unga Do'st Muhammadning o'g'li Akbar boshchilik qildi. 1842-yilda inglizlar chiqib ketishga majbur bo'ldi. Afg'oniston mustaqilligini saqladi, ammo taraqqiyotda orqada qoldi.",
    ],
    32: [
        "## Qit'adagi holat",
        "XIX asrda Afrika xalqlari turli taraqqiyot bosqichida yashardi. Misr, Efiopiya, Marokash, Tunis va Madagaskarda feodal davlatlar mavjud bo'lsa, ayrim qabilalar ovchilik va termachilik bilan kun ko'rardi. Qul savdosi asr o'rtalarigacha davom etib, qit'adan millionlab odam olib ketildi.",
        "## Liberiya",
        "1821-yilda AQSHda ozod qilingan qora tanlilarni joylashtirish uchun G'arbiy Afrikada yer sotib olindi va Monroviya shahriga asos solindi. 1847-yilda bu yerda mustaqil Liberiya respublikasi e'lon qilindi. U Britaniya va Fransiya raqobatidan foydalanib, ozodligini saqladi.",
        "## Efiopiya",
        "Tarqoq knyazliklarni kichik yer egasining o'g'li Kassa birlashtirdi va 1855-yilda imperator bo'ldi. U kuchli qo'shin tuzib, feodallarning alohida qo'shin saqlashini taqiqladi. Islohotlari cherkov va zodagonlar qarshiligiga uchradi, 1868-yilda Britaniya aralashuvi bilan hokimiyati quladi. Shunga qaramay Efiopiya mustaqil qoldi.",
        "## Janubiy Afrika",
        "XIX asr boshida Britaniya Kap koloniyasini egalladi. U yerdagi gollandlarning avlodlari — burlar ichkariga ko'chib, Oranj Respublikasi va Transvaalni tuzdi. Ular mahalliy aholiga shafqatsiz munosabatda bo'ldi.",
        "## Jazoir",
        "1830-yilda Fransiya Jazoirni bosib oldi. Xalq kurashiga Abdulqodir boshchilik qildi. 1847-yilda uning qo'shini qurshab olindi va o'zi taslim bo'ldi, lekin qarshilik to'xtamadi. Afrikaning ichki hududlari 1870-yillarda ham yevropaliklarga deyarli noma'lum edi; qit'ani to'la bo'lib olish XX asr boshida tugadi.",
    ],
}

TOPICS = [
    topic(30, "1800–1870-yillarda Usmoniylar imperiyasi", TEXT[30], [
        tf("Qrim urushi 1853–1856-yillarda bo'ldi.", "T", "Parij shartnomasi bilan tugadi."),
        tf("Qrim urushida Britaniya Rossiya tomonida turdi.", "F", "Britaniya va Fransiya Turkiyani qo'lladi."),
        tf("Muhammad Ali sulton qo'shinidan yengildi.", "F", "U sulton qo'shinini tor-mor etdi."),
        tf("Turkiyaning chet elga qarzi 200 million frank edi.", "N", "Matnda qarz miqdori yo'q."),
        mcq("\"Sharq masalasi\" nima?", ["Usmoniylar yerlarini bo'lib olish uchun kurash", "Xitoy savdosi", "Hindiston qo'zg'oloni", "Yaponiya islohoti"], "Yevropa davlatlari o'zaro raqobat qilgan."),
        mcq("Fransiya Jazoirni qachon bosib oldi?", ["1830-yilda", "1827-yilda", "1840-yilda", "1856-yilda"], "Imperiya zaiflashganda."),
        mcq("Rossiya qaysi bo'g'ozlarga intilgan?", ["Bosfor va Dardanell", "Gibraltar", "Bering", "Magellan"], "Ular Qora dengizdan chiqish yo'li."),
        mcq("Muhammad Ali 1840-yilda nimani qo'lga kiritdi?", ["Misr va Sudanni meros qoldirish huquqini", "Istanbulni", "Gretsiyani", "sulton unvonini"], "Uning sulolasi Misrni boshqardi."),
    ], terms=[("Sharq masalasi", "Usmoniylar yerlari uchun xalqaro kurash"), ("Konsessiya", "davlat mulkini chet el kapitaliga vaqtincha berish shartnomasi"), ("Tanzimat", "1839-yilda boshlangan islohotlar")],
        dates=[("1830", "Fransiya Jazoirni egalladi"), ("1840", "Muhammad Ali meros huquqini oldi"), ("1853–1856", "Qrim urushi")],
        people=[("Muhammad Ali", "Misr hukmdori"), ("Nikolay I", "Rossiya imperatori")]),
    topic(31, "1800–1870-yillarda Eron va Afg'oniston", TEXT[31], [
        tf("Bobiylar qo'zg'oloni 1848-yilda boshlandi.", "T", "Unga Ali Muhammad ta'limoti asos bo'ldi."),
        tf("Eron Rossiya bilan urushda Kavkazni saqlab qoldi.", "F", "U Kavkazdan voz kechdi."),
        tf("Birinchi ingliz-afg'on urushi Britaniya g'alabasi bilan tugadi.", "F", "Inglizlar 1842-yilda chiqib ketdi."),
        tf("Kobuldan chekingan inglizlar 16 ming kishi edi.", "N", "Matnda son yo'q."),
        mcq("Durroniylar sulolasiga kim asos soldi?", ["Ahmadxon", "Do'st Muhammadxon", "Nodirshoh", "Mir Mahmud"], "1747-yilda shoh saylangan."),
        mcq("Eron 1857-yilda qaysi shaharga da'vodan voz kechdi?", ["Hirotga", "Kobulga", "Tabrizga", "Isfahonga"], "Parij shartnomasiga ko'ra."),
        mcq("\"Bob\" so'zi nimani anglatadi?", ["eshik", "nur", "shoh", "kengash"], "Haqiqat eshigi ma'nosida."),
        mcq("Jirg'a nima?", ["qabila sardorlari kengashi", "harbiy soliq", "saroy tabibi", "savdo boji"], "Muhim masalalarni hal etuvchi yig'in."),
    ], terms=[("Jirg'a", "afg'on qabilalari kengashi"), ("Beklarbegi", "Eronda viloyat hokimi"), ("Durri durron", "\"javohirlar javohiri\" unvoni")],
        dates=[("1747", "Afg'oniston davlati tashkil topdi"), ("1826", "Do'st Muhammadxon hokimiyatga keldi"), ("1838–1842", "birinchi ingliz-afg'on urushi"), ("1848", "bobiylar qo'zg'oloni")],
        people=[("Ali Muhammad (Bob)", "bobiylik asoschisi"), ("Ahmadxon", "Afg'onistonning birinchi shohi"), ("Do'st Muhammadxon", "Afg'oniston amiri")]),
    topic(32, "1800–1870-yillarda Afrika xalqlari", TEXT[32], [
        tf("Liberiya 1847-yilda mustaqil respublika deb e'lon qilindi.", "T", "Uni AQSHdan kelgan sobiq qullar tuzdi."),
        tf("Efiopiya XIX asrda Britaniya mustamlakasiga aylandi.", "F", "U mustaqil qoldi."),
        tf("Burlar Afrikaning tub aholisi edi.", "F", "Ular gollandlarning avlodlari."),
        tf("Abdulqodir qo'shinida 50 ming askar bo'lgan.", "N", "Matnda askarlar soni yo'q."),
        mcq("Jazoir xalqining kurashiga kim boshchilik qildi?", ["Abdulqodir", "Kassa", "Muhammad Ali", "Xayriddin"], "Fransuz istilosiga qarshi."),
        mcq("Burlar qaysi davlatlarni tuzdi?", ["Oranj Respublikasi va Transvaal", "Liberiya va Gana", "Mali va Sudan", "Angola va Mozambik"], "Kap koloniyasidan ko'chib borib."),
        mcq("Efiopiyani birlashtirgan imperator kim?", ["Kassa", "Abdulqodir", "Monro", "Akbar"], "1855-yilda imperator bo'ldi."),
        mcq("Liberiya poytaxti qanday ataladi?", ["Monroviya", "Kalkutta", "Tripoli", "Kap"], "AQSH prezidenti Monro nomidan."),
    ], terms=[("Burlar", "Janubiy Afrikadagi yevropalik ko'chmanchilar avlodi")],
        dates=[("1830", "Fransiya Jazoirni bosib oldi"), ("1847", "Liberiya mustaqilligi"), ("1855", "Kassa imperator bo'ldi")],
        people=[("Abdulqodir", "Jazoir ozodlik kurashi yo'lboshchisi"), ("Kassa", "Efiopiya imperatori")]),
]
