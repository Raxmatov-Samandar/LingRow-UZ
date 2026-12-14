"""7-sinf «O'zbekiston tarixi» (2022) — 26–27-mavzular. Matn o'z so'zlarimiz bilan."""
from helpers import mcq, tf, topic

CHAPTER = "VII–X asrlar"

TEXT = {
    26: [
        "## Dehqonchilik va bog'dorchilik",
        "Somoniylar davrida Farg'ona, Qashqadaryo, Zarafshon vodiylari, Choch, Xorazm va Xurosonda dehqonchilik yuksak darajada bo'lgan. Bug'doy, arpa, sholi, paxta, tariq, zig'ir, kunjut, kanop, no'xat, mosh, yasmiq va beda yetishtirilgan, hosildorlik yuqori edi. Uzumning o'nlab navlari, olma, shaftoli, o'rik, nok, anjir, behi, olcha, olxo'ri, anor, bodom, yong'oq, poliz ekinlaridan qovoq va qovun — ayniqsa Buxoro qovunlari mashhur bo'lgan. Dehqonchilik solig'i — xiroj xazina daromadining katta qismini tashkil etgani uchun somoniylar dehqonchilikni rivojlantirishga katta e'tibor bergan.",
        "## Shaharlar va hunarmandchilik",
        "Bu davrda shaharlar qiyofasi tubdan o'zgardi: mahalliy va arab madaniyati qorishuvi natijasida gumbazli, ravoqli va peshtoqli imoratlar, masjid, madrasa, maqbara, xonaqoh va karvonsaroylar qurildi. Samarqandda yuqori navli qog'oz ishlab chiqarilgan, Shosh ko'nchilik va charm mollari, Iloq kumush va qo'rg'oshin konlari hamda kumush tanga zarbxonasi bilan mashhur edi. Xorazmda qayiqsozlik rivojlangan: Xorazm va Termiz qayiqlari Amudaryo bo'ylab Orolgacha yuk tashigan. Buxoroning Zandana qishlog'ida to'qilgan \"zandanichi\" bo'z va Samarqandning Vador qishlog'idagi \"vadoriy\" mato Sharqda mashhur edi. Arab geografi Istaxriy Farg'ona poytaxti Axsikentni bog'lar, kanallar va hovuzlarga boy katta shahar deb ta'riflagan.",
        "## Pul va savdo",
        "Tashqi savdoda sarroflik cheklari keng ishlatilgan: savdogar pulini shahardagi sarrofga topshirib chek olgan va boshqa shaharda shu chek bo'yicha pulini qaytarib olgan. Ichki bozorda \"fals\" deb atalgan mis chaqa, xalqaro savdoda kumush dirham yurgan. Mis chaqani markaziy hukumat va ayrim viloyat hokimlari chiqargan, kumush tanga esa faqat hukmdor nomidan Marv, Samarqand, Buxoro va Shosh zarbxonalarida zarb etilgan. Somoniylarning \"ismoiliy\" va \"muhammadiy\" dirhamlari bo'lib, sof kumushdan zarb etilgan \"ismoiliy\" asosan xalqaro savdoda ishlatilgan. Shimoliy yo'l orqali Janubiy Sibir va Mo'g'ulistonga bo'z, kiyim, egar-jabduq, qilich, idish, zargarlik buyumlari, quruq meva va moy olib borilgan, u yerdan mo'yna va chorva keltirilgan. Xitoy bilan savdoda choy, ipak, tuz va ot muhim o'rin tutgan. Itil, Xazar va Bulg'orga guruch, quruq meva, baliq, paxta, shoyi va gilam olib borilib, mo'yna va sham keltirilgan.",
        "## Me'morchilik",
        "Pishiq g'isht ma'muriy va jamoat binolarining asosiy materialiga aylandi, turar joylarda sinchli qurilish tarqaldi; pardozda ganch, keyinroq sirlangan koshin va parchin (mayolika) ishlatildi. Xorazmdagi Qavat qal'a, Afrosiyobdagi somoniylar qasri qismi va Termiz yaqinidagi Qirqqiz qal'asi xom g'isht va paxsadan qurilgan; Qirqqiz qal'asining to'rt burchagida to'rtta burji bor. Pishiq g'ishtdan qurilgan dastlabki imoratlardan biri — Buxorodagi Somoniylar maqbarasi; u Ismoil Somoniy davrida qurilgan deb hisoblanadi. Kubsimon bu bino tashqi tomonlari 10 metrga yaqin, ichi 7,2×7,2 metr bo'lib, usti gumbaz bilan yopilgan va \"chortoq\" turiga mansub.",
        "## Din va ma'naviyat",
        "Islom dini bilimdonlarining obro'si oshib, Buxoro Sharqdagi eng nufuzli islom markazlaridan biriga aylandi. Shaharlarda jome masjidlar, xonaqoh va namozgohlar qurildi, Buxoroda Turondagi ilk madrasa bunyod etildi. Ma'naviy hayotga \"ustod\", keyinchalik \"shayx ul-islom\" deb atalgan din va ilm peshvolari rahbarlik qilgan, ulardan keyin xatiblar turgan. Somoniylar masjid, madrasa va xonaqohlar uchun yer va katta mulklar ajratgan. Og'ir davrda turk hojiblaridan iborat saroy qo'shinining siyosiy nufuzi keskin oshdi.",
    ],
}

TOPICS = [
    topic(26, "Somoniylar davrida ijtimoiy-iqtisodiy hayot", TEXT[26], [
        tf("Somoniylar davrida savdogarlar sarroflik cheklaridan foydalangan.", "T", "Shunday."),
        tf("Kumush tangalarni har qanday viloyat hokimi zarb qila olgan.", "F", "Kumush tanga faqat hukmdor nomidan davlat zarbxonalarida zarb etilgan."),
        tf("Turondagi ilk madrasa Buxoroda qurilgan.", "T", "Shunday."),
        tf("Somoniylar maqbarasi 10 yilda qurilgan.", "N", "Qurilish muddati aytilmagan."),
        mcq("Ichki bozorda ishlatilgan mis chaqa qanday atalgan?", ["Fals", "Dirham", "Dinor", "Ismoiliy"], "Fals."),
        mcq("Zandana qishlog'ida to'qilgan bo'z qanday atalgan?", ["Zandanichi", "Vadoriy", "Kimxob", "Movut"], "Zandanichi."),
        mcq("Somoniylar maqbarasi qaysi kompozitsiya turiga mansub?", ["Chortoq", "Peshtoq", "Xonaqoh", "Rabod"], "\"Chortoq\"."),
        mcq("Kumush va qo'rg'oshin konlari hamda zarbxonasi bilan mashhur hudud qaysi?", ["Iloq", "Xorazm", "Termiz", "Vador"], "Iloq."),
    ], terms=[
        ("Sarrof", "pul almashtiruvchi"),
        ("Chek", "sarrof beradigan pul hujjati"),
        ("Fals", "mis chaqa"),
        ("Parchin (mayolika)", "sirlangan sopol taxtacha"),
        ("Farsax (farsang)", "taxminan 6 km ga teng masofa o'lchovi"),
    ], dates=[
        ("IX–X asrlar", "Somoniylar davri"),
    ], people=[
        ("Istaxriy", "arab geografi"),
    ]),
]
