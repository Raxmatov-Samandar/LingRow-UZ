"""7-sinf «O'zbekiston tarixi» (2022) — 43–46-mavzular. Matn o'z so'zlarimiz bilan."""
from helpers import mcq, tf, topic

CHAPTER = "Ma'naviyat va ilm-fan"

TEXT = {
    43: [
        "## Diniy ilmlar markazlari",
        "Yurtimiz allomalari diniy bilimlarda ham yuksak darajaga erishgan: Ibn Sino, Zamaxshariy, Forobiy va Beruniy Qur'on, hadis, islom tarixi va huquqiga oid asarlar ham yozgan. Dastlabki madrasalar VIII asr oxirida Buxoro, Samarqand, Nasaf, Termiz, Xiva, Shosh, Marg'ilon kabi shaharlarda ish boshlagan va ulardan buyuk mufassirlar (Qur'on tafsirchilari) va muhaddislar (hadis to'plovchilar) yetishib chiqqan.",
        "## Imom Buxoriy",
        "Olti yuz mingga yaqin hadisni yodda saqlagan Imom Buxoriy \"Hadis ilmining sultoni\" unvoniga sazovor bo'lgan. Ustozi Is'hoq Rohuvaihning sahih hadislar to'plamini tuzish haqidagi orzusi uni bu ishga undagan. U 600 000 hadisdan faqat sahihlarini tanlab, har bir roviy (hadis yetkazuvchi)ning tarjimayi holini yozgan; roviyning musulmon, voyaga yetgan, aqli raso, gunohdan saqlangan, xotirasi kuchli va yolg'ondan uzoq bo'lishini talab qilgan. \"Al-Jome as-sahih\" 16 yilda yozib tugatilgan va islom olamida Qur'ondan keyingi ikkinchi muhim manba hisoblanadi; manbalarga ko'ra, unda takrorlari bilan 7275, takrorsiz 4000 hadis bor. Bag'dod olimlari yuzta hadisning matn va isnodini almashtirib uni sinaganda, Buxoriy barchasini joy-joyiga qo'yib bergan. Maqbarasi Samarqand yaqinida.",
        "## Imom Termiziy va Hakim Termiziy",
        "Abu Iso Muhammad Termiziy (824–892) hozirgi Sherobod tumanidagi Bug' qishlog'ida tug'ilgan. U Nishopurda Imom Buxoriy bilan uchrashib, 5 yil birga bo'lgan; Buxoriy unga \"Sen mendan bahra topganingdan ko'ra, men sendan ko'proq bahra topdim\" degan. 868-yilda u yurtiga qaytgan. Uning \"Al-Jome' as-sahih\" asari oltita ishonchli hadis to'plamidan biri; \"Ash-Shamoil an-nabaviya\", \"Al-Ilal fil-hadis\" asarlari ham saqlangan. Hakim Termiziy darslikka ko'ra taxminan 750/760-yillarda Termizda tug'ilgan mutasavvuf va muhaddis bo'lib, to'rt yuzga yaqin asar yozgan, oltmishga yaqini bizgacha yetgan. Hikmatni anglagani uchun \"al-Hakim\" nomini olgan; \"Navodir al-usul\" va \"Xatm ul-avliyo\" asarlari mashhur.",
        "## Zamaxshariy va Marg'inoniy",
        "Abul Qosim Mahmud Zamaxshariy (1075–1144) Xorazmning Zamaxshar qishlog'ida tug'ilgan tilshunos, shoir va faqih bo'lib, \"Jorulloh\" (\"Allohning qo'shnisi\"), \"Xorazm faxri\" nomlari bilan ulug'langan. U Gurganj va Buxoroda o'qigan, xorazmshohlar saroyida xizmat qilgan, ikki marta hajga borgan. Arab grammatikasiga oid \"Al-Mufassal\" va Qur'on tafsiri \"Kashshof\" asarlarini Makkada yozgan. Burhoniddin Marg'inoniy 1123-yilda Rishtonda tug'ilib, hanafiy mazhabi bo'yicha buyuk faqih va \"Shayx ul-islom\" darajasiga yetgan. Uning yuzga yaqin asari bo'lib, shoh asari — 57 bobli \"Hidoya\" 1178-yilda Samarqandda yozilgan va hozirgacha islom huquqini o'rganishda asosiy manbalardan biri. Alloma 1197-yilda vafot etgan.",
        "## Narshaxiy",
        "Abu Bakr Narshaxiy (899–959) Buxoroning Narshax qishlog'ida tug'ilib, somoniylar saroyida kotiblik qilgan. U 943–944-yillarda amir Nuh ibn Nasrga bag'ishlab \"Buxoro tarixi\" asarini arab tilida yozgan. Kitobda Buxoroning barpo etilishi, atrofidagi qishloqlar, arablar istilosi, islomning yoyilishi va somoniylar hukmronligi hikoya qilinadi. Asl arabcha nusxasi saqlanmagan, faqat fors tilidagi tahrir qilingan tarjimasi yetib kelgan; asar fransuz, ingliz, rus, o'zbek va tojik tillarida nashr etilgan.",
    ],
    45: [
        "## Me'morchilik",
        "Turon jahon madaniyatining ko'hna o'choqlaridan biri edi. Islom kirib kelgach, mahalliy an'analar islom madaniyati bilan uyg'unlashib, ilm-fan, savdo, qurilish va qishloq xo'jaligi yuksaldi. IX–X asrlarda me'morchilik yutuqlari masjid va madrasalarda namoyon bo'ldi; ular yonida minora, xonaqoh va maqbaralar qurildi, ziyoratchilar uchun hujralar barpo etildi. Buxorodagi Mag'oki Attoriy masjidi shu davr yodgorligidir. IX asrga qadar loy va xom g'ishtdan qurilgan binolar o'rniga pishiq g'isht ishlatila boshladi. XI–XII asrlarda sakkiz burchakli baland peshtoqli, hashamatli gumbazli imoratlar qurish odat tusiga kirdi, naqshinkor g'isht terish san'ati rivojlandi. Sariq loydan xumdonlarda pishirilgan g'isht xalq orasida \"musulmon g'isht\" deyilgan.",
        "## Saljuqiylar davrida ilm",
        "Saljuqiylar xonadoni a'zolari biror shaharda madrasa qurishni o'z burchi deb bilgan, ulardan vazir va amirlar ham o'rnak olgan. Talabalar diniy va dunyoviy bilim olgan, ularga oylik nafaqa va joy berilgan, kutubxonalarda ming-minglab kitoblar bo'lgan. Bag'doddagi \"Nizomiya\" madrasalaridan birida olti ming talaba yashab o'qigan. Har bir madrasa qoshida kutubxona, ayrimlarida shifoxona bo'lgan; Nishopur madrasasiga shifoxona biriktirilgan.",
        "## Bag'dod va Xorazmiy",
        "Marv noibi Ma'mun 813-yilda Bag'dod xalifasi bo'lgach, Xuroson, Movarounnahr va Xorazmdagi ilm ahlini Bag'dodga olib ketdi. Ular orasida Muhammad Muso Xorazmiy ham bor edi.",
        "## Ma'mun akademiyasi",
        "Xorazmshoh Abul Hasan Ali ibn Ma'mun olimlarni saroyiga taklif qilib, 1004-yilda Gurganchda akademiyaga asos soldi; u tarixda Ma'mun akademiyasi nomi bilan qolgan. Manbalarga ko'ra, xorazmshohning ma'rifatparvar vaziri Abu Husayn Suhayliy ham bunga hissa qo'shgan. Akademiyada ilm ahliga Abu Rayhon Beruniy boshchilik qilgan, Abu Ali ibn Sino ham faoliyat yuritgan. Olimlar astronomiya, matematika, fizika, kimyo, mineralogiya, geografiya, tibbiyot, falsafa, tarix, mantiq va huquq bo'yicha tadqiqot olib borgan; ular arab, fors, hind, lotin, yunon va turkiy tillarni bilgan, Platon, Aristotel, Ptolemey, Yevklid, Pifagor va Galen asarlariga sharhlar yozgan. Beruniyning astronomiya, Abu Nasrning matematika, Abul Xayr Hammorning kimyo maktablarida yoshlar ta'lim olgan. Moddalarning solishtirma og'irligini aniqlash usulini ilk bor shu akademiyada Beruniy kashf etgan. Olimlarning aksariyati Xorazmiy asarlarining sharhlovchilari va an'analarining davomchilari edi. 2006-yilda Xorazm Ma'mun akademiyasining 1000 yilligi nishonlangan.",
    ],
}

TOPICS = [
    topic(43, "Aql-zakovat bilan bunyod etilgan boy ma'naviyat", TEXT[43], [
        tf("Imom Buxoriy \"Hadis ilmining sultoni\" deb atalgan.", "T", "Shunday."),
        tf("\"Al-Jome as-sahih\" 2 yilda yozilgan.", "F", "U 16 yilda yozib tugatilgan."),
        tf("\"Hidoya\" asari 1178-yilda Samarqandda yozilgan.", "T", "Shunday."),
        tf("Imom Termiziy 30 ta asar yozgan.", "N", "Uning asarlari umumiy soni aytilmagan."),
        mcq("\"Jorulloh\" nomi bilan ulug'langan olim kim?", ["Mahmud Zamaxshariy", "Burhoniddin Marg'inoniy", "Hakim Termiziy", "Narshaxiy"], "Zamaxshariy."),
        mcq("Imom Termiziy qayerda tug'ilgan?", ["Bug' qishlog'ida", "Zamaxsharda", "Rishtonda", "Narshaxda"], "Hozirgi Sherobod tumanidagi Bug' qishlog'ida."),
        mcq("\"Buxoro tarixi\" kimga bag'ishlangan?", ["Nuh ibn Nasrga", "Ismoil Somoniyga", "Mahmud G'aznaviyga", "Tavg'achxonga"], "Amir Nuh ibn Nasrga."),
        mcq("\"Hidoya\" necha bobdan iborat?", ["57", "16", "40", "100"], "57 bobdan."),
    ], terms=[
        ("Muhaddis", "hadis to'plovchi olim"),
        ("Mufassir", "Qur'onni tafsir qiluvchi"),
        ("Roviy", "hadisni rivoyat qiluvchi"),
        ("Faqih", "islom huquqi olimi"),
    ], dates=[
        ("824–892", "Imom Termiziy"),
        ("943–944", "\"Buxoro tarixi\" yozildi"),
        ("1075–1144", "Mahmud Zamaxshariy"),
        ("1178-yil", "\"Hidoya\" yozildi"),
    ], people=[
        ("Imom Buxoriy", "\"Al-Jome as-sahih\" muallifi"),
        ("Imom Termiziy", "muhaddis"),
        ("Hakim Termiziy", "mutasavvuf va muhaddis"),
        ("Mahmud Zamaxshariy", "tilshunos, \"Kashshof\" muallifi"),
        ("Burhoniddin Marg'inoniy", "faqih, \"Hidoya\" muallifi"),
        ("Narshaxiy", "\"Buxoro tarixi\" muallifi"),
    ]),

    topic(45, "IX-XII asrlarda ilm-fan va madaniyatning yuksalishi", TEXT[45], [
        tf("Ma'mun akademiyasi 1004-yilda Gurganchda tashkil topgan.", "T", "Shunday."),
        tf("Ma'mun akademiyasiga Ibn Sino boshchilik qilgan.", "F", "Akademiyada ilm ahliga Beruniy boshchilik qilgan."),
        tf("Bag'doddagi Nizomiya madrasalaridan birida olti ming talaba o'qigan.", "T", "Shunday."),
        tf("Ma'mun akademiyasida 500 nafar olim ishlagan.", "N", "Olimlar soni aytilmagan."),
        mcq("Moddalarning solishtirma og'irligini aniqlash usulini kim kashf etgan?", ["Beruniy", "Xorazmiy", "Ibn Sino", "Abul Xayr Hammor"], "Beruniy, Ma'mun akademiyasida."),
        mcq("Xalq orasida \"musulmon g'isht\" deb atalgan material qanday tayyorlangan?", ["Sariq loydan xumdonda pishirilgan", "Paxsadan quyilgan", "Toshdan yo'nilgan", "Somonli loydan quritilgan"], "Sariq loydan xumdonlarda pishirilgan."),
        mcq("Ma'mun akademiyasida kimyo maktabini kim boshqargan?", ["Abul Xayr Hammor", "Abu Nasr", "Beruniy", "Suhayliy"], "Abul Xayr Hammor."),
        mcq("Ma'mun akademiyasining 1000 yilligi qachon nishonlangan?", ["2006-yilda", "2000-yilda", "1990-yilda", "2017-yilda"], "2006-yilda."),
    ], terms=[
        ("Ma'mun akademiyasi", "1004-yilda Gurganchda tuzilgan ilmiy markaz"),
        ("Peshtoq", "binoning baland old qismi"),
        ("Xumdon", "g'isht pishiriladigan o'choq"),
    ], dates=[
        ("813-yil", "Ma'mun Bag'dod xalifasi bo'ldi"),
        ("1004-yil", "Ma'mun akademiyasi tashkil topdi"),
        ("2006-yil", "akademiyaning 1000 yilligi"),
    ], people=[
        ("Abul Hasan Ali ibn Ma'mun", "xorazmshoh, akademiya asoschisi"),
        ("Abu Husayn Suhayliy", "xorazmshoh vaziri"),
        ("Abul Xayr Hammor", "kimyo maktabi rahbari"),
    ]),
]
