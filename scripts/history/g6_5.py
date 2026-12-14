"""6-sinf «Qadimgi dunyo tarixi» — II bo'lim, O'rta Osiyo (19–21-§). Matn o'z so'zlarimiz bilan."""
from helpers import mcq, tf, topic

CHAPTER = "II bo'lim. Qadimgi Sharq va O'rta Osiyo"

TEXT = {
    19: [
        "## Qadimgi aholining etnik tarkibi va hududiy joylashuvi",
        "Yozma manbalarga ko'ra, mil. avv. VII–VI asrlarda O'zbekiston va qo'shni hududlarda sug'diylar, baqtriyaliklar, xorazmliklar kabi elatlar, shuningdek, sak va massaget qabilalari yashagan. Zarafshon va Qashqadaryo vohasida dehqonchilik bilan shug'ullanuvchi aholi ko'p bo'lgan; yunon manbalarida bu yurt Sug'diyona, aholisi sug'diylar deb atalgan. Ularning eng yaqin qo'shnilari — Surxon vohasi, shimoliy Afg'oniston va janubiy Tojikistonda yashagan baqtriyaliklar; yunon-rim tarixchilari bu yurtni Baqtriana yoki Baqtriya degan.",
        "Amudaryoning quyi oqimida o'troq dehqonlar — xorazmliklar yashagan, ularning yurti yunon manbalarida Xorasmiya deyilgan. Cho'llarda va Amudaryo bo'ylarida ko'chmanchi massagetlar, O'rta Osiyoning tog', dasht va cho'llarida esa asosan chorvachilik bilan shug'ullangan saklar istiqomat qilgan.",
        "## Mil. avv. VII–VI asrlarda xo'jalikning rivoji",
        "Sug'd, Baqtriya va Xorazm aholisining asosiy mashg'uloti sun'iy sug'orishga asoslangan dehqonchilik edi, hunarmandchilik va savdo ham rivojlangan. Manzilgohlardan sifatli sopol idishlar, temir va bronza buyumlar topilgan. Tog'lardan mis, qalay, kumush, oltin, zargarlik uchun lojuvard (la'l) va feruza qazib olingan; lojuvard Baqtriya tog'larida bo'lgan. Ossuriya manbalarida ham Baqtriya la'li tilga olinadi: unda podshoga la'l keltirish uchun katta qo'shin yuborish kerakligi aytiladi.",
        "Ko'chmanchi sak va massagetlar tuya, ot, qo'y va echki boqqan, teridan charm, jundan poyabzal, kiyim va chodir tayyorlab, ularni o'troq dehqonlarga sotgan. Dehqonlar esa Sharq xalqlari bilan savdo va madaniy aloqalar o'rnatgan. O'troq va ko'chmanchi aholi o'rtasidagi ayirboshlash muvaffaqiyatli kechgan.",
        "## Mil. avv. VII–VI asrlarda qadimgi shahar madaniyati",
        "Hunarmandchilik va savdo rivoji tufayli shu davrda qadimgi shaharlar o'sdi. Arxeologlar Afrosiyob (Samarqand), Ko'ktepa (Zarafshon vohasi), Yerqo'rg'on va Uzunqir (Qashqadaryo), Ko'zaliqir (Xorazm), Qiziltepa (Surxondaryo) kabi shaharlarni o'rgangan. Ularning bir qismi savdo va hunarmandchilik markazi, boshqalari tuman va viloyat markazi bo'lgan.",
        "Shahar ustida baland ichki qal'a ko'tarilib turgan, unda ko'p xonali saroy joylashgan; atrofida xom g'ishtdan qurilgan uylar, xo'jalik binolari va ustaxonalar bo'lgan. Ko'chalar tor, daraxtlar kam, lekin mudofaa devorlari juda mustahkam edi: darvozaga yo'lni suv to'ldirilgan xandaq to'sgan, devorlarda burj va o'q otish uchun shinaklar bo'lgan. Uylar xom g'ishtdan terilib, somonli loy bilan suvalgan, polga bo'yra va po'stak to'shalgan; devor yonida supa, xona o'rtasida isitish o'chog'i, alohida oshxona va mahsulot saqlanadigan xumli omborlar bo'lgan.",
        "## Qadimgi davlatlar",
        "Mil. avv. VII asrda tashkil topgan Baqtriya O'rta Osiyodagi qadimgi davlatlardan biri. Marg'iyona va Sug'd uning siyosiy va madaniy ta'sirida bo'lgani uchun Baqtriya qardosh xalqlarning davlat birlashmasi hisoblanadi. Uning Ossuriya bilan aloqalari haqida yunon tarixchisi Ktesiy (mil. avv. V–IV asrlar) yozgan; u fors shohi Artakserks saroyida uzoq yil tabib bo'lib yashagan. Ktesiy hikoyasiga ko'ra, Ossuriya podshosi Nin katta qo'shin bilan Baqtriyaga yurish qilgan. Baqtriya podshosi Oksiart qurol ko'tara oladigan hammani safarbar qilib, dushman qo'shinining bir qismi tor daradan tekislikka o'tgach, unga zarba berdi va ossuriyaliklarni tog' etagigacha quvib, katta talafot yetkazdi. Ktesiy Baqtriyaning ko'p aholisi, yirik shaharlari va mustahkam qal'ali poytaxti Baqtra haqida ham yozgan.",
        "Xorazm hududida ham qadimgi davlat tashkil topgan. Uning yirik markazlaridan biri mustahkam devor bilan o'ralgan Ko'zaliqir qal'asi edi: mil. avv. VI asrda u yerda ko'p xonali, yog'och ustunli zallardan iborat katta saroy va arpa-bug'doy saqlanadigan yirik g'alla ombori qurilgan. Xorazmliklar dehqonchilik va chorvachilik bilan shug'ullangan, mohir quruvchi va hunarmand bo'lgan; ularning kulolchilik, qurolsozlik va zargarlik buyumlari boshqa yurtlarda ham mashhur edi.",
    ],
    21: [
        "## Zardushtiylikning vujudga kelishi tarixi",
        "Mil. avv. 1-mingyillikda O'rta Osiyoda zardushtiylik dini keng tarqaldi. Uning kurtaklari odamlar tabiatni ilohiylashtirgan davrda paydo bo'lgan: zardushtiylar olov (quyosh), yer, suv va yulduzlarni muqaddas bilgan. Din nomi mil. avv. 1-mingyillikning birinchi choragida yashagan tarixiy shaxs — Zaratushtra (Zardusht) bilan bog'liq. Yunonlar uni donishmand va munajjim deb bilib, \"Zoroastr\" (yunoncha \"astron\" — yulduz) deb atagan, ta'limot ham shundan zoroastrizm deyila boshlagan.",
        "Afsonaga ko'ra, Zardusht tongda daryoga suv olgani borib, suvda oliy iloh Ahuramazda vakillaridan birining siymosini ko'radi. Nur ko'rsatgan yo'ldan borib, Ahuramazda huzuriga yetadi va undan ezgu ta'limotni tarqatish vazifasini oladi. Shu tariqa Zardusht 30 yoshida yangi dinning targ'ibotchisiga aylangan.",
        "## Zardushtiylikning tarqalishi",
        "Dastlab ibodatxonalar ham, muqaddas kitoblar ham bo'lmagan: marosimlar ochiq osmon ostida, gulxan yoki uydagi o'choq atrofida o'tkazilgan. Zardusht turli qabilalarni istilochilarga qarshi birlikka chaqirgan. Uning va'zlarini kohinlar yod olib, dindorlarga o'qib bergan. Zardusht vafotidan bir necha asr o'tib, barcha marosim, madhiya va duolar bitta muqaddas kitobga jamlandi — \"Avesto\", ya'ni \"qat'iy belgilangan qonun-qoidalar\".",
        "## Zardushtiylik xudolari, ta'limoti va marosimlari",
        "Zardushtiylarning oliy, ulug' va donishmand xudosi — Ahuramazda. Mitra — Quyosh va yorug'lik ma'budi: u o'tli chaqmoqlar bilan yovuzlik va o'lim ma'budi Ahrimanga qarshi jang qiladi; yomg'irdan keyingi kamalakni Mitraning yoyi deb bilishgan. Anaxita — hosildorlik va suv ma'budasi. Hayotning mazmuni ezgu fikr, ezgu so'z va ezgu amaldan iborat deb hisoblangan; insonning asosiy burchi — adolatli yashash, yolg'on gapirmaslik, aldamaslik va va'daga vafo qilish.",
        "Zardushtiylikda o'lim yovuzlik ifodasi bo'lgani uchun o'likni yerga ko'mish, yoqish yoki suvga oqizish mumkin emas edi. Jasad toshli yoki qumli tepalikda yirtqich qush va hayvonlarga qoldirilgan, yomg'irda yuvilib, oftobda poklangan suyaklar esa maxsus sopol tobutchalar — ossuariylarga (suyakdonlarga) solib dafn etilgan.",
        "## \"Avesto\" qonun-qoidalari",
        "Zardushtiylar bosqinchilik, talonchilik va uy-joylarni vayron qilishni og'ir jinoyat deb bilgan; qurol bilan do'q qilish va odamni kaltaklab yarador qilish qattiq jazolangan. O'g'rilik va qarzdorlik gunoh sanalgan, qarzni qaytarmaslik o'g'rilikka tenglashtirilgan. Mehnat yuksak qadrlangan: \"Avesto\" inson hunar, qurilish, dehqonchilik yoki chorvachilik bilan shug'ullanishi, suv, o'simlik va yerni pok saqlab, tabiatni asrashi kerakligini aytadi. Kitob oila va bolalar huquqini himoya qiladi: voyaga yetmagan bolani ota-onasidan ajratish yoki vasiysiz qoldirish qoralangan, bolalarga bilim va hunar o'rgatish qadrlangan — \"o'qish — ko'zning nuri\" deb uqtirilgan. \"Avesto\" odamlarni tinchlik, adolat va ezgulikka chorlagan; undagi madhiyalardan birida Quyosh va uning nuri ulug'lanadi.",
    ],
}

TOPICS = [
    topic(19, "O'zbekiston hududidagi qadimiy davlatlar", TEXT[19], [
        tf("Yunon manbalarida Zarafshon va Qashqadaryo vohasi Sug'diyona deb atalgan.", "T", "Aholisi sug'diylar deyilgan."),
        tf("Massagetlar Amudaryoning quyi oqimida yashagan o'troq dehqonlar bo'lgan.", "F", "U yerda o'troq xorazmliklar yashagan; massagetlar ko'chmanchi bo'lgan."),
        tf("Lojuvard (la'l) Baqtriya tog'larida qazib olingan.", "T", "Shunday."),
        tf("Ktesiy Baqtriyada tug'ilgan.", "N", "Ktesiy yunon tarixchisi, fors saroyida tabib bo'lgan; tug'ilgan joyi aytilmagan."),
        mcq("Baqtriya davlati qachon tashkil topgan?", ["Mil. avv. VII asrda", "Mil. avv. 3-mingyillikda", "Mil. avv. IV asrda", "Milodiy I asrda"], "Mil. avv. VII asrda."),
        mcq("Ktesiy hikoyasida Ossuriya qo'shinini yenggan Baqtriya podshosi kim?", ["Oksiart", "Nin", "Artakserks", "Kir II"], "Oksiart; Nin — Ossuriya podshosi."),
        mcq("Ko'zaliqir qal'asi qaysi vohada joylashgan?", ["Xorazm", "Surxondaryo", "Zarafshon", "Farg'ona"], "Ko'zaliqir — Xorazm vohasida."),
        mcq("Qiziltepa qadimgi shahri qayerda?", ["Surxondaryo vohasida", "Xorazmda", "Samarqandda", "Qashqadaryoda"], "Qiziltepa — Surxondaryo vohasida."),
    ], terms=[
        ("Sug'diyona", "Zarafshon va Qashqadaryo vohasi (yunon manbalarida)"),
        ("Baqtriya", "Surxon vohasi, shimoliy Afg'oniston va janubiy Tojikiston hududi"),
        ("Xorasmiya", "Xorazmning yunoncha nomi"),
        ("Xandaq", "qal'a atrofidagi suvli chuqur"),
        ("Shinak", "devordagi o'q otish tirqishi"),
    ], dates=[
        ("Mil. avv. VII–VI asrlar", "Sug'd, Baqtriya va Xorazmda shaharlar rivojlandi"),
        ("Mil. avv. VII asr", "Baqtriya davlati tashkil topdi"),
        ("Mil. avv. VI asr", "Ko'zaliqirda saroy qurildi"),
    ], people=[
        ("Ktesiy", "yunon tarixchisi, Baqtriya haqida yozgan"),
        ("Oksiart", "Baqtriya podshosi"),
        ("Nin", "Baqtriyaga yurish qilgan Ossuriya podshosi"),
    ]),

    topic(21, "Zardushtiylik va \"Avesto\"", TEXT[21], [
        tf("\"Avesto\" so'zi \"qat'iy belgilangan qonun-qoidalar\" degan ma'noni bildiradi.", "T", "Shunday."),
        tf("Zardushtiylar o'liklarni yerga ko'mgan.", "F", "Ko'mish, yoqish va suvga oqizish taqiqlangan; suyaklar ossuariylarga solingan."),
        tf("\"Avesto\"da qarzni qaytarmaslik o'g'rilikka tenglashtirilgan.", "T", "Shunday."),
        tf("Zardusht \"Avesto\"ni o'z qo'li bilan yozib qoldirgan.", "N", "Kitob Zardusht vafotidan bir necha asr keyin jamlangan; uning o'zi yozgani aytilmagan."),
        mcq("Zardushtiylarning oliy xudosi kim?", ["Ahuramazda", "Mitra", "Anaxita", "Ahriman"], "Ahuramazda — oliy, donishmand xudo."),
        mcq("Zardushtiylikda hosildorlik va suv ma'budasi kim?", ["Anaxita", "Ishtar", "Mitra", "Ahriman"], "Anaxita."),
        mcq("Zardusht necha yoshida yangi dinni targ'ib qila boshlagan?", ["30 yoshida", "20 yoshida", "40 yoshida", "15 yoshida"], "Afsonaga ko'ra, 30 yoshida."),
        mcq("Suyaklar solinadigan sopol tobutchalar qanday ataladi?", ["Ossuariy", "Sarkofag", "Zikkurat", "Xum"], "Ossuariy — suyakdon."),
    ], terms=[
        ("Zardushtiylik", "Zardusht ta'limotiga asoslangan qadimgi din"),
        ("\"Avesto\"", "zardushtiylarning muqaddas kitobi"),
        ("Ossuariy", "suyak solinadigan sopol tobutcha"),
    ], dates=[
        ("Mil. avv. 1-mingyillik", "O'rta Osiyoda zardushtiylik tarqaldi"),
    ], people=[
        ("Zardusht (Zaratushtra)", "zardushtiylik asoschisi"),
        ("Mitra", "Quyosh va yorug'lik ma'budi"),
        ("Ahriman", "yovuzlik va o'lim ma'budi"),
    ]),
]
