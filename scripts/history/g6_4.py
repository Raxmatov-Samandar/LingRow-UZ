"""6-sinf «Qadimgi dunyo tarixi» — II bo'lim, Qadimgi Hindiston va Xitoy (15–18-§). Matn o'z so'zlarimiz bilan."""
from helpers import mcq, tf, topic

CHAPTER = "II bo'lim. Qadimgi Sharq va O'rta Osiyo"

TEXT = {
    15: [
        "## Hududi va tabiiy sharoiti",
        "Hindiston Osiyoning Hind va Gang daryolari vodiylaridagi qismini egallagan. Issiq iqlim va daryolar dehqonchilikning paydo bo'lishi va rivojlanishiga imkon bergan. Himolay tog'lari shimoldan esadigan sovuq shamollarni to'sib turadi, Gang vodiysidagi tropik o'rmonlar ulkan daraxtlar va rang-barang o'simliklarga boy bo'lgan.",
        "## Hind vodiysidagi eng qadimgi shaharlar",
        "Hind daryosi havzasining eng yirik qadimgi shaharlari — Mohenjodaro va Xarappa (mil. avv. 3-mingyillik). Ikkalasi ham mustahkam mudofaa devori va ichki qasr bilan himoyalangan; ko'chalar bilan ajratilgan mavzelarda pishiq va xom g'ishtdan qurilgan uylar, omborlar, saroy va ibodatxonalar topilgan. Katta va chiroyli Mohenjodaro hunarmandchilik va savdo markazi edi. Aholining asosiy mashg'uloti dehqonchilik bo'lib, hindlar shakarqamish va paxta yetishtirgan, fillarni qo'lga o'rgatgan. Mil. avv. XVIII asrdan keyin tez-tez bo'ladigan toshqinlar, o'rmon va changalzorlarning kengayishi natijasida Hind vodiysi shaharlari tanazzulga uchrab, butunlay xarobaga aylangan.",
        "## Diniy e'tiqodlar",
        "Qadimgi hindlar ham misrliklar va bobilliklar kabi tabiatni ma'budlar boshqaradi, deb ishongan. Rivoyatlarga ko'ra, Quyosh ma'budi har tong oltin aravada osmonga chiqib, tun zulmatini haydaydi va odamlarga issiqlik va yorug'lik beradi; momaqaldiroq ma'budi Indra osmondagi suvni ozod qilganda qurg'oqchilik tugaydi. Ba'zi ma'budlar hayvon qiyofasida tasavvur qilingan, masalan, donishmandlik ma'budi Ganeshaning boshi filnikiga o'xshaydi. Sigir muqaddas hayvon hisoblanib, uni o'ldirish jinoyat sanalgan. Hindlar jon bir tanadan boshqasiga ko'chadi, odam o'lgach hayvon, qumursqa yoki o'simlik bo'lib qayta tug'iladi, deb ishongan.",
        "## Kastalar",
        "Qadimgi hindlar mashg'ulotiga ko'ra to'rt tabaqaga — kasta (varna)ga bo'lingan: kohinlar — brahmanlar, jangchilar — kshatriylar, dehqon, hunarmand va savdogarlar — vayshiylar, xizmatkor va qullar — shudralar. E'tiqodga ko'ra, ularni oliy ma'bud Brahma o'z tanasining turli qismidan yaratgan: brahmanlarni og'zidan, kshatriylarni qo'llaridan, vayshiylarni qovurg'asidan, shudralarni tovonidan. Bolalar doim ota-onasining kastasiga mansub bo'lgan, bir kastadan boshqasiga o'tib bo'lmagan.",
        "Hech bir kastaga kirmaganlar \"chandal\", ya'ni \"hazar qilinadiganlar\" deb atalgan. Ular kasta vakillari bilan bir uyda yashay olmagan, bir dasturxonga o'tirolmagan va hech kim tasodifan tegib ketmasligi uchun uzoqdan ko'rinadigan alohida kiyim kiyishga majbur bo'lgan.",
    ],
    16: [
        "## Fan va madaniyat",
        "Qadimgi Hindistonda ilm-fan, ayniqsa astronomiya va matematika yuksalgan. Hindlar 360 kunlik taqvim tuzgan, sanash va hisoblash tizimi keng tarqalgan, juda katta sonlar uchun alohida belgilar ishlatilgan. Astronomlar Quyosh, yulduzlar va sayyoralar harakatini kuzatib, yil uzunligini aniqlagan; ular Oy nuri uning sirtiga tushgan quyosh nurining aksi ekanini ham bilgan.",
        "Tibbiyot ham rivojlangan: yozma manbalarda turli kasalliklar va jarrohlik asboblari tilga olinadi, hindlar shifobaxsh dorilar bilan davolagan. Hindistonda o'ylab topilgan, hindlar \"qo'shinning to'rt turi\" deb atagan o'yin bugun butun dunyoda shaxmat nomi bilan mashhur. Qadimiy hind tillari asosida yangi adabiy til — sanskrit yaratildi; \"Mahabharata\" va \"Ramayana\" dostonlari shu tilda yozilgan va bizgacha yetib kelgan.",
        "## \"Xudolarsiz din\"",
        "Jamiyat o'zgargani sari diniy e'tiqodlar ham o'zgardi. Mil. avv. VI asrda yangi din — buddaviylik paydo bo'ldi; u \"Budda\" (\"ma'rifatga erishgan\") taxallusini olgan shahzoda Siddhartha Gautama nomi bilan bog'liq. Rivoyatga ko'ra, shahzoda 20 yoshigacha otasining saroyida tashvishsiz yashagan. Bir kuni sayr chog'ida u munkillagan qariyani, bedavo kasalni va dafn marosimini ko'rib, inson azob chekishi va o'lishini angladi. Shundan so'ng saroyning farog'atli hayotidan voz kechib, hayot mazmunini izlab yo'lga chiqdi.",
        "Budda inson son-sanoqsiz marta tug'iladi va o'ladi, keyingi hayotda kim bo'lib tug'ilishi esa uning amallariga bog'liq, degan xulosaga keldi. Buddaviylarga ko'ra, inson yolg'on gapirmasligi, mol-dunyo to'plamasligi, tirik jon qonini to'kmasligi kerak; har qanday xohish azobga olib kelgani uchun xohishlardan voz kechish zarur. Dastlab buddaviylikda ma'bud bo'lmagan — ma'budlar inson azobini yengillata olmaydi, deb hisoblangan, shuning uchun u \"xudolarsiz din\" deyilgan. Lekin tez orada Buddaning o'ziga sig'inish boshlandi: ibodatxonalarda u nilufar gulida chordana qurib, ko'zini yumib, chuqur o'yga cho'mgan holda tasvirlanadi.",
    ],
    17: [
        "## Xitoyda sivilizatsiya kurtaklari",
        "Misr, Mesopotamiya va Hindistondagi kabi Xitoyda ham ilk sivilizatsiyalar katta daryolar — Xuanxe va Yanszi bo'ylarida vujudga kelgan. Mil. avv. 3-mingyillik oxirida Xuanxe havzasining o'rta qismida ilk davlat paydo bo'ldi. Uni Shan qabilasining boshlig'i bo'ysundirgan, shuning uchun davlat ham, uning bosh shahri ham Shan deb atalgan.",
        "To'xtovsiz bosqinchilik urushlari Shanni zaiflashtirdi. Bundan qo'shni chjou qabilasi foydalanib, Shan yerlarini bosib oldi va Chjou deb atalgan katta davlat tuzdi. Butun Shimoliy Xitoy unga qaragan. Yerlari ulkanligi sababli hukmdorlar davlatni \"Osmon ostidagi podsholik\", o'zlarini esa \"Osmon o'g'illari\" deb atagan.",
        "## Xitoy aholisi mashg'ulotlari",
        "Xitoyda dehqonchilik azaldan hurmatli va faxrli kasb hisoblangan. Asosiy ekinlar javdar va bug'doy bo'lgan, keyin Hindistondan keltirilgan urug' bilan sholi ekila boshlagan. Xitoyliklar choy daraxtini ham o'stirgan: uning bargidan tayyorlanadigan shifobaxsh ichimlik tez orada butun dunyoga tarqaldi. Tut daraxti yetishtirish asosiy mashg'ulotlardan biri edi: tut bargi bilan ipak qurti boqilgan, qurt o'ragan pilladan esa juda yengil va nafis mato — shoyi to'qilgan.",
        "## Xitoy \"ko'p podsholiklar\" davrida",
        "Mil. avv. VIII–VII asrlarda Chjou davlatida markaziy hokimiyat zaiflashdi, viloyat noiblari podshodan mustaqil bo'lishga intildi. Ko'chmanchilar hujumidan foydalangan chekka viloyatlar ajralib chiqib, o'z davlatlarini tuza boshladi. Shu sababli mil. avv. VII–V asrlar tarixda \"ko'p podsholiklar\" davri deb ataladi. So'ng \"kurashayotgan podsholiklar\" davri boshlandi: hokimiyat uchun mayda podsholiklar o'rtasidagi urushlar 200 yildan ortiq davom etdi. Bu davr mil. avv. III asrda Sin davlati hukmdori barcha raqiblarini yengib, yagona davlat tuzishi bilan tugadi.",
    ],
    18: [
        "## Markazlashgan davlatning tashkil topishi",
        "Xitoyni birlashtirgan hukmdor Sin Shixuandi — \"Sinning birinchi hukmdori\" nomini oldi; darslikda uning hukmronligi mil. avv. 246-yildan boshlangani ko'rsatilgan. U davlatni viloyatlarga bo'lib, har biriga o'z noibini tayinladi. Sin Shixuandi tirikligidayoq o'ziga maqbara qurdira boshlagan: hashamati va bezaklari bilan u Misr piramidalari bilan bellasha oladi. Maqbarani 720 ming kishi 37 yil davomida qurgan, u bir necha kvadrat kilometr maydonni egallaydi. Undan hukmdorni \"qo'riqlash\" uchun qo'yilgan 6 mingta sopol askar haykali topilgan.",
        "## Buyuk Xitoy devori",
        "Sin Shixuandi davlatni ko'chmanchi hunlar hujumidan himoya qilish uchun Shimoliy Xitoy bo'ylab qurilgan mudofaa devorini mustahkamlashni buyurgan. Devor qurilishi mil. avv. IV asrda boshlangan bo'lib, u tarixda Buyuk Xitoy devori deb ataladi. Uning balandligi 6–10 metr, qalinligi 5–8 metr, uzunligi qariyb 4000 kilometr. Qadimda u jiddiy to'siq bo'lgan: otliq qo'shinlar undan oshib o'tolmagan, ko'chmanchilar esa hali qal'alarni hujum bilan olishni bilmagan. Qurilishda yuz minglab dehqonlar majburan ishlatilgan.",
        "## Qadimgi Xitoy madaniyati",
        "Dehqonchilik, hunarmandchilik va qurilish ehtiyojlari ilmiy bilimlarni rivojlantirgan: Xitoyda matematika, astronomiya va geografiya taraqqiy etgan, me'morchilik va haykaltaroshlikda katta yutuqlarga erishilgan. Xitoy yozuvi so'z va jumlalarni ifodalovchi iyerogliflardan iborat bo'lgan. Avval bambuk taxtachalarga yozilgan, taxminan 2,5 ming yil oldin shoyiga mo'yqalam bilan yozishga o'tilgan, mil. avv. I asrda esa qog'oz ixtiro qilindi.",
        "Xitoyliklarning eng ajoyib ixtirolaridan biri — kompas. U magnitlangan temirdan yasalgan, uzun dastali katta qoshiqqa o'xshagan va kataklarga bo'lingan zarhal taxtachaga qo'yilgan; uning dastasi doim janubni ko'rsatgan. Xitoyda zilzilani oldindan aniqlaydigan asbob — seysmograf ham ixtiro qilingan.",
    ],
}

TOPICS = [
    topic(15, "Qadimgi Hindistondagi ilk sivilizatsiya", TEXT[15], [
        tf("Himolay tog'lari Hindistonni shimoldan esadigan sovuq shamollardan to'sib turadi.", "T", "Shunday."),
        tf("Hind kastalari orasida bir kastadan boshqasiga o'tish oson bo'lgan.", "F", "Bir kastadan boshqasiga o'tib bo'lmagan; bolalar ota-ona kastasida qolgan."),
        tf("Qadimgi hindlar sigirni muqaddas hayvon deb bilgan.", "T", "Sigirni o'ldirish jinoyat hisoblangan."),
        tf("Mohenjodaro aholisi 100 ming kishidan oshgan.", "N", "Aholi soni matnda aytilmagan."),
        mcq("Hind vodiysining eng yirik qadimgi shaharlari qaysilar?", ["Mohenjodaro va Xarappa", "Ur va Uruk", "Memfis va Fiva", "Shan va Chjou"], "Mohenjodaro va Xarappa."),
        mcq("Hind jamiyatida jangchilar kastasi qanday atalgan?", ["Kshatriylar", "Brahmanlar", "Vayshiylar", "Shudralar"], "Kshatriylar — jangchilar."),
        mcq("Donishmandlik ma'budi Ganesha qanday tasvirlangan?", ["Boshi filnikiga o'xshagan", "Oltin aravada", "Qora ho'kiz qiyofasida", "Sher tanali"], "Ganeshaning boshi filnikiga o'xshaydi."),
        mcq("Hech bir kastaga kirmaganlar qanday atalgan?", ["Chandallar", "Shudralar", "Brahmanlar", "Kshatriylar"], "Chandal — \"hazar qilinadiganlar\"."),
    ], terms=[
        ("Kasta (varna)", "Qadimgi Hindistondagi yopiq tabaqa"),
        ("Brahman", "kohin, hind ruhoniysi"),
        ("Shudra", "xizmatkor va qullar kastasi"),
        ("Chandal", "hech bir kastaga kirmagan, kamsitilgan odam"),
    ], dates=[
        ("Mil. avv. 3-mingyillik", "Mohenjodaro va Xarappa gullagan"),
        ("Mil. avv. XVIII asrdan keyin", "Hind vodiysi shaharlari xarobaga aylandi"),
    ], people=[
        ("Indra", "hindlarning momaqaldiroq ma'budi"),
        ("Brahma", "hindlarning oliy ma'budi"),
    ]),

    topic(16, "Qadimgi Hindiston madaniyati", TEXT[16], [
        tf("Shaxmat o'yini Hindistonda ixtiro qilingan.", "T", "Hindlar uni \"qo'shinning to'rt turi\" deb atagan."),
        tf("Hind taqvimi 365 kundan iborat bo'lgan.", "F", "Hindlar 360 kunlik taqvim tuzgan."),
        tf("Hind astronomlari Oy nuri quyosh nurining aksi ekanini bilgan.", "T", "Shunday."),
        tf("\"Ramayana\" dostoni Budda tomonidan yozilgan.", "N", "Dostonlar sanskritda yozilgani aytiladi, muallifi ko'rsatilmagan."),
        mcq("Buddaviylik qachon paydo bo'lgan?", ["Mil. avv. VI asrda", "Mil. avv. 3-mingyillikda", "Mil. avv. XVIII asrda", "Mil. avv. I asrda"], "Mil. avv. VI asrda."),
        mcq("Budda taxallusini olgan shahzodaning ismi nima?", ["Siddhartha Gautama", "Indra", "Ganesha", "Brahma"], "Siddhartha Gautama."),
        mcq("\"Mahabharata\" va \"Ramayana\" qaysi tilda yozilgan?", ["Sanskrit", "Shumer", "Yunon", "Fors"], "Sanskrit — qadimgi hind adabiy tili."),
        mcq("Nima uchun buddaviylik avval \"xudolarsiz din\" deyilgan?", ["Unda dastlab ma'bud bo'lmagan", "U taqiqlangan", "Unda ibodatxona bo'lmagan", "Uni faqat qullar qabul qilgan"], "Ma'budlar azobni yengillata olmaydi, deb hisoblangan."),
    ], terms=[
        ("Sanskrit", "qadimgi hind adabiy tili"),
        ("Buddaviylik", "Budda ta'limotiga asoslangan din"),
        ("Budda", "\"ma'rifatga erishgan\""),
    ], dates=[
        ("Mil. avv. VI asr", "buddaviylik paydo bo'ldi"),
    ], people=[
        ("Siddhartha Gautama (Budda)", "buddaviylik asoschisi"),
    ]),

    topic(17, "Qadimgi Xitoy sivilizatsiyalari", TEXT[17], [
        tf("Xitoyda ilk davlat Xuanxe daryosi havzasida paydo bo'lgan.", "T", "Mil. avv. 3-mingyillik oxirida."),
        tf("Sholi urug'i Xitoyga Misrdan keltirilgan.", "F", "Sholi urug'i Hindistondan keltirilgan."),
        tf("Chjou hukmdorlari o'zlarini \"Osmon o'g'illari\" deb atagan.", "T", "Davlat esa \"Osmon ostidagi podsholik\" deyilgan."),
        tf("Choyni birinchi bo'lib Chjou hukmdori tatib ko'rgan.", "N", "Bunday ma'lumot matnda yo'q."),
        mcq("Xitoydagi birinchi davlat qanday atalgan?", ["Shan", "Chjou", "Sin", "Xan"], "Shan qabilasi nomi bilan Shan."),
        mcq("\"Ko'p podsholiklar\" davri qaysi asrlarga to'g'ri keladi?", ["Mil. avv. VII–V asrlar", "Mil. avv. III–I asrlar", "Mil. avv. XVIII–XVI asrlar", "Milodiy I–III asrlar"], "Mil. avv. VII–V asrlar."),
        mcq("Shoyi nimadan tayyorlanadi?", ["Ipak qurti pillasidan", "Kanopdan", "Paxtadan", "Jundan"], "Tut bargi bilan boqilgan ipak qurti pillasidan."),
        mcq("\"Kurashayotgan podsholiklar\" o'rtasidagi urushlar qancha davom etgan?", ["200 yildan ortiq", "10 yil", "50 yil", "1000 yil"], "200 yildan uzoq."),
    ], terms=[
        ("Shoyi", "ipak qurti pillasidan to'qilgan nafis mato"),
        ("Noib", "hukmdor tayinlagan viloyat boshlig'i"),
    ], dates=[
        ("Mil. avv. 3-mingyillik oxiri", "Xitoyda ilk davlat paydo bo'ldi"),
        ("Mil. avv. VII–V asrlar", "\"ko'p podsholiklar\" davri"),
        ("Mil. avv. III asr", "Sin hukmdori Xitoyni birlashtirdi"),
    ]),

    topic(18, "Miloddan avvalgi III asrda Xitoy", TEXT[18], [
        tf("\"Sin Shixuandi\" nomi \"Sinning birinchi hukmdori\" degan ma'noni bildiradi.", "T", "Shunday."),
        tf("Buyuk Xitoy devorining uzunligi qariyb 400 kilometr.", "F", "Uning uzunligi qariyb 4000 kilometr."),
        tf("Sin Shixuandi maqbarasidan 6 mingta sopol askar haykali topilgan.", "T", "Ular hukmdorni \"qo'riqlash\" uchun qo'yilgan."),
        tf("Kompasni Sin Shixuandi ixtiro qilgan.", "N", "Kompasni xitoyliklar ixtiro qilgani aytiladi, ixtirochi ko'rsatilmagan."),
        mcq("Sin Shixuandi maqbarasini necha kishi qurgan?", ["720 ming", "6 ming", "100 ming", "37 ming"], "720 ming kishi 37 yil davomida."),
        mcq("Buyuk Xitoy devori kimlardan himoya qilish uchun qurilgan?", ["Ko'chmanchi hunlardan", "Hindlardan", "Forslardan", "Misrliklardan"], "Ko'chmanchi hunlar hujumidan."),
        mcq("Qog'oz Xitoyda qachon ixtiro qilingan?", ["Mil. avv. I asrda", "Mil. avv. IV asrda", "Mil. avv. 3-mingyillikda", "Milodiy V asrda"], "Mil. avv. I asrda."),
        mcq("Xitoy kompasining dastasi qaysi tomonni ko'rsatgan?", ["Janubni", "Shimolni", "Sharqni", "G'arbni"], "Dasta doim janubni ko'rsatgan."),
    ], terms=[
        ("Kompas", "tomonlarni aniqlaydigan asbob"),
        ("Seysmograf", "zilzilani aniqlaydigan asbob"),
        ("Mo'yqalam", "yozish va rasm chizish uchun cho'tka"),
    ], dates=[
        ("Mil. avv. IV asr", "Buyuk Xitoy devori qurila boshladi"),
        ("Mil. avv. 246-yil", "Sin Shixuandi hukmronligi boshlandi (darslik bo'yicha)"),
        ("Mil. avv. I asr", "qog'oz ixtiro qilindi"),
    ], people=[
        ("Sin Shixuandi", "Xitoyni birlashtirgan \"Sinning birinchi hukmdori\""),
    ]),
]
