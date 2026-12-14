"""6-sinf «Qadimgi dunyo tarixi» — V bo'lim, Qadimgi Rim (43–50-§). Matn o'z so'zlarimiz bilan."""
from helpers import mcq, tf, topic

CHAPTER = "V bo'lim. Qadimgi Rim"

TEXT = {
    43: [
        "## Tabiiy sharoiti va qadimgi aholisi",
        "Italiya iqlimi iliq Apennin yarimorolini to'liq egallaydi: bu yerda na qurg'oqchilik, na qattiq sovuq bo'lgan. Unumdor tuproq va mo'l oziq-ovqat tufayli qadimgi italiyaliklarning asosiy mashg'uloti ko'p asrlar davomida dehqonchilik va chorvachilik bo'lgan. \"Italiya\" so'zi \"buzoqchalar mamlakati\" degan ma'noni beradi: bu yerga koloniya qurgan yunonlar sigir boqish uchun ajoyib o'tloqlar topgan. Yarimorolning eng katta daryosi — Po, unda yashagan qabilalar italiklar deb atalgan.",
        "Italiyaning shimoli-g'arbida dehqonchilik bilan shug'ullangan etrusklar yashagan; ular mil. avv. VIII asrda 12 ta shahar-davlat tuzgan. Sharq bilan erkin savdo qilish uchun etrusklar yunon koloniyalariga qarshi kurash boshladi, ularga Shimoliy Afrikadagi Finikiya koloniyasi — Karfagen ham qo'shildi. Avvaliga ular g'alaba qozongan bo'lsa-da, tez orada yunonlar ularni quruqlikda ham, dengizda ham yengdi.",
        "## Rimga asos solinishi",
        "Rim Tibr daryosi bo'yidagi dehqon manzilgohlarining birlashuvidan paydo bo'lgan. Uning yettita tepalikda joylashgani himoya uchun qulay edi, daryo va botqoqlar qo'shni qabilalar hujumidan to'sib turgan. Rivoyatga ko'ra, Rimga mil. avv. 753-yilda aka-uka egizaklar Romul va Rem asos solgan: chaqaloqlarni savatga solib Tibr bo'yiga tashlab ketishgan, ularni ona bo'ri emizib boqqan, keyin bir cho'pon topib tarbiyalagan. Ulg'aygach, ular Tibr bo'yida shahar qurishga ahd qilgan. Egizaklarni emizgan ona bo'ri bugun ham Rimning ramzi hisoblanadi. Shahar kattalashgach, Kapitoliy tepaligida himoya uchun qal'a qurilgan.",
        "## Qadimgi Rimda boshqaruv",
        "Dastlab rimliklar o'z hukmdorlarini saylagan, ular bir vaqtning o'zida harbiy boshliq, sudya va kohin bo'lgan. \"Mag'rur\" laqabli Tarkviniy saylangan hukmdorni o'ldirib, hokimiyatni egalladi. G'azablangan aholi qo'zg'olon ko'tarib, uni shahardan quvdi va hokimiyat bir kishi qo'lida to'planmaydigan boshqaruvga o'tishga qaror qildi. Mil. avv. 509-yilda podsho hokimiyatining ag'darilishi Rim respublikasiga asos bo'ldi.",
    ],
    44: [
        "## Respublikani boshqarish",
        "Rimda muhim masalalar Xalq majlisida muhokama qilingan: u urush e'lon qilgan, sulh tuzgan, qonunlarni qabul qilgan va bekor qilgan, mansabdorlarni tayinlagan; uning qarorlarini Senat tasdiqlagan. Lotincha \"senat\" — \"oqsoqollar kengashi\" degani. Rimning tub aholisi patritsiylar, ko'chib kelganlar va ularning avlodlari plebeylar deb atalgan, boshqaruvda dastlab faqat patritsiylar qatnashgan. Mil. avv. VI asr oxiridan Rim respublika deb atala boshladi: lotincha \"res publica\" — \"xalq ishi, umumiy ish\". Jamiyatda senatorlar, patritsiylar va boyigan plebeylar, plebeylar fuqaro hisoblangan, qullar va ozod qilingan qullar esa fuqaro bo'lmagan.",
        "Xalq majlisi patritsiylardan ikki kishini bir yilga hokim — konsul etib saylagan. Boylar saylovchilarni bepul tushlik va sovg'alar bilan o'z tomoniga og'dirishga urinardi. Saylov kuni nomzodlar \"kandida\" deb ataluvchi oq libos kiygan — oq rang vijdonning pokligini bildirgan; bugungi \"kandidat\" (nomzod) so'zi shundan kelib chiqqan.",
        "## Konsullar",
        "Senat katta hokimiyatga ega edi: biror qonun Senatda muhokama qilinmay turib Xalq majlisida qabul qilinmagan. Davlatni bevosita konsullar boshqargan. Avval Senatga eng tajribali va hurmatli kishilar kirgan bo'lsa, keyinchalik sobiq konsullar saylovsiz Senatga kirib, umrbod senatorga aylanadigan bo'ldi. Urush yoki xalq qo'zg'oloni paytida cheklanmagan hokimiyatli diktator va uning o'rinbosari — otliqlar boshlig'i tayinlangan, lekin diktator olti oydan ortiq hokimiyatda tura olmagan.",
        "Har bir konsulni 12 kishilik faxriy qo'riqchilar — liktorlar kuzatib yurgan; ular yelkasida o'rtasiga boltacha qistirilgan xivich bog'lamini ko'tarib, konsulning jazolash huquqini ramziy ko'rsatgan. Ikki konsul muhim masalalarni o'zaro maslahatlashib hal qilgan, bir yil davomida davlatni boshqarib, sud qilgan, urush paytida qo'shinga qo'mondonlik qilgan va har yili Xalq majlisiga hisobot bergan. Kambag'al rimliklar manfaatini xalq tribunlari himoya qilgan: ular teng va yashirin ovoz bilan saylangan va \"veto\" (\"taqiqlayman\") deyish orqali qonun qabul qilinishini to'xtata olgan.",
        "## \"12 jadval qonunlari\"",
        "Dastlab Rim qonunlari og'zaki bo'lib, sudlarda qatnashgan patritsiylar ko'pincha adolatsiz hukm chiqargan. Plebeylar talabi bilan Senat yozma qonunlar tuzish uchun o'n patritsiydan iborat hay'at tuzdi, lekin patritsiylar baribir mansabini suiiste'mol qilaverdi. Shunda asosan plebeylardan iborat qo'shin isyon ko'tarib, Rim yaqinidagi Muqaddas tog'ga ketdi va o'z qonunlari bilan yangi shahar qurishini aytib ogohlantirdi. Natijada 12 ta mis lavhaga o'yilgan qonunlar hamma ko'rishi uchun Rimning markaziy maydoni — forumga qo'yildi. Bu qonunlar xususiy mulkni daxlsiz deb e'lon qilgan, ammo patritsiy va plebeylar tengsizligini mustahkamlagan. Faqat mil. avv. III asr boshida barcha fuqarolar qonun oldida teng deb tan olindi.",
    ],
    45: [
        "## Shaharlardagi hayot",
        "Davlat kengaygani sari shaharlar ko'paydi; ular oldindan puxta tuzilgan reja asosida qurilgan. Shaharlarda jamoat va turar joy binolari, ibodatxonalar, hammomlar, savdo rastalari va dorixonalar bo'lgan. Ko'pchilik 2–3 qavatli uylarda yashagan, boylar esa koshonalar qurgan: ularda pol isitilgan, quvurlardan suv kelgan, uylar shisha yoki tosh parchalaridan ishlangan mozaikalar bilan, villalar devorlari esa xom suvoqqa chizilgan freskalar bilan bezatilgan. Har bir shahar markazida bozor, xalq yig'iladigan joy va bosh ibodatxona joylashgan forum bo'lgan. Suv shaharga ko'p qavatli ko'prikka o'xshash akveduk orqali kelgan.",
        "Rim bozorlarida qullarga talab katta edi, har bir shaharda qul bozori bo'lgan. Kiyim kishining jamiyatdagi o'rnini ko'rsatgan: o'g'il bolalar 14 yoshgacha pushti yo'lli toga kiygan, 14 yoshda voyaga yetgan hisoblanib, oppoq toga kiyishgan; shunday togani senatorlar ham kiygan. Ayollar turli rangdagi ko'ylak kiyib, bosh va yelkasiga ro'mol tashlagan.",
        "## Qadimgi rimliklarning e'tiqodlari",
        "Rimliklar kundalik hayotda ma'budlardan madad so'rab, ularga ulug'vor ibodatxonalar qurgan; ularning dini yunonlar diniga o'xshaydi. Muhim ishdan oldin qurbonlik qilingan. Har bir ma'bud hayotning ma'lum sohasini boshqargan: masalan, jangda yengilsalar, urush ma'budi Marsning jahlini chiqardik, deb o'ylashgan. Osmon, momaqaldiroq va yashin podshosi — bosh ma'bud Yupiter Rim davlatining homiysi hisoblangan. Neptun — dengiz, Diana — ov, Merkuriy — savdo, Vulqon — olov va temirchilik ma'budi, Vesta esa xonadon o'chog'ining homiysi bo'lgan.",
        "## Diniy marosimlar",
        "Marosimlar qat'iy qoidalar asosida o'tkazilgan va ularni kohinlar — pontifiklar nazorat qilgan: ular bayramlar taqvimi va marosimlar tartibini tuzgan. 5 tadan 15 tagacha ruhoniydan iborat pontifiklar hay'atini buyuk pontifik boshqargan; u ma'budlar bilan maslahatlashib xulosa beradi, deb ishonilgan. Har bir muhim ish fol ochishdan boshlangan: kohin-avgurlar qushlar parvozi, momaqaldiroq, chaqmoq, muqaddas qushlarning don cho'qishi va aks-sadoga qarab bashorat qilgan; alomat yomon bo'lsa, ish kechiktirilgan. Vesta ibodatxonasida muqaddas olov saqlangan: u yonib tursa, hayot davom etadi, deb hisoblangan.",
    ],
    46: [
        "## Rimda quldorlik",
        "Qadimgi Misrda ham, Yunonistonda ham Rimdagichalik ko'p qul bo'lmagan: zafarli yurishlar natijasida qullar soni keskin oshgan. Ozod rimliklar qulni xo'jayin ixtiyoridagi buyum deb bilgan, qullar juda arzon bo'lgani uchun qadrlanmagan. Haq olmaydigan qullarda mehnatdan manfaatdorlik bo'lmagan, ular imkon qadar kam va yomon ishlagan, mehnat unumi pasayib, qul mehnati quldorlarga foyda keltirmay qo'ydi.",
        "Qo'zg'olondan qo'rqqan va hosilni oshirishni istagan yer egalari yerlarini kichik bo'laklarga bo'lib, ozod kambag'allarga ijaraga bera boshladi. Bu mayda ijarachilar — kolonlar yerni qancha yaxshi ishlasa, hosilning shuncha ko'p qismi o'ziga qolgan; yer uchun ular egasiga mahsulot bilan to'lagan. Ayrim xo'jayinlar qullarga ham kichik yer berib, mustaqil ishlashga ruxsat bergan: o'z asbobi, urug'i va oilasi bor bunday qullar \"kulbali qullar\" deyilgan. Ular ham yer uchun haq to'lagan, ammo taqdiri xo'jayin qo'lida edi. Qullar va kolonlar Rimning eng ezilgan aholisi bo'lib qoldi va birgalikda quldorlarga qarshi kurash boshladi.",
        "## Gladiatorlar janglari",
        "Rimliklarning sevimli tomoshasi gladiatorlar jangi edi. Gladiatorlarning ko'pi qul yoki jinoyatchi bo'lib, ular maxsus yopiq maktablarda tayyorlanib, tomoshabinlarni xursand qilish uchun bir-biri bilan olishishga majbur qilingan. Yengilgan gladiatorning taqdirini tomoshabinlar hal qilgan: ko'pchilik bosh barmog'ini yuqoriga ko'tarsa, u tirik qolgan, pastga qaratsa, o'ldirilgan. Janglar ulkan tosh stadionlar — amfiteatrlarda bo'lgan, ularning eng kattasi 50 ming kishilik Kolizey edi.",
        "Qiziqarli bo'lishi uchun kuchi teng, ammo turlicha qurollangan raqiblar to'qnashtirilgan: biri qilich va qalqon bilan, boshqasi to'r va uch tishli nayza (changak) bilan. To'rli gladiator himoyasiz bo'lsa-da, raqibini to'rga o'rab, changak bilan yengishi mumkin edi. Ba'zan katta guruhlar jang qilgan, gladiatorlar arslon, qoplon va g'azablangan ho'kizlar bilan ham olishgan.",
        "## Spartak qo'zg'oloni",
        "Mil. avv. 74-yilda boshlangan Spartak qo'zg'oloni qadimgi dunyoning eng ommaviy va uyushgan qo'zg'olonlaridan biri bo'ldi. Rim qo'shinida xizmat qilishdan bosh tortgani uchun Kapuya shahridagi gladiatorlar maktabiga sotilgan frakiyalik qul Spartak qullarni qo'zg'olonga chorladi. Reja fosh bo'lgach, u 200 ga yaqin safdoshi bilan qorovullarga hujum qilib qochdi va Vezuviy tog'iga chiqib oldi; ularga boshqa qullar ham qo'shila boshladi.",
        "Qo'zg'olonchilarni bostirish uchun yuborilgan uch ming kishilik qo'shin tog' etagida lager qurib, qamal boshladi. Spartak dadil yo'l topdi: qullar uzum novdasidan narvon to'qib, ko'rinmaydigan tomondan pastga tushdi va rimliklarga orqadan zarba berib, ularni tor-mor etdi. Keyin Spartakka qarshi tajribali sarkarda Mark Krass boshchiligida ko'p ming kishilik qo'shin yuborildi. Mil. avv. 71-yil bahoridagi hal qiluvchi jangda qo'zg'olonchilar yengildi va Spartak halok bo'ldi.",
    ],
    47: [
        "## Sabablari",
        "Qullar qo'zg'olonlari quldorlarni qattiq qo'rqitdi va ular kuchli hokimiyat — harbiy diktatura zarurligini o'ylay boshladi. Senatorlar va oz sonli mansabdorlar ulkan davlatni yaxshi boshqara olmasdi. Mil. avv. I asrda doimiy yollanma qo'shinlarga tayangan sarkardalar haqiqiy kuchga aylandi. Yollanma askarlarni davlat qudrati emas, faqat o'lja qiziqtirgan, ular uchun kim bilan jang qilish yoki kimni talashning farqi bo'lmagan.",
        "## Sezar hokimiyatining qaror topishi",
        "Spartak qo'zg'oloni bostirilgach, Krass va Pompey uzoq vaqt hokimiyat uchun kurashdi, lekin Krass urushlardan birida halok bo'ldi va Pompeyning yagona xavfli raqibi Sezar bo'lib qoldi. Mil. avv. 49-yilda Galliyadagi zafarli urushdan qaytayotgan Yuliy Sezar Rimga boruvchi yo'ldagi Rubikon daryosidan \"Qur'a tashlandi!\" deb kechib o'tdi va yakkahokimlik uchun ochiq kurash boshladi. Rim aholisining qo'llab-quvvatlashi hal qiluvchi bo'ldi, Pompey qo'shinlari esa Ispaniyada edi.",
        "Sezar cheklanmagan hokimiyatli diktatorga aylandi: uning irodasi qonun kuchiga ega bo'ldi, u mansabdorlarni saylovsiz tayinladi va Senat hamda Xalq majlisiga hisob bermay qo'ydi. Norozi senatorlar Sezarni o'ldirib, Senat mavqeyini qaytarish uchun fitna tuzdi; unga Sezarning yaqin do'sti Brut boshchilik qildi. Mil. avv. 44-yilda Senat majlisida fitnachilar Sezarni xanjar bilan o'ldirdi va sarkardalar o'rtasidagi kurash fuqarolar urushiga aylandi.",
        "## Hokimiyat uchun kurashning oqibatlari",
        "Brut respublikani tiklamoqchi bo'ldi, lekin Sezar davrida boyigan ko'p senatorlar eski tartibni istamadi. Sezarning jiyani Oktavian Mark Antoniy bilan ittifoq tuzib, Shimoliy Yunonistonda qo'shin to'plagan Brut va respublikachilarni yengdi. Keyin Oktavian davlatning g'arbiy, Antoniy esa sharqiy qismini boshqara boshladi. Antoniy Misr malikasi Kleopatraga uylanib, unga Rimning sharqiy provinsiyalarini sovg'a qildi, bu Oktavianning g'azabini qo'zg'adi. Yunoniston qirg'oqlaridagi dengiz jangi qizigan paytda Antoniy va Kleopatra Aleksandriyaga qochdi, ularning qo'shini va floti Oktavianga taslim bo'ldi. Keyingi yili Oktavian Misrga keldi, Antoniy va Kleopatra o'zini o'ldirdi va Misr Rim provinsiyasiga aylandi.",
        "Shu tariqa Oktavian Rimning yakka hukmdori bo'ldi; darslikda u mil. avv. 29-yilda Senatdan imperator unvoni va Avgust nomini olgani ko'rsatilgan. U Rim imperiyasining asoschisi sifatida islohotlar o'tkazdi, ko'plab saroy va ibodatxonalar qurdirdi. Uning vorislari Kaligula va Neron davrida imperiya inqirozga yuz tutdi, faqat milodiy II asr boshida Rim qudrati tiklanib, bu asr imperiyaning \"oltin asri\" deb ataldi. Milodiy 98-yilda taxtga chiqqan Trayan Dunay bo'yidagi daklar bilan urushdi — bu urush manzaralari balandligi 40 metrli Trayan ustunida tasvirlangan. Uning davrida Suriya va Mesopotamiya imperiyaga qo'shildi, Parfiya bilan urush muvaffaqiyatli kechdi.",
    ],
    48: [
        "## Imperiyaning tanazzuli",
        "Trayandan keyin rimliklar yirik bosqinchilik urushlari olib bormadi, milodiy III asrda esa imperiya qudrati zaiflasha boshladi. Endi imperatorni armiya saylar, armiya ichida ham guruhlar o'zaro kurashardi. Imperiyaning shimoli-g'arbiy chegaralarida ko'chmanchi qabilalar paydo bo'ldi; rimliklar ularni \"varvarlar\" deb atab, chegarada katta qo'shin saqlashga majbur bo'ldi. Avval yunonlar tilini tushunmagan barcha xalqlarni shunday atagan bo'lsa, rimliklar madaniy jihatdan ancha past bosqichdagi xalqlarni \"varvar\" deyishgan.",
        "## G'arbiy va Sharqiy Rim imperiyalari",
        "Imperator Konstantin davrida, milodiy 330-yilda Bosfor bo'g'ozidagi Vizantiy shahri imperiya poytaxti deb e'lon qilindi. Imperator buyrug'i bilan eski binolar buzilib, yangi shahar qurildi va u Konstantinopol deb ataldi. Ulkan imperiyani bir joydan boshqarish qiyin edi: milodiy 395-yilda imperator Feodosiy vafotidan keyin imperiya uning ikki o'g'li o'rtasida G'arbiy va Sharqiy qismlarga bo'lindi. G'arbiy qismga Italiya, G'arbiy Yevropa va Shimoliy Afrika viloyatlari, Sharqiy qismga Bolqon yarimoroli, Kichik Osiyo va Misr kirdi. Sharqiy imperiyada yagona imperator hokimiyati saqlandi, G'arbiy imperiya esa alohida davlatlarga parchalana boshladi.",
        "## Gotlar Rimda",
        "Milodiy 410-yilda Alarix boshchiligidagi german qabilalari — gotlar Rimni qamal qildi. Rimliklar muzokara olib borayotgan paytda tunda qullar darvozani ochib berdi va bosqinchilar shaharni uch kun taladi: haykallar sindirildi, bebaho kitoblar yoqildi, Rim huvillab qoldi. Teatr va kutubxonani ko'rmagan savodsiz germanlar Rim binolari va san'at asarlarining go'zalligini qadrlay olmadi: ibodatxona va kutubxonalarning toshlarini o'z qo'rg'onlari devorlari uchun olib ketishdi, kitob va haykallar yo'q bo'lib ketdi.",
        "## G'arbiy Rim imperiyasining qulashi",
        "Gotlarning Rimni egallashi imperiya aholisini larzaga soldi: asrlar davomida barcha raqiblarini yengib, o'zini jahon hukmdori hisoblagan rimliklar o'z shahrini \"boqiy shahar\" deb bilardi, ko'pchilik Rim qulasa, butun dunyo halok bo'ladi, deb ishongan. Alarixdan keyin yanada dahshatli dushman — Attila boshchiligidagi hunlar 452-yilda paydo bo'ldi. Milodiy 455-yilda german qabilalaridan vandallar Rimni ikki hafta taladi va olib ketolmaganini yo'q qildi.",
        "Milodiy 476-yilda Rimdagi yollanma german qo'shini sarkardasi Odoakr so'nggi imperator Romulni taxtdan ag'darib, imperatorlik nishonlarini Konstantinopolga jo'natdi; G'arbiy Rim yerlarini german qabilalari egalladi. Shu tariqa 476-yil G'arbiy Rim imperiyasining qulashi va qadimgi dunyo tarixining yakuni sifatida tarixga kirdi — shundan o'rta asrlar tarixi boshlanadi.",
    ],
    49: [
        "## Rimliklarning turmush tarzi",
        "Qadimda rimlik zodagonlar — patritsiylar bir qavatli oddiy uylarda yashagan, xo'jaliklarida qullar ham ko'p bo'lmagan. Vaqt o'tib turmush keskin o'zgardi: boylar yashaydigan tepaliklarda havosi toza tomoshabog' va chorbog'lar paydo bo'ldi, imperatorning yaqinlari hashamatli koshonalarga ega bo'ldi. Oddiy rimliklar tepaliklar orasidagi tor ko'chali pastliklarda yashagan. Imperatorlar poytaxt aholisi uchun \"terma\" deb atalgan ko'rkam hammomlar qurdirgan (yunoncha \"termos\" — issiq). Arzon to'lov evaziga har bir rimlik termaga kira olgan, u yerda basseyn, sport zallari va o'qish uchun kutubxona bo'lgan.",
        "## Ta'lim",
        "Kambag'allarning bolalari ota-onasiga xo'jalikda yordam bergani uchun maktabda o'qimagan, boylarning bolalari esa 6 yoshdan maktabga borgan. Ular mum qoplangan taxtachaga stil deb ataladigan metall tayoqcha bilan harflarni o'yib yozgan. Ko'pchilik o'qish, yozish va hisobni o'rgangach, ta'limni tugatgan; ayrimlar o'rta maktab — grammatikada tarix, geografiya, geometriya, musiqa va astronomiyani o'rgangan.",
        "## Me'morchilik va haykaltaroshlik",
        "Rim imperiyasida qurilish ayniqsa rivojlangan: amfiteatrlar, sirklar, teatrlar, ibodatxonalar, saroylar, triumf arkalari va ko'p qavatli uylar qurilgan, shaharlar baland devorlar bilan o'ralgan. Rim me'morchiligi yunon me'morchiligidan binolarining rang-barangligi va hashamati bilan farq qilgan. Milodiy I asrda Rim eng yirik va aholisi eng ko'p shahar bo'lib, \"Barcha yo'llar Rimga boradi\" degan maqol paydo bo'lgan. Yo'llar o'rmon, tog' va botqoqlar orqali o'tkazilgan. Nishablik asosida qurilgan suv quvurlari orqali tog' buloqlaridan suv o'zi oqib kelgan, jar va vodiylardan esa ko'prik-akveduklar orqali o'tkazilgan.",
        "Toshdan ulkan ko'prik qurish qimmat va uzoq bo'lgani uchun rimliklar yangi material — betonni ixtiro qilgan: qotgach u toshdan ham mustahkam bo'lgan va tez, pishiq qurish imkonini bergan. Beton tufayli ustunsiz gumbazli shiftlar qurila boshlandi; \"barcha xudolar ibodatxonasi\" — Panteon shunday qurilgan. Rimning eng katta amfiteatri Kolizey hozirgacha saqlangan. Rimda mashhur tarixiy asarlar ham yaratilgan: Tit Liviy \"Rim tarixi\"ni, Plutarx yunon va rim sarkardalari hayoti haqidagi kitobni, Kvint Kursiy Ruf \"Makedoniyalik Aleksandr tarixi\"ni yozgan; bu asarlar bizgacha yetib kelgan.",
        "## Xristianlikning vujudga kelishi",
        "Milodiy I asr boshida Rimga qaram Falastinning Vifleyem shahrida Iso tug'ilgani haqidagi rivoyatlar tarqaldi. Rivoyatlarga ko'ra, u 30 yoshida o'n ikki shogirdi bilan Falastin bo'ylab yurib, odamlarga diniy ta'limotini so'zlagan va mo'jizalar ko'rsatgan. Mahalliy ruhoniylar uni diniy haqiqatlarni buzishda ayblab, o'limga hukm qilgan, Rim noibi Pontiy Pilat hukmni tasdiqlagan. Xristianlar e'tiqodiga ko'ra, Iso Golgofa tog'idagi g'orga dafn etilgach, uchinchi kuni tirilib, osmonga ko'tarilgan. Iso haqidagi rivoyatlar Yevangeliya (Injil) — yunoncha \"xush xabar\" deb ataladi.",
        "Iso ta'limoti izdoshlari xristianlar, uning shogirdlari apostollar (havoriylar) deb atalgan, jamoalarga yepiskoplar boshchilik qilgan. Milodiy I asr xristianlik paydo bo'lgan davr hisoblanadi. Rim hukmdorlari xristianlarni ta'qib qilib, yirtqich hayvonlarga tashlagan va qiynoqqa solgan, bu xalqning noroziligini uyg'otgan. Milodiy 313-yilda imperator Konstantin xristianlikni boshqa dinlar bilan teng deb e'lon qilgan farmon chiqardi va xristianlar ochiq ibodat qilish, ibodatxona qurish imkoniga ega bo'ldi.",
    ],
}

TOPICS = [
    topic(43, "Qadimgi Italiya va uning aholisi", TEXT[43], [
        tf("\"Italiya\" so'zi \"buzoqchalar mamlakati\" degan ma'noni beradi.", "T", "Yunonlar bu yerda ajoyib o'tloqlar topgan."),
        tf("Rim Po daryosi bo'yida vujudga kelgan.", "F", "Rim Tibr daryosi bo'yida paydo bo'lgan; Po — yarimorolning eng katta daryosi."),
        tf("Ona bo'ri Rimning ramzi hisoblanadi.", "T", "Rivoyatga ko'ra, u Romul va Remni emizgan."),
        tf("Romul Rimni 40 yil boshqargan.", "N", "Bunday ma'lumot matnda yo'q."),
        mcq("Rivoyatga ko'ra, Rimga qachon asos solingan?", ["Mil. avv. 753-yilda", "Mil. avv. 509-yilda", "Mil. avv. 776-yilda", "Mil. avv. 490-yilda"], "Mil. avv. 753-yilda."),
        mcq("Rim respublikasi qachon vujudga kelgan?", ["Mil. avv. 509-yilda", "Mil. avv. 753-yilda", "Mil. avv. 44-yilda", "Mil. avv. 29-yilda"], "Mil. avv. 509-yilda podsho ag'darilgach."),
        mcq("Italiyaning shimoli-g'arbida yashab, 12 ta shahar-davlat tuzgan xalq kimlar?", ["Etrusklar", "Ellinlar", "Gotlar", "Doriylar"], "Etrusklar."),
        mcq("Rimliklar haydab yuborgan hukmdor kim?", ["Tarkviniy", "Romul", "Sezar", "Neron"], "\"Mag'rur\" laqabli Tarkviniy."),
    ], terms=[
        ("Italiklar", "Apennin yarimoroli qabilalari"),
        ("Etrusklar", "Italiya shimoli-g'arbidagi qadimgi xalq"),
        ("Respublika", "saylanadigan rahbarlar boshqaradigan davlat"),
    ], dates=[
        ("Mil. avv. VIII asr", "etrusklarning 12 shahar-davlati"),
        ("Mil. avv. 753-yil", "Rimga asos solindi (rivoyat)"),
        ("Mil. avv. 509-yil", "Rim respublikasi"),
    ], people=[
        ("Romul va Rem", "rivoyatdagi Rim asoschilari"),
        ("Tarkviniy", "quvib chiqarilgan Rim hukmdori"),
    ]),

    topic(44, "Rim respublikasi", TEXT[44], [
        tf("Rimda har yili ikki konsul saylangan.", "T", "Ular bir yil muddatga saylangan."),
        tf("Diktator umrbod hokimiyatda bo'la olgan.", "F", "Diktator olti oydan ortiq hokimiyatda tura olmagan."),
        tf("Xalq tribuni \"veto\" deb qonun qabul qilinishini to'xtata olgan.", "T", "\"Veto\" — \"taqiqlayman\"."),
        tf("\"12 jadval qonunlari\"ni Romul yozgan.", "N", "Ularni o'n patritsiydan iborat hay'at tuzgan; Romul haqida gap yo'q."),
        mcq("Lotincha \"senat\" so'zi nimani bildiradi?", ["Oqsoqollar kengashi", "Xalq ishi", "Taqiqlayman", "Umumiy maydon"], "\"Oqsoqollar kengashi\"."),
        mcq("Rimning tub aholisi qanday atalgan?", ["Patritsiylar", "Plebeylar", "Kolonlar", "Liktorlar"], "Patritsiylar; ko'chib kelganlar — plebeylar."),
        mcq("Konsulni kuzatib yurgan faxriy qo'riqchilar kimlar?", ["Liktorlar", "Tribunlar", "Avgurlar", "Pontifiklar"], "12 nafar liktor."),
        mcq("\"Kandidat\" so'zi qayerdan kelib chiqqan?", ["Nomzodlarning oq libosi \"kandida\"dan", "Senat nomidan", "Bir konsul ismidan", "Forum nomidan"], "Saylovda nomzodlar kiygan oq libos — \"kandida\"dan."),
    ], terms=[
        ("Senat", "\"oqsoqollar kengashi\""),
        ("Konsul", "bir yilga saylanadigan Rim hukmdori"),
        ("Diktator", "favqulodda paytda cheklanmagan hokimiyat olgan rahbar"),
        ("Veto", "\"taqiqlayman\""),
        ("Forum", "Rimning markaziy maydoni"),
        ("Plebey", "Rimga ko'chib kelganlar va ularning avlodi"),
    ], dates=[
        ("Mil. avv. VI asr oxiri", "Rim respublika deb atala boshladi"),
        ("Mil. avv. III asr boshi", "barcha fuqarolar qonun oldida teng deb tan olindi"),
    ]),

    topic(45, "Rim respublikasida hayot", TEXT[45], [
        tf("Rim shaharlariga suv akveduklar orqali kelgan.", "T", "Akveduk — ko'p qavatli ko'prikka o'xshash suv o'tkazgich."),
        tf("Rimlik o'g'il bolalar 14 yoshgacha oppoq toga kiygan.", "F", "14 yoshgacha pushti yo'lli toga, keyin oppoq toga kiyishgan."),
        tf("Vesta ibodatxonasida muqaddas olov saqlangan.", "T", "Olov yonib tursa, hayot davom etadi, deb hisoblangan."),
        tf("Rimda bir yilda 100 ta diniy bayram o'tkazilgan.", "N", "Bayramlar soni aytilmagan."),
        mcq("Rimliklarning bosh ma'budi va davlat homiysi kim?", ["Yupiter", "Mars", "Neptun", "Merkuriy"], "Yupiter."),
        mcq("Urush ma'budi kim?", ["Mars", "Vulqon", "Diana", "Vesta"], "Mars."),
        mcq("Qushlar parvoziga qarab bashorat qilgan kohinlar kimlar?", ["Avgurlar", "Pontifiklar", "Liktorlar", "Tribunlar"], "Avgurlar."),
        mcq("Xom suvoqqa ishlangan devoriy rasm qanday ataladi?", ["Freska", "Mozaika", "Akveduk", "Toga"], "Freska; mozaika — shisha yoki tosh parchalaridan surat."),
    ], terms=[
        ("Mozaika", "shisha yoki tosh parchalaridan ishlangan surat"),
        ("Freska", "xom suvoqqa chizilgan rasm"),
        ("Akveduk", "suv o'tkazuvchi ko'prik"),
        ("Toga", "rimliklarning ustki kiyimi"),
        ("Pontifik", "Rim kohini"),
        ("Avgur", "fol ochuvchi kohin"),
    ]),

    topic(46, "Qullar va gladiatorlar", TEXT[46], [
        tf("Kolizeyga 50 ming tomoshabin sig'gan.", "T", "Eng katta amfiteatr."),
        tf("Spartak qo'zg'oloni mil. avv. 71-yilda boshlangan.", "F", "Qo'zg'olon mil. avv. 74-yilda boshlanib, 71-yilda bostirilgan."),
        tf("Kolonlar yer uchun egasiga mahsulot bilan to'lagan.", "T", "Ular mayda yer ijarachilari edi."),
        tf("Spartak qo'shinida 100 ming kishi bo'lgan.", "N", "Qo'shinning umumiy soni matnda aytilmagan."),
        mcq("Mayda yer ijarachilari qanday atalgan?", ["Kolonlar", "Plebeylar", "Gladiatorlar", "Liktorlar"], "Kolonlar."),
        mcq("Spartak qaysi shahardagi gladiatorlar maktabidan qochgan?", ["Kapuya", "Rim", "Neapol", "Piza"], "Kapuya."),
        mcq("Spartak qo'shinini tor-mor etgan sarkarda kim?", ["Mark Krass", "Pompey", "Sezar", "Brut"], "Mark Krass."),
        mcq("Qo'zg'olonchilar qamalda qolgan tog' qaysi?", ["Vezuviy", "Olimp", "Kapitoliy", "Golgofa"], "Vezuviy tog'i."),
    ], terms=[
        ("Kolon", "mayda yer ijarachisi"),
        ("\"Kulbali qul\"", "kichik yerni mustaqil ishlagan uy-joyli qul"),
        ("Gladiator", "tomosha uchun jang qilgan qul yoki jinoyatchi"),
        ("Amfiteatr", "gladiatorlar jangi o'tkaziladigan tosh stadion"),
    ], dates=[
        ("Mil. avv. 74-yil", "Spartak qo'zg'oloni boshlandi"),
        ("Mil. avv. 71-yil", "qo'zg'olon bostirildi"),
    ], people=[
        ("Spartak", "qullar qo'zg'oloni rahbari, frakiyalik qul"),
        ("Mark Krass", "qo'zg'olonni bostirgan sarkarda"),
    ]),

    topic(47, "Rim respublikasining qulashi", TEXT[47], [
        tf("Sezar Rubikon daryosidan o'tib, yakkahokimlik uchun kurash boshlagan.", "T", "Mil. avv. 49-yilda."),
        tf("Sezarga qarshi fitnaga Pompey boshchilik qilgan.", "F", "Fitnaga Sezarning yaqin do'sti Brut boshchilik qilgan."),
        tf("Antoniy va Kleopatra mag'lubiyatdan keyin o'zini o'ldirgan.", "T", "Misr Rim provinsiyasiga aylangan."),
        tf("Sezar Galliyada 20 yil urush olib borgan.", "N", "Galliya urushining davomiyligi aytilmagan."),
        mcq("Yuliy Sezar qachon o'ldirilgan?", ["Mil. avv. 44-yilda", "Mil. avv. 49-yilda", "Mil. avv. 29-yilda", "Mil. avv. 71-yilda"], "Mil. avv. 44-yilda."),
        mcq("Rubikondan o'tayotganda Sezar nima degan?", ["\"Qur'a tashlandi!\"", "\"Evrika!\"", "\"Veto!\"", "\"G'alaba!\""], "\"Qur'a tashlandi!\""),
        mcq("Rim imperiyasining asoschisi kim?", ["Oktavian Avgust", "Yuliy Sezar", "Trayan", "Mark Antoniy"], "Oktavian Avgust."),
        mcq("Daklar bilan urush manzaralari qaysi yodgorlikda tasvirlangan?", ["Trayan ustunida", "Kolizeyda", "Panteonda", "Forumda"], "40 metrli Trayan ustunida."),
    ], terms=[
        ("Yollanma qo'shin", "haq evaziga xizmat qiluvchi askarlar"),
        ("Provinsiya", "Rimning bosib olingan viloyati"),
        ("Imperator", "Rim imperiyasi hukmdori unvoni"),
    ], dates=[
        ("Mil. avv. 49-yil", "Sezar Rubikondan o'tdi"),
        ("Mil. avv. 44-yil", "Sezar o'ldirildi"),
        ("Mil. avv. 29-yil", "Oktavian imperator unvoni va Avgust nomini oldi (darslik bo'yicha)"),
        ("Milodiy 98-yil", "Trayan imperator bo'ldi"),
    ], people=[
        ("Yuliy Sezar", "Rim diktatori"),
        ("Brut", "Sezarga qarshi fitna rahbari"),
        ("Oktavian Avgust", "Rim imperiyasi asoschisi"),
        ("Kleopatra", "Misr malikasi"),
        ("Trayan", "\"oltin asr\" imperatori"),
    ]),

    topic(48, "G'arbiy Rim imperiyasining tanazzuli va halokati", TEXT[48], [
        tf("Milodiy 330-yilda Vizantiy imperiya poytaxti deb e'lon qilingan.", "T", "Shahar Konstantinopol deb atala boshlagan."),
        tf("Rim imperiyasi milodiy 476-yilda ikkiga bo'lingan.", "F", "U 395-yilda bo'lingan; 476-yilda G'arbiy Rim qulagan."),
        tf("Gotlar Rimni uch kun talagan.", "T", "Milodiy 410-yilda."),
        tf("Odoakr Rimni 30 yil boshqargan.", "N", "Bunday ma'lumot yo'q."),
        mcq("G'arbiy Rim imperiyasi qachon qulagan?", ["Milodiy 476-yilda", "Milodiy 410-yilda", "Milodiy 395-yilda", "Milodiy 455-yilda"], "Milodiy 476-yilda."),
        mcq("Milodiy 410-yilda Rimni egallagan gotlarga kim boshchilik qilgan?", ["Alarix", "Attila", "Odoakr", "Feodosiy"], "Alarix."),
        mcq("Milodiy 455-yilda Rimni ikki hafta talagan qabilalar kimlar?", ["Vandallar", "Gotlar", "Hunlar", "Daklar"], "Vandallar."),
        mcq("So'nggi G'arbiy Rim imperatori kim edi?", ["Romul", "Konstantin", "Trayan", "Neron"], "Romul; uni Odoakr ag'dargan."),
    ], terms=[
        ("Varvarlar", "rimliklar nazarida madaniyati past xalqlar"),
        ("Konstantinopol", "Vizantiy o'rnida qurilgan yangi poytaxt"),
        ("Tanazzul", "inqiroz, zaiflashish"),
    ], dates=[
        ("Milodiy 330-yil", "Vizantiy (Konstantinopol) poytaxt bo'ldi"),
        ("Milodiy 395-yil", "imperiya G'arbiy va Sharqiyga bo'lindi"),
        ("Milodiy 410-yil", "gotlar Rimni egalladi"),
        ("Milodiy 455-yil", "vandallar Rimni taladi"),
        ("Milodiy 476-yil", "G'arbiy Rim imperiyasi quladi"),
    ], people=[
        ("Konstantin", "poytaxtni Vizantiyga ko'chirgan imperator"),
        ("Alarix", "gotlar yo'lboshchisi"),
        ("Attila", "hunlar yo'lboshchisi"),
        ("Odoakr", "so'nggi imperatorni ag'dargan sarkarda"),
    ]),

    topic(49, "Qadimgi Rim madaniyati", TEXT[49], [
        tf("Rimliklar betonni ixtiro qilgan.", "T", "Beton qotgach toshdan ham mustahkam bo'lgan."),
        tf("Rimda kambag'al va boy bolalar birga maktabda o'qigan.", "F", "Kambag'allar bolalari o'qimagan, boylarniki 6 yoshdan maktabga borgan."),
        tf("Milodiy 313-yilda Konstantin xristianlikni boshqa dinlar bilan teng deb e'lon qilgan.", "T", "Shunday."),
        tf("Kolizey 10 yilda qurilgan.", "N", "Qurilish muddati aytilmagan."),
        mcq("Rimliklarning hammomlari qanday atalgan?", ["Termalar", "Forumlar", "Akveduklar", "Villalar"], "Termalar."),
        mcq("\"Barcha xudolar ibodatxonasi\" qanday ataladi?", ["Panteon", "Kolizey", "Parfenon", "Kapitoliy"], "Panteon."),
        mcq("\"Rim tarixi\" asarini kim yozgan?", ["Tit Liviy", "Plutarx", "Kvint Kursiy Ruf", "Gerodot"], "Tit Liviy."),
        mcq("\"Yevangeliya\" so'zi qanday ma'noni bildiradi?", ["Xush xabar", "Muqaddas olov", "Xalq ishi", "Barcha xudolar"], "Yunoncha \"xush xabar\"."),
    ], terms=[
        ("Terma", "Rim jamoat hammomi"),
        ("Beton", "rimliklar ixtiro qilgan qurilish materiali"),
        ("Triumf arkasi", "g'alaba sharafiga qurilgan darvoza"),
        ("Apostol (havoriy)", "Isoning shogirdi"),
    ], dates=[
        ("Milodiy I asr", "xristianlik vujudga keldi"),
        ("Milodiy 313-yil", "xristianlik boshqa dinlar bilan teng deb e'lon qilindi"),
    ], people=[
        ("Tit Liviy", "\"Rim tarixi\" muallifi"),
        ("Plutarx", "sarkardalar hayoti haqidagi kitob muallifi"),
        ("Kvint Kursiy Ruf", "\"Makedoniyalik Aleksandr tarixi\" muallifi"),
    ]),
]
