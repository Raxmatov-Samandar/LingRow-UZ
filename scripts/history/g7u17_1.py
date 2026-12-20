"""7-sinf «O'zbekiston tarixi» (2017) — I bob, 1–7-§. Matn o'z so'zlarimiz bilan, faktlar darslikdan.

Tuzatishlar:
- Turk xoqonligining bo'linishi VI asr 80-yillarida boshlangan, 603-yilga kelib uzil-kesil bo'lgan (darslikda faqat 80-yillar).
- Ko'k Tangri e'tiqodini darslik «yakkaxudolik» deydi; olimlar bu haqda bir fikrda emas — matnda bahoga o'tilmadi.
"""
from helpers import mcq, tf, topic

CHAPTER = "I bob. O'rta asrlarda yerga egalik qilish munosabatlari"

TEXT = {
    1: [
        "## Yangi yerlar ochilishi",
        "Ilk o'rta asrlarda O'rta Osiyo hayoti o'zgardi. Vohalarda yangi kanallar qazildi. Suv tegirmoni, chig'ir va charxpalak yordamida baland yerlarga ham suv chiqarildi. Hosil ko'paydi, shaharlar kattalashdi. Shaharga esa ko'proq don va xomashyo kerak bo'ldi. Shuning uchun qishloqning ahamiyati oshdi.",
        "## Dehqonlar kim edi?",
        "Yangi yer ochish ishiga boy odamlar, oqsoqollar va qabila boshliqlari rahbarlik qilgan. Yerning bir qismi ularning mulkiga aylandi. Bunday katta yer egalari \"dehqon\" deb atalgan. Demak, o'sha davrda bu so'z ishchi emas, qishloq hokimi degan ma'noni bildirgan.",
        "## Ko'shk va chokarlar",
        "Dehqonlar odatda kanalning boshidagi yerlarni olgan. Shunda suvni ham ular nazorat qilgan. Ularning shaharda saroyi, qishloqda devorli ko'shki bo'lgan. Mulkini chokarlar — maxsus tanlangan yosh jangchilar qo'riqlagan. Urushda dehqon o'z chokarlari bilan qatnashgan.",
        "## Kashovarz va kadivar",
        "Qishloq jamoasining erkin a'zolari kashovarzlar deyilgan. Ular jamoa yerida ishlab, o'z hosiliga ega bo'lgan. Ba'zilari yeridan ayrilib, dehqonga qaram bo'lib qolgan. Bunday odamlar kadivar deb atalgan.",
        "## Natija",
        "Asta-sekin jamiyat yer egalari va qaram kishilarga bo'lindi. Ayrim kuchli dehqonlar o'z viloyatida mustaqil hokimga aylandi. Lekin V asr o'rtalarida sug'oriladigan yerning ko'p qismi hali qishloq jamoalari qo'lida edi.",
    ],
    2: [
        "## Afrig'iylar sulolasi",
        "Qang' davlati zaiflashgach, birinchi bo'lib Xorazm mustaqil bo'ldi. Uni afrig'iylar sulolasi boshqargan. Avval poytaxt Tuproqqal'ada edi. 305-yilda shoh Afrig' poytaxtni Kat shahriga ko'chirib, u yerda yangi saroy qurdirdi.",
        "## Mustaqil Xorazm",
        "Hukmdorlar xorazmshoh unvonini olgan. Ular kumush tanga chiqargan: bir tomonida shoh, ikkinchi tomonida otliq tasvirlangan. Burgut va lochin hokimiyat ramzi bo'lgan. Xorazm dehqonchilik, savdo va haykaltaroshlikda rivojlandi. U keyingi bosqinlar paytida ham mustaqilligini saqladi, Vizantiya bilan elchilar almashgan.",
        "## Xioniylar davlati",
        "IV asrning 70-yillarida O'rta Osiyoga xioniylar kirib keldi. Ularning markazi Zarafshon vohasi edi. Keyin ular janubga yurib, zaiflashgan Kushon yerlarini egalladi. Davlati Toxariston, Xurosonning bir qismi va Shimoliy Hindistonga cho'zildi. U 120 yildan ortiq yashadi.",
        "## Kidariylar davlati",
        "V asrning 20-yillarida Sirdaryo tomondan yana bir ko'chmanchi xalq keldi. Ularning boshlig'i Kidar edi, shu sababli davlat Kidariylar nomini oldi. Poytaxti Balx shahri bo'lgan. Kidariylar o'zini kushonlarning vorisi deb bilgan.",
        "## Kidariylarning chekinishi",
        "456-yilda kidariylar Eronning sosoniylar davlati bilan urushda yengildi. Keyin ularga yangi kuch — eftallar hujum qildi. Kidariylar Shimoliy Hindistonga ketishga majbur bo'ldi. U yerda ular yana 75 yil hukm surdi. O'rta Osiyoda esa eftallar hukmronligi boshlandi.",
    ],
    3: [
        "## Kuchli davlat",
        "Eftallar V asr boshida sharqdan kelgan va yirik davlat tuzgan. Ularning yerlari O'rta Osiyo, Afg'oniston, Shimoliy Hindiston va Sharqiy Turkistonni qamragan. Dastlabki markazlari Buxoro yaqinidagi Poykand va Varaxsha bo'lgan. 456-yilda ular Xitoyga elchi yubordi.",
        "## Eron bilan urush",
        "Sosoniylar eftallarning kuchayishidan xavotirlandi. 484-yilda shoh Pero'z ularga qarshi yurish qildi, lekin yengilib, halok bo'ldi. Shundan keyin Eron eftallarga har yili kumush bilan boj to'lagan. Boj — kuchsiz davlat kuchlisiga beradigan to'lov.",
        "## Boshqaruv",
        "Taxt otadan o'g'ilga avtomatik o'tmagan. Maxsus kengash suloladan eng loyiq odamni tanlagan. Viloyatlarni mahalliy hokimlar boshqargan. Ular markazga bo'ysungan, ammo o'z tangasini ham chiqara olgan. Jinoyat uchun jazo juda qattiq bo'lgan.",
        "## Xo'jalik va savdo",
        "Bu davrda Zog'ariq, Bo'zsuv va Darg'om kanallari qurilgan. Ular hozir ham ishlatiladi. Eftallar Ipak yo'lini nazorat qilgan. So'g'd savdogarlari Xitoy, Hindiston va Vizantiya bilan savdoda vositachi bo'lgan. Rangli shisha, ot, mato va qurollar ko'p sotilgan.",
        "## Madaniyat va qulash",
        "Aholi so'g'd va turkiy tillarda gaplashgan. Eftal alifbosida 25 harf bo'lib, u baqtriya yozuviga asoslangan. O'rta Osiyo shishasi juda tiniq bo'lgani uchun Xitoy saroylarida ham ishlatilgan. 563–567-yillarda Turk xoqonligi va Eron birgalikda hujum qilib, Eftallar davlatini tugatdi.",
    ],
    4: [
        "## Xoqonlikning paydo bo'lishi",
        "VI asr o'rtalarida Oltoyda turkiy qabilalar birlashdi. 552-yilda ularning boshlig'i Bumin xoqon deb e'lon qilindi. Turk xoqonligi tuzildi. Buminning ukasi Istami g'arbga yurish qildi. Unga yabg'u xoqon unvoni berildi. 555-yilda turklar Sirdaryo va Orolgacha yetib keldi.",
        "## Eftallar bilan urush",
        "Eron shohi Xusrav I eftallarni yo'q qilish uchun turklar bilan ittifoq tuzdi. U Istamining qiziga uylandi. 563-yilda turklar Choch, Samarqand, Kesh va Naxshabni egalladi. Buxoro yaqinidagi jang sakkiz kun davom etdi. Eftallar yengildi.",
        "## Yerlar bo'linishi",
        "Amudaryoning janubi Eronga, shimoli xoqonlikka o'tdi. Turklar Ipak yo'lining katta qismini nazorat qila boshladi. Ular Vizantiya bilan to'g'ridan to'g'ri savdo qilishga intildi.",
        "## Boshqaruv",
        "Xoqonlik qabilalar ittifoqi edi. Oliy hukmdor xoqon deyilgan. Ko'chmanchi chorvador aholi budun deb atalgan. O'n ming otliqqa boshchilik qilgan sarkarda shod deyilgan. O'troq vohalarda mahalliy hokimlar qoldirilgan. Ular faqat soliq va boj to'lagan.",
        "## Bo'linish",
        "Katta hududni bir markazdan boshqarish qiyin edi. Qabilalar va hokimlar mustaqil bo'lishni xohladi. VI asrning 80-yillarida davlat ikkiga ajrala boshladi. Sharqiy xoqonlik markazi Mo'g'ulistondagi O'tukan vodiysida edi. G'arbiy xoqonlik Yettisuvdan boshqarilgan va O'rta Osiyo unga qaragan.",
    ],
    5: [
        "## Ikki xoqonlikning farqi",
        "Sharqiy xoqonlikda asosan ko'chmanchi chorvadorlar yashagan. G'arbiy xoqonlikda esa shahar va qishloqlar ko'p edi. Aholining katta qismi dehqonchilik, hunarmandchilik va savdo bilan shug'ullangan. VII asr boshida uning yerlari Oltoydan Hind daryosigacha cho'zilgan.",
        "## To'ng yabg'u islohoti",
        "Xoqon To'ng yabg'u 618–630-yillarda hukmronlik qildi. U mahalliy hokimlarga yabg'u unvonini berib, ularni o'z noibiga aylantirdi. Ularning yoniga tudun degan vakillarni yubordi. Tudunlar hokimlarni nazorat qilgan va soliq to'lanishini kuzatgan. Bu markaz hokimiyatini kuchaytirdi. Lekin keyin taxt uchun ichki kurash davlatni zaiflashtirdi.",
        "## Savdo",
        "Hunarmandlar chiroyli taqinchoq va mustahkam qurol yasagan. So'g'd savdogarlari katta obro'ga ega edi. VII asrning birinchi yarmida Xitoyga to'qqiz marta savdo elchilari yuborilgan.",
        "## Abruy qo'zg'oloni",
        "Boy dehqonlar kashovarzlarning yerini tortib olardi. Yersiz qolganlar qaram kadivarga aylandi. 585–586-yillarda Buxoroda xalq qo'zg'oldi. Unga xoqon urug'idan bo'lgan Abruy boshchilik qildi. Qo'rqqan boylar va savdogarlar Taroz atrofiga qochib ketdi.",
        "## Qo'zg'olon natijasi",
        "Boylar xoqondan yordam so'radi. U o'g'li Sheri Kishvarni qo'shin bilan yubordi. Abruy qatl etildi, qo'zg'olon bostirildi. Kadivarlar yana xo'jayinlariga qaytarildi. Bu voqea yer egalari va oddiy xalq orasidagi ziddiyat kuchayganini ko'rsatadi.",
    ],
    6: [
        "## Mayda hokimliklar",
        "V–VII asrlarda O'rta Osiyoda 15 dan ortiq hokimlik bor edi. Ular avval eftallarga, keyin turk xoqonlariga boj to'lagan. Lekin ichki ishlarini o'zi hal qilgan.",
        "## So'g'd",
        "Eng kuchlisi So'g'd edi. Uning hukmdori ixshid deb atalgan. So'g'd Zarafshon va Qashqadaryodagi o'n bitta mulkni birlashtirgan. Har bir mulkning o'z hokimi, chokarlari va mis tangasi bo'lgan. So'g'diylar uzumchilik va savdoda mashhur edi. Samarqand dubulg'asidan hatto Xitoy ustalari nusxa olgan.",
        "## Toxariston va Farg'ona",
        "Toxariston hozirgi Surxondaryo, Janubiy Tojikiston va Shimoliy Afg'onistonni qamragan. Poytaxti Balx bo'lgan. Uning tarkibida 27 ta viloyat bor edi. Farg'ona hukmdori ham ixshid deyilgan. Koson, Axsikat va Quva uning yirik shaharlari edi. Vodiy chopqir otlari bilan dong taratgan.",
        "## Choch va Eloq",
        "Choch Chirchiq, Eloq Ohangaron vodiysida joylashgan. Choch hokimi tudun, Eloqniki dehqon deb atalgan. Chochda ba'zi tangalarga hukmdor bilan malika birga tushirilgan. Bu malika ham davlat ishlarida qatnashganini ko'rsatadi. Eloqda kumush konlari ko'p edi.",
        "## Shahar tuzilishi",
        "O'rta asr shahri uch qismdan iborat bo'lgan. Ko'handiz, ya'ni ark — hokim qal'asi. Shahriston — ichki shahar. Rabot — hunarmandlar yashaydigan tashqi qism. Har biri devor bilan o'ralgan. Qishloqlarda mustahkam ko'shk va qo'rg'onlar qurilgan.",
    ],
    7: [
        "## Yozuvlar",
        "VI–VII asrlarda bir necha yozuv ishlatilgan. So'g'd va xorazm yozuvlari oromiy alifbosidan kelib chiqqan. Turklar run, ya'ni ko'kturk yozuvidan foydalangan. Uning burchakli harflarini tosh va yog'ochga o'yish oson bo'lgan. Qog'oz qimmat edi, shuning uchun charm va yog'ochga ham yozilgan. Mug' qal'asidan so'g'd hujjatlari topilgan.",
        "## Ta'lim",
        "So'g'dda o'g'il bolalar besh yoshdan yozuv va hisobni o'rgangan. Yigirma yoshda ular savdoni o'rganish uchun boshqa yurtlarga yuborilgan.",
        "## Dinlar",
        "Aholining ko'pi zardushtiy edi. Toxaristonda buddaviylik tarqalgan. Urgut yaqinida nasroniylar yashagan. Moniylik ham mavjud bo'lib, u yorug'lik va zulmat kurashi haqida o'rgatgan. Ko'chmanchi turklar Ko'k Tangriga sig'ingan va ajdodlar ruhini hurmat qilgan.",
        "## Shahar va san'at",
        "Samarqand eng katta shahar edi, maydoni 200 gektarga yaqin bo'lgan. Binolar paxsa va xom g'ishtdan qurilgan. Afrosiyob, Varaxsha, Panjikent va Bolaliktepada ajoyib devoriy rasmlar topilgan. Ularda elchilar, ziyofat va ov tasvirlangan. Quvada budda haykallari, Ajinatepada 12 metrli budda haykali bor edi. Varaxsha saroyi ganch naqshlari bilan mashhur.",
        "## Musiqa",
        "Buxoro qiziqchilari, Samarqand naychilari va Choch raqqoslari chet ellarda ham tanilgan. \"Choch raqsi\" Xitoy saroyida juda yoqqan. Buxoroda ustalar o'n xil cholg'u yasagan. Demak, yurtimiz ilk o'rta asrlarda turli madaniyatlar uchrashgan joy bo'lgan.",
    ],
}

TOPICS = [
    topic(1, "Ijtimoiy-iqtisodiy o'zgarishlar", TEXT[1], [
        tf("Ilk o'rta asrlarda \"dehqon\" katta yer egasini bildirgan.", "T", "U qishloq hokimi bo'lgan."),
        tf("Kadivar erkin va boy odam edi.", "F", "U dehqonga qaram kishi edi."),
        tf("Chokarlar dehqon mulkini qo'riqlagan.", "T", "Ular maxsus tanlangan jangchilar."),
        tf("V asr o'rtasida hamma yer dehqonlar qo'lida edi.", "F", "Ko'p qismi hali qishloq jamoalarida edi."),
        mcq("Kashovarz kim?", ["Jamoaning erkin dehqonchilik qiluvchi a'zosi", "Harbiy posbon", "Shahar hokimi", "Savdogar"], "Yeridan ayrilsa, kadivarga aylangan."),
        mcq("Dehqonlar yerni kanalning qaysi qismidan olgan?", ["Bosh qismidan", "Oxiridan", "O'rtasidan", "Suvsiz joydan"], "Shunda suvni nazorat qilishgan."),
        mcq("Baland yerga suv nima yordamida chiqarilgan?", ["Chig'ir va charxpalak", "Akveduk", "Nasos", "Kema"], "Yangi yerlar shunday ochilgan."),
        mcq("Nega qishloqning ahamiyati oshdi?", ["Shaharga oziq-ovqat va xomashyo kerak edi", "Shaharlar yo'q bo'ldi", "Savdo taqiqlandi", "Poytaxt qishloqqa ko'chdi"], "Shahar aholisi ko'paygan."),
    ], terms=[
        ("Dehqon", "ilk o'rta asrlarda katta yer egasi, qishloq hokimi"),
        ("Kashovarz", "erkin ziroatchi"),
        ("Kadivar", "dehqonga qaram kishi"),
        ("Chokar", "mulkni qo'riqlovchi jangchi"),
    ], dates=[("V asr", "yirik yer egaligi shakllana boshladi")]),

    topic(2, "Ilk o'rta asrlarda Xorazm, Xioniylar, Kidariylar davlatlari", TEXT[2], [
        tf("305-yilda poytaxt Kat shahriga ko'chirildi.", "T", "Buni shoh Afrig' qilgan."),
        tf("Kidariylar poytaxti Kat bo'lgan.", "F", "Ularning poytaxti Balx."),
        tf("Xorazm bosqinlar davrida mustaqilligini saqladi.", "T", "Vizantiya bilan ham aloqa qilgan."),
        tf("Xioniylar markazi Farg'onada edi.", "F", "U Zarafshon vohasida edi."),
        mcq("Kidariylarni 456-yilda kim yengdi?", ["Sosoniylar", "Arablar", "Xitoyliklar", "Yunonlar"], "Bundan keyin ular zaiflashdi."),
        mcq("Xorazmda hokimiyat ramzi qaysi qush edi?", ["Burgut va lochin", "Kaptar", "Tovus", "Laylak"], "Tangalarda ham tasvirlangan."),
        mcq("Afrig'iylar qaysi davlatdan ajralib chiqdi?", ["Qang'", "Rim", "Kushon", "Eftallar"], "Qang' zaiflashgan edi."),
        mcq("Kidariylar qayerga chekindi?", ["Shimoliy Hindistonga", "Xitoyga", "Xorazmga", "Vizantiyaga"], "U yerda yana 75 yil yashadi."),
    ], terms=[
        ("Afrig'iylar", "Xorazmni boshqargan sulola"),
        ("Xorazmshoh", "Xorazm hukmdorining unvoni"),
        ("Sosoniylar", "Eronni boshqargan sulola"),
    ], dates=[
        ("305-yil", "Xorazm poytaxti Katga ko'chdi"),
        ("IV asr 70-yillari", "Xioniylar davlati"),
        ("456-yil", "kidariylarning mag'lubiyati"),
    ], people=[
        ("Afrig'", "xorazmshoh, sulola asoschisi"),
        ("Kidar", "kidariylar hukmdori"),
    ]),

    topic(3, "Eftallar davlati", TEXT[3], [
        tf("484-yilda Eron shohi Pero'z halok bo'ldi.", "T", "U eftallarga qarshi urushda o'ldi."),
        tf("Eftallarda taxt har doim katta o'g'ilga o'tgan.", "F", "Kengash loyiq odamni tanlagan."),
        tf("Darg'om kanali V asrda qurilgan.", "T", "U Samarqand viloyatida."),
        tf("Eftallar Eronga boj to'lagan.", "F", "Aksincha, Eron eftallarga to'lagan."),
        mcq("Eftallar davlati nima uchun quladi?", ["Turk xoqonligi va Eron hujumi tufayli", "Zilzila tufayli", "Arablar bosqini tufayli", "Poytaxt yongani uchun"], "563–567-yillarda."),
        mcq("Eftal alifbosida nechta harf bor edi?", ["25", "38", "12", "40"], "U baqtriya yozuviga asoslangan."),
        mcq("Xalqaro savdoda vositachi kim bo'lgan?", ["So'g'd savdogarlari", "Rim legionlari", "Chokarlar", "Yunonlar"], "So'g'd tili savdo tili edi."),
        mcq("Eftallarning dastlabki markazi qayerda edi?", ["Poykandda", "Kultepada", "Turfanda", "Damashqda"], "Buxoro yaqinida; Varaxsha ham markaz bo'lgan."),
    ], terms=[
        ("Boj", "bir davlat ikkinchisiga to'laydigan o'lpon"),
        ("Etnik tarkib", "aholining qaysi xalqlardan iboratligi"),
    ], dates=[
        ("456-yil", "Xitoyga elchi yuborildi"),
        ("484-yil", "Pero'z mag'lubiyati"),
        ("563–567-yillar", "Eftallar davlatining tugashi"),
    ], people=[("Pero'z", "sosoniylar shohi")]),

    topic(4, "O'rta Osiyo xalqlari Turk xoqonligi davrida", TEXT[4], [
        tf("Turk xoqonligiga Bumin asos solgan.", "T", "552-yilda."),
        tf("Xoqonlik mustahkam markazlashgan davlat edi.", "F", "U qabilalar ittifoqi edi."),
        tf("Istami g'arbga yurishlarga boshchilik qilgan.", "T", "Unga yabg'u xoqon unvoni berilgan."),
        tf("Sharqiy xoqonlik markazi Samarqandda edi.", "F", "U Mo'g'ulistondagi O'tukan vodiysida edi."),
        mcq("Turklar eftallarga qarshi kim bilan ittifoq tuzdi?", ["Eron bilan", "Xitoy bilan", "Hindiston bilan", "Rim bilan"], "Xusrav I Istamining kuyovi bo'ldi."),
        mcq("O'n ming otliq sarkardasi nima deyilgan?", ["Shod", "Budun", "Tudun", "Ixshid"], "Bu harbiy unvon."),
        mcq("Budun nima?", ["Chorvador aholi", "Saroy", "Soliq", "Qal'a"], "Qabilalar ittifoqidagi xalq."),
        mcq("Eftallardan keyin Amudaryoning shimoli kimga o'tdi?", ["Turk xoqonligiga", "Eronga", "Arablarga", "Hindistonga"], "Janubi Eronga o'tdi."),
    ], terms=[
        ("Xoqon", "turklarning buyuk hukmdori"),
        ("Yabg'u", "xoqon urug'idan bo'lgan yurt hokimi"),
        ("Yasoq", "chorvador va dehqonlardan olinadigan soliq"),
    ], dates=[
        ("552-yil", "Turk xoqonligi tuzildi"),
        ("563–567-yillar", "eftallar yengildi"),
        ("VI asr 80-yillari", "xoqonlik bo'lina boshladi"),
    ], people=[
        ("Bumin", "Turk xoqonligi asoschisi"),
        ("Istami", "g'arbiy yurishlar boshlig'i"),
        ("Xusrav I Anushervon", "sosoniylar shohi"),
    ]),

    topic(5, "G'arbiy turk xoqonligi", TEXT[5], [
        tf("Abruy qo'zg'oloni Buxoroda bo'lgan.", "T", "585–586-yillarda."),
        tf("G'arbiy xoqonlikda faqat ko'chmanchilar yashagan.", "F", "Shahar va dehqonlar ko'p edi."),
        tf("To'ng yabg'u mahalliy hokimlarni nazorat qilgan.", "T", "Ularning yoniga tudunlar yuborgan."),
        tf("Qo'zg'olondan keyin kadivarlar ozod bo'ldi.", "F", "Ular xo'jayinlariga qaytarildi."),
        mcq("Tudun kim?", ["Xoqonning nazoratchi vakili", "Qo'zg'olonchi", "Kohin", "Hunarmand"], "Hokimlar yoniga yuborilgan."),
        mcq("Qo'zg'olonni kim bostirdi?", ["Sheri Kishvar", "Istami", "Qutayba", "Bumin"], "U El Arslon deb ham ataladi."),
        mcq("Nega xalq qo'zg'oldi?", ["Yeridan ayrilib, qashshoqlashgani uchun", "Yangi yozuv kiritilgani uchun", "Poytaxt ko'chgani uchun", "Savdo ko'paygani uchun"], "Kashovarzlar kadivarga aylangan."),
        mcq("Boylar qayerga qochdi?", ["Taroz atrofiga", "Hindistonga", "Katga", "Marvga"], "U yerdan xoqondan yordam so'rashdi."),
    ], terms=[
        ("Tudun", "xoqonning joylardagi vakili"),
        ("Islohot", "boshqaruv tartibini o'zgartirish"),
    ], dates=[
        ("585–586-yillar", "Abruy qo'zg'oloni"),
        ("618–630-yillar", "To'ng yabg'u hukmronligi"),
    ], people=[
        ("To'ng yabg'u", "G'arbiy turk xoqoni"),
        ("Abruy", "Buxorodagi qo'zg'olon boshlig'i"),
    ]),

    topic(6, "Mahalliy hokimliklarning tashkil topishi", TEXT[6], [
        tf("So'g'd hukmdori ixshid deb atalgan.", "T", "Farg'onada ham shunday."),
        tf("Choch Qashqadaryo vodiysida joylashgan.", "F", "U Chirchiq vodiysida."),
        tf("Rabot — shaharning tashqi qismi.", "T", "U yerda hunarmandlar yashagan."),
        tf("Toxariston poytaxti Samarqand edi.", "F", "Uning poytaxti Balx."),
        mcq("So'g'd ittifoqida nechta mulk bor edi?", ["11", "27", "15", "3"], "Samarqand, Buxoro va Kesh shu ittifoqda edi."),
        mcq("Ko'handiz nima?", ["Hokim qal'asi (ark)", "Bozor", "Kanal", "Tashqi devor"], "Shaharning eng mustahkam joyi."),
        mcq("Chochda malikaning tangaga tushirilishi nimani bildiradi?", ["U boshqaruvda qatnashganini", "U tanga yasaganini", "U savdogarligini", "U chet ellikligini"], "Malika vazirdek o'rin tutgan."),
        mcq("Eloq nimasi bilan mashhur edi?", ["Kumush konlari bilan", "Dengiz porti bilan", "Sholisi bilan", "Fillari bilan"], "U Ohangaron vodiysida."),
    ], terms=[
        ("Ixshid", "So'g'd va Farg'ona hukmdori"),
        ("Shahriston", "shaharning ichki qismi"),
        ("Rabot", "shahar atrofidagi qism"),
        ("Ko'handiz", "ark, hokim qal'asi"),
    ], dates=[("V–VII asrlar", "mustaqil hokimliklar davri")]),

    topic(7, "VI–VII asrlarda madaniy hayot", TEXT[7], [
        tf("Turkiy run yozuvi toshga o'yishga qulay bo'lgan.", "T", "Harflari burchakli."),
        tf("O'sha davrda qog'oz juda arzon edi.", "F", "U qimmat bo'lgan."),
        tf("Varaxsha ganch naqshlari bilan mashhur.", "T", "U Buxoro yaqinida."),
        tf("Aholining hammasi buddaviy edi.", "F", "Ko'pchilik zardushtiy, boshqa dinlar ham bor edi."),
        mcq("So'g'd hujjatlari qayerdan topilgan?", ["Mug' qal'asidan", "Misrdan", "Katdan", "Damashqdan"], "U Panjikent yaqinida."),
        mcq("So'g'd bolalari necha yoshdan o'qigan?", ["5", "10", "14", "20"], "20 yoshda savdoga yuborilgan."),
        mcq("Ajinatepada nima topilgan?", ["12 metrli budda haykali", "Oltin tangalar xazinasi", "Rim hammomi", "Kema"], "Buddaviylik san'ati yodgorligi."),
        mcq("Choch nimasi bilan Xitoyda tanilgan?", ["Raqsi bilan", "Yozuvi bilan", "Ipagi bilan", "Choyi bilan"], "\"Choch raqsi\" mashhur bo'lgan."),
    ], terms=[
        ("Run (ko'kturk) yozuvi", "qadimgi turkiy yozuv"),
        ("Moniylik", "yorug'lik va zulmat kurashi haqidagi din"),
        ("Ganch", "naqsh o'yiladigan qurilish materiali"),
    ], dates=[("VI–VII asrlar", "so'g'd, xorazm, toxar va run yozuvlari davri")]),
]
