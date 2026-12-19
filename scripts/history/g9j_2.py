"""9-sinf «Jahon tarixi» (2024) — 5–9-mavzular. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- 1716-yilgi qonun parlament muddatini olti emas, yetti yil qilib belgilagan.
- Villem van Oranyeni 1688-yilda bir guruh zodagonlar taklif qilgan; 1689-yilda parlament Huquqlar to'g'risidagi billni qabul qilgan.
- Luddchilar harakati asosan 1811–1816-yillarda bo'lgan; mashina buzganlik uchun o'lim jazosi qonuni — 1812-yil.
- Shimoliy Amerikada 13 ta shtat emas, 13 ta mustamlaka bo'lgan (XVIII asr 60-yillari).
- "Davlat — bu men" iborasini Lyudovik XIV aytgani isbotlanmagan — "unga nisbat beriladi" deyildi.
- Fransiya aholisi 1710-yilda 16–17 mln ga tushgani haqidagi raqam bahsli — tushirildi.
- Qirol 1792-yil avgustda ag'darilgan, Valmi jangi 20-sentabr, respublika 21–22-sentabr.
- Robespyer 27-iyulda hibsga olinib, 28-iyulda qatl etilgan.
- 1683-yilda Vena yonidagi g'alabada polyak qiroli Yan Sobeskiy qo'shini hal qiluvchi rol o'ynagan.
"""
from helpers import mcq, tf, topic

CHAPTER = "II bob. XVI–XVIII asrlarda Yevropa va Amerika mamlakatlari"

TEXT = {
    5: [
        "## Tyudorlar davri",
        "XVI asrda Angliyada absolyutizm — qirolning cheklanmagan hokimiyati shakllandi. Genrix VIII Tyudor cherkovni ham, parlamentni ham o'ziga bo'ysundirdi. Yelizaveta I (1558–1603) davrida mamlakat kuchli dengiz davlatiga aylandi: 1588-yilda Ispaniyaning \"Yengilmas armada\"si yengildi. 1607-yilda Amerikada birinchi ingliz manzilgohi — Virjiniyadagi Jeymstaun barpo etildi.",
        "## Inqilob sabablari",
        "1603-yilda taxtga Styuartlar sulolasi keldi. Savdogar va yangi zodagonlar erkin tadbirkorlikni istar, qirollar esa eski tartib va monopoliyalarni himoya qilardi. Cherkovni hashamatdan tozalashni talab qilgan puritanlar ta'qib qilindi. Karl I parlamentni tarqatib, mamlakatni yakka o'zi boshqardi. Xazina bo'shab, Shotlandiya bilan urush boshlangach, u 1640-yilda parlamentni chaqirishga majbur bo'ldi. Bu \"Uzoq muddatli parlament\" inqilobni boshlab berdi.",
        "## Fuqarolar urushi va respublika",
        "1642-yilda qirol tarafdorlari — kavalerlar va parlament tarafdorlari — \"dumaloq boshlar\" o'rtasida urush boshlandi. Parlamentga Oliver Kromvel otliqlari g'alaba keltirdi. 1649-yil yanvarda Karl I qatl etildi, may oyida Angliya respublika deb e'lon qilindi. Kromvel Irlandiya va Shotlandiyani bo'ysundirdi, 1653–1658-yillarda esa protektor sifatida yakka hukmronlik qildi.",
        "## \"Shonli inqilob\"",
        "1660-yilda monarxiya tiklanib, Karl II taxtga chiqdi. Uning vorisi Yakov II katoliklikni tiklamoqchi bo'lgach, 1688-yilda ag'darildi va taxt Villem van Oranyega berildi. Parlament 1689-yilda qirol hokimiyatini qonun bilan chekladi. Angliya konstitutsiyaviy monarxiyaga aylandi: muhim masalalarni endi parlament hal qilardi.",
    ],
    6: [
        "## Parlament va hukumat",
        "\"Shonli inqilob\"dan keyin hokimiyat ikki palatali parlament qo'lida jamlandi. Unda qirol huquqlarini yoqlovchi torilar va islohot tarafdori viglar bahslashardi. 1707-yilda Angliya va Shotlandiya uniya tuzib, Buyuk Britaniya paydo bo'ldi. Gannoverlik qirollar davrida parlamentda ko'pchilikni olgan partiya hukumat — Ministrlar kabinetini tuzishi odatga aylandi. Qirol taxtda o'tirar, lekin mamlakatni boshqarmasdi.",
        "## Mustamlaka imperiyasi",
        "Britaniyaning bosh raqibi Fransiya edi. Ispan taxti uchun urushni tugatgan Utrext sulhi (1713) unga Gibraltarni va ispan mustamlakalariga qul yetkazib berish huquqini berdi. Yetti yillik urushdan so'ng, 1763-yilda Kanada inglizlarga o'tdi, Hindistonda \"Ost Indiya\" kompaniyasi Bengaliyani egalladi. Shimoliy Amerikada 13 ta mustamlaka, Karib orollari ham inglizlarniki edi.",
        "## Sanoat to'ntarishi",
        "Qishloqda yer yirik mulkdorlar qo'lida to'planib, yersiz dehqonlar shaharga ishchi bo'lib bordi. Savdo va qul savdosidan katta mablag' yig'ildi. Shu sharoitda XVIII asr o'rtalarida manufakturadan mashinali fabrikaga o'tish — sanoat to'ntarishi boshlandi. U to'qimachilikdan boshlandi: 1733-yilda Jon Key to'quv mokisini takomillashtirdi, 1765-yilda Jeyms Xargrivs \"Jenni\" yigiruv mashinasini, keyin Edmund Kartrayt mexanik to'quv dastgohini yaratdi. Jeyms Uattning bug' mashinasi fabrikalarni daryodan uzoqda ham qurish imkonini berdi.",
        "## Luddchilar",
        "Mashinalar tufayli ishsiz qolgan yoki maoshi kamaygan ishchilar dastgohlarni buza boshladi. Ular afsonaviy Ned Ludd nomidan luddchilar deb ataldi. 1812-yilda parlament mashina buzganlik uchun o'lim jazosini belgiladi. XVIII asr oxirida Britaniya dunyoning birinchi sanoat mamlakatiga aylangan edi.",
    ],
    7: [
        "## Absolyutizmning mustahkamlanishi",
        "Genrix IV davrida Fransiya iqtisodiyoti tiklandi: soliqlar kamaytirildi, manufakturalar qo'llab-quvvatlandi. Kardinal Rishelyo birinchi ministr bo'lgan 1624–1642-yillarda mutlaq monarxiya uzil-kesil mustahkamlandi: protestant gugenotlar siyosiy mustaqilligidan ayrildi, zodagonlar isyonlari bostirildi.",
        "## \"Qirol-Quyosh\"",
        "Lyudovik XIV besh yoshida taxtga chiqqan, 1661-yildan esa mamlakatni birinchi ministrsiz o'zi boshqardi. Unga \"Davlat — bu men\" degan so'z nisbat beriladi. U parlament huquqlarini chekladi, san'at va me'morchilikka homiylik qildi, ammo ularni o'z shon-shuhratiga xizmat qildirdi. Saroy dabdabasi va urushlar og'ir soliqlar bilan qoplandi. Uzoq urushlar, ocharchilik va kasalliklar ko'plab odamlarning umriga zomin bo'ldi.",
        "## Qishloq va sanoat",
        "Fransiyada feodal munosabatlar mustahkam edi. Burjuaziya boyligini sanoatga emas, ko'pincha unvon, lavozim va yer sotib olishga sarflardi. Moliya nazoratchisi Jan Batist Kolber manufakturalarni qo'llab-quvvatladi, boj bilan ichki bozorni himoya qildi va mustamlakalarni kengaytirdi.",
        "## XVIII asr",
        "Fransuz kemalari Afrikadan qul, Vest Indiyadan shakar, kofe va paxta tashidi; savdo hajmi bo'yicha Fransiya Angliyadan keyin ikkinchi edi. Yetti yillik urushda (1756–1763) u Kanadani va Hindistondagi yerlarining ko'pini yo'qotdi. Ichki bojxonalar va sexlar bozor rivojiga to'siq bo'ldi. 1778-yilda Fransiya Amerikadagi mustaqillik kurashini qo'llab, Angliya bilan urushga kirdi. Tenglik va hokimiyatni cheklash g'oyalari mamlakatda inqilobga zamin tayyorladi.",
    ],
    8: [
        "## Sabablari",
        "XVIII asr oxirida Fransiya xazinasi bo'sh, qarzi ulkan edi. Aholi uch tabaqaga bo'lingan: ruhoniylar va dvoryanlar deyarli soliq to'lamas, butun yuk uchinchi tabaqa — dehqon, ishchi va burjuaziya zimmasida edi. Monteskyo, Volter va Russo tenglik va erkinlik g'oyalarini yoydi. Hosilsizlik non narxini oshirdi. Lyudovik XVI 1789-yil 5-mayda 175 yildan beri chaqirilmagan General shtatlarni yig'di.",
        "## 1789-yil",
        "Uchinchi tabaqa deputatlari o'zlarini Milliy majlis, keyin Ta'sis majlisi deb e'lon qildi. 14-iyulda parijliklar Bastiliya qal'a-qamoqxonasini egalladi — inqilob boshlandi. \"Inson va fuqaro huquqlari deklaratsiyasi\" qabul qilindi; inqilob shiori \"Ozodlik, Tenglik, Birodarlik\" bo'ldi. 1791-yilgi konstitutsiya qirol hokimiyatini chekladi.",
        "## Respublika va terror",
        "1792-yilda Avstriya va Prussiya bilan urush boshlandi. Avgustda qirol ag'darildi, sentabrda Valmi yonidagi g'alabadan so'ng Konvent respublika e'lon qildi. 1793-yil yanvarda Lyudovik XVI qatl etildi. Hokimiyat Robespyer, Danton va Marat yetakchiligidagi yakobinchilarga o'tdi, ular raqiblarini terror bilan yo'q qildi. 1794-yil iyulda Robespyerning o'zi ag'darilib, gilyotinada qatl etildi.",
        "## Direktoriya va Napoleon",
        "1795-yilgi konstitutsiya hokimiyatni besh kishilik Direktoriyaga berdi. Italiyadagi g'alabalari bilan mashhur bo'lgan general Napoleon Bonapart 1798-yilda Misrga yurish qildi. 1799-yil 9–10-noyabrda (18–19-bryumer) u davlat to'ntarishi qilib, Konsullikni o'rnatdi. Inqilob feodal tartiblarni tugatdi va dunyoga fuqarolar tengligi g'oyasini tarqatdi.",
    ],
    9: [
        "## Tarqoq imperiya",
        "XVI–XVIII asrlarda nemis yerlari Muqaddas Rim imperiyasi tarkibida edi. Imperator odatda Gabsburglardan saylanar, qonunchilik yig'ini reyxstag deb atalardi. O'ttiz yillik urush (1618–1648) Germaniyani vayron qildi. Uni tugatgan Vestfal sulhi tarqoqlikni mustahkamladi: imperiya 250 dan ortiq deyarli mustaqil knyazlik va shahardan iborat bo'lib qoldi, imperator hokimiyati ramziy bo'lib bordi.",
        "## Prussiya va Saksoniya",
        "1701-yilda Prussiya qirollik deb e'lon qilindi. \"Qirol-askar\" laqabli Fridrix Vilgelm I (1713–1740) daromadning katta qismini qattiq intizomli armiyaga sarfladi, Fridrix II davrida qo'shin 200 mingga yetdi. Saksoniya esa armiyani qisqartirib, savdo va madaniyatni rivojlantirdi: Drezden \"Elbadagi Florensiya\", Leypsig \"Kichik Parij\" deb ataldi.",
        "## Iqtisodiy qoloqlik",
        "Yagona bozorning yo'qligi, savdo yo'llarining Atlantikaga ko'chishi va urush talafoti Germaniyani Angliya va Gollandiyadan orqada qoldirdi. Shunga qaramay XVIII asrda manufakturalar ko'paydi: Berlin to'qimachilik markaziga aylandi, Meysenda Yevropadagi birinchi chinni manufakturasi ochildi. Leypsig va Gamburg xalqaro savdo markazlari edi.",
        "## Tashqi ahvol",
        "Fransiya Strasburg va Reyn bo'yidagi yerlarni egalladi. 1683-yilda nemis knyazlari va polyak qiroli Yan Sobeskiyning birlashgan qo'shini Vena yonida Usmoniylarni tor-mor qildi. 1699-yilgi Karlovits sulhi bilan Vengriyaning katta qismi va Transilvaniya Gabsburglarga o'tdi.",
    ],
}

TOPICS = [
    topic(5, "Angliyada qirol hokimiyatining kuchayishi. Absolyutizm", TEXT[5], [
        tf("\"Yengilmas armada\" 1588-yilda mag'lub bo'lgan.", "T", "Yelizaveta I davrida."),
        tf("Kavalerlar parlament tarafdorlari edi.", "F", "Ular qirol tarafida bo'lgan."),
        tf("Karl I 1649-yilda qatl etilgan.", "T", "Keyin respublika e'lon qilindi."),
        tf("\"Shonli inqilob\"dan keyin qirol cheklanmagan hokimiyat oldi.", "F", "Hokimiyati parlament tomonidan cheklandi."),
        mcq("1653–1658-yillarda Angliyani protektor sifatida kim boshqargan?", ["Oliver Kromvel", "Karl II", "Yakov II", "Villem van Oranye"], "Parlament armiyasi sarkardasi."),
        mcq("\"Uzoq muddatli parlament\" qachon yig'ilgan?", ["1640-yil", "1603-yil", "1660-yil", "1688-yil"], "Inqilob boshlanishi."),
        mcq("Tyudorlardan keyin qaysi sulola taxtga keldi?", ["Styuartlar", "Gannoverlar", "Yorklar", "Vindzorlar"], "1603-yilda."),
        mcq("1688-yilda qaysi qirol ag'darildi?", ["Yakov II", "Karl I", "Karl II", "Genrix VIII"], "U katoliklikni tiklamoqchi edi."),
    ], terms=[
        ("Absolyutizm", "hukmdorning cheklanmagan hokimiyati"),
        ("Puritanlar", "cherkovni soddalashtirish tarafdorlari"),
        ("Konstitutsiyaviy monarxiya", "qonun bilan cheklangan monarxiya"),
    ], dates=[
        ("1588-yil", "\"Yengilmas armada\" mag'lubiyati"),
        ("1640-yil", "inqilob boshlanishi"),
        ("1649-yil", "Karl I qatli, respublika"),
        ("1688-yil", "\"Shonli inqilob\""),
    ], people=[
        ("Yelizaveta I", "Tyudorlarning so'nggi qirolichasi"),
        ("Karl I", "qatl etilgan ingliz qiroli"),
        ("Oliver Kromvel", "parlament sarkardasi, lord-protektor"),
    ]),

    topic(6, "Buyuk Britaniya: imperiya quyoshining porlashi", TEXT[6], [
        tf("Buyuk Britaniya 1707-yilgi uniya bilan paydo bo'lgan.", "T", "Angliya va Shotlandiya birlashdi."),
        tf("Sanoat to'ntarishi metallurgiyadan boshlangan.", "F", "U to'qimachilikdan boshlangan."),
        tf("Luddchilar mashinalarni buzgan.", "T", "Ular ishsizlikda mashinalarni ayblagan."),
        tf("Kanada 1763-yilda Fransiyaga o'tgan.", "F", "Aksincha, inglizlarga o'tgan."),
        mcq("\"Jenni\" yigiruv mashinasini kim yaratgan?", ["Jeyms Xargrivs", "Jeyms Uatt", "Edmund Kartrayt", "Jon Key"], "1765-yilda."),
        mcq("Universal bug' mashinasini kim yaratgan?", ["Jeyms Uatt", "Jon Key", "Ned Ludd", "Jeyms Xargrivs"], "Fabrika daryoga bog'liq bo'lmay qoldi."),
        mcq("Parlamentda islohot tarafdorlari qanday atalgan?", ["Viglar", "Torilar", "Kavalerlar", "Puritanlar"], "Torilar esa qirol huquqlarini yoqlagan."),
        mcq("Sanoat to'ntarishi nima?", ["Manufakturadan mashinali fabrikaga o'tish", "Ishchilar qo'zg'oloni", "Yerlarni bo'lib berish", "Yangi mustamlaka ochish"], "XVIII asr o'rtalarida boshlangan."),
    ], terms=[
        ("Uniya", "davlatlar ittifoqi"),
        ("Fabrika", "mashinalar ishlatiladigan korxona"),
        ("Luddchilar", "mashinalarni buzgan ishchilar"),
    ], dates=[
        ("1707-yil", "Angliya–Shotlandiya uniyasi"),
        ("1713-yil", "Utrext sulhi"),
        ("1763-yil", "Kanada Britaniyaga o'tdi"),
        ("1765-yil", "\"Jenni\" mashinasi"),
    ], people=[
        ("Jeyms Xargrivs", "\"Jenni\" ixtirochisi"),
        ("Edmund Kartrayt", "mexanik to'quv dastgohi ixtirochisi"),
        ("Jeyms Uatt", "universal bug' mashinasi yaratuvchisi"),
    ]),

    topic(7, "“Davlat – bu men!”: Fransiyada mutlaq monarxiya", TEXT[7], [
        tf("Lyudovik XIV 1661-yildan mamlakatni birinchi ministrsiz boshqargan.", "T", "Bu vazifani o'ziga oldi."),
        tf("Gugenotlar fransuz katoliklari edi.", "F", "Ular protestantlar (kalvinistlar)."),
        tf("Kolber manufakturalarni qo'llab-quvvatlagan.", "T", "U moliya bosh nazoratchisi edi."),
        tf("Yetti yillik urush Fransiyaga Kanadani olib bergan.", "F", "Fransiya Kanadadan ayrilgan."),
        mcq("1624–1642-yillarda Fransiyaning birinchi ministri kim edi?", ["Kardinal Rishelyo", "Jan Batist Kolber", "Genrix IV", "Volter"], "U absolyutizmni mustahkamladi."),
        mcq("\"Qirol-Quyosh\" deb kim atalgan?", ["Lyudovik XIV", "Lyudovik XVI", "Genrix IV", "Karl I"], "72 yil taxtda bo'lgan."),
        mcq("Fransuz burjuaziyasi boyligini ko'pincha nimaga sarflagan?", ["Unvon va yer sotib olishga", "Fabrikalar qurishga", "Armiya tuzishga", "Maktablar ochishga"], "Shu sababli sanoat sekin o'sgan."),
        mcq("Yetti yillik urush qaysi yillarda bo'lgan?", ["1756–1763", "1618–1648", "1701–1714", "1789–1799"], "Fransiya mustamlakalarini yo'qotdi."),
    ], terms=[
        ("Gugenotlar", "fransuz protestantlari"),
        ("Proteksionizm", "boj orqali ichki bozorni himoyalash"),
        ("Dvoryan", "imtiyozli zodagon"),
    ], dates=[
        ("1624–1642-yillar", "Rishelyo birinchi ministr"),
        ("1661-yil", "Lyudovik XIV ning yakka boshqaruvi"),
        ("1756–1763-yillar", "Yetti yillik urush"),
        ("1778-yil", "Fransiya–Amerika ittifoqi"),
    ], people=[
        ("Lyudovik XIV", "\"Qirol-Quyosh\" (1643–1715)"),
        ("Rishelyo", "kardinal, birinchi ministr"),
        ("Jan Batist Kolber", "moliya bosh nazoratchisi"),
    ]),

    topic(8, "Fransiya burjua inqilobi", TEXT[8], [
        tf("Bastiliya 1789-yil 14-iyulda olingan.", "T", "Bu kun Fransiya milliy bayrami."),
        tf("Uchinchi tabaqa soliqdan ozod edi.", "F", "Soliq yuki aynan uning zimmasida edi."),
        tf("Robespyer yakobinchilar yetakchisi bo'lgan.", "T", "1794-yilda o'zi ham qatl etilgan."),
        tf("Direktoriya uch konsuldan iborat edi.", "F", "U besh direktordan iborat bo'lgan."),
        mcq("Inqilob shiori qaysi?", ["Ozodlik, Tenglik, Birodarlik", "Tinchlik, Non, Yer", "Duo o'qi va ishla", "Davlat — bu men"], "Deklaratsiya g'oyalarini ifodalagan."),
        mcq("Napoleon hokimiyatga qachon keldi?", ["1799-yil noyabr", "1789-yil iyul", "1793-yil yanvar", "1795-yil avgust"], "18–19-bryumer to'ntarishi."),
        mcq("Lyudovik XVI qachon qatl etildi?", ["1793-yil yanvar", "1789-yil may", "1791-yil sentabr", "1794-yil iyul"], "Konvent qarori bilan."),
        mcq("1792–1795-yillarda oliy qonun chiqaruvchi organ qanday atalgan?", ["Konvent", "General shtatlar", "Reyxstag", "Konsullik"], "U respublikani e'lon qildi."),
    ], terms=[
        ("General shtatlar", "uch tabaqa vakillari yig'ini"),
        ("Yakobinchilar", "eng keskin inqilobchilar oqimi"),
        ("Terror", "raqiblarni zo'ravonlik bilan qo'rqitish"),
        ("Gilyotina", "boshni kesadigan qatl mexanizmi"),
    ], dates=[
        ("1789-yil 14-iyul", "Bastiliyaning olinishi"),
        ("1792-yil sentabr", "respublika e'lon qilindi"),
        ("1794-yil iyul", "yakobinchilar quladi"),
        ("1799-yil noyabr", "Napoleon to'ntarishi"),
    ], people=[
        ("Lyudovik XVI", "qatl etilgan fransuz qiroli"),
        ("Robespyer", "yakobinchilar yetakchisi"),
        ("Napoleon Bonapart", "general, birinchi konsul"),
    ]),

    topic(9, "Germaniya imperiyasidagi siyosiy-iqtisodiy jarayonlar", TEXT[9], [
        tf("Vestfal sulhi O'ttiz yillik urushni tugatgan.", "T", "1648-yilda."),
        tf("XVIII asrda Germaniya yagona markazlashgan davlat edi.", "F", "U yuzlab knyazliklarga bo'lingan edi."),
        tf("Meysenda Yevropadagi birinchi chinni manufakturasi ochilgan.", "T", "Saksoniyada."),
        tf("Usmoniylar 1683-yilda Venani egallagan.", "F", "Ular Vena yonida yengilgan."),
        mcq("\"Qirol-askar\" deb kim atalgan?", ["Fridrix Vilgelm I", "Fridrix II", "Yan Sobeskiy", "Karl V"], "Prussiya armiyasini kuchaytirgan."),
        mcq("Prussiya qachon qirollik bo'ldi?", ["1701-yil", "1648-yil", "1683-yil", "1740-yil"], "Imperiya ichidagi kuchli davlat."),
        mcq("Qaysi shahar \"Elbadagi Florensiya\" deb atalgan?", ["Drezden", "Leypsig", "Berlin", "Gamburg"], "Saksoniya poytaxti."),
        mcq("Karlovits sulhi qachon tuzildi?", ["1699-yil", "1648-yil", "1618-yil", "1763-yil"], "Usmoniylar Vengriyaning ko'p qismidan ayrildi."),
    ], terms=[
        ("Reyxstag", "Muqaddas Rim imperiyasi yig'ini"),
        ("Kurfyurst", "imperatorni saylash huquqiga ega knyaz"),
        ("Gegemonlik", "yetakchilik, hukmronlik"),
    ], dates=[
        ("1618–1648-yillar", "O'ttiz yillik urush"),
        ("1683-yil", "Vena jangi"),
        ("1699-yil", "Karlovits sulhi"),
        ("1701-yil", "Prussiya qirolligi"),
    ], people=[
        ("Fridrix Vilgelm I", "Prussiya qiroli (1713–1740)"),
        ("Fridrix II", "Prussiya qiroli (1740–1786)"),
        ("Yan Sobeskiy", "Vena yonida g'alaba qozongan polyak qiroli"),
    ]),
]
