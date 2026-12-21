// =============================================================================
// DTM Ona tili va adabiyot — savollar (original, LingRow uchun yozilgan).
// Birinchi variant — to'g'ri javob; ekranda variantlar aralashtiriladi.
// =============================================================================
import { bank } from './english'

/** Shu o'rindan boshlab adabiyot savollari (majburiy blokda faqat ona tili so'raladi). */
export const FIRST_LITERATURE = 37

export const NATIVE_QUESTIONS = bank('ona', [
  // Fonetika va imlo
  ["O'zbek adabiy tilida nechta unli tovush bor?", ['6 ta', '5 ta', '8 ta', '10 ta'], "Unlilar: a, e, i, o, u, o'."],
  ["\"Kutubxona\" so'zi nechta bo'g'indan iborat?", ['4 ta', '3 ta', '5 ta', '2 ta'], "Ku-tub-xo-na: so'zda nechta unli bo'lsa, shuncha bo'g'in bor."],
  ['Qaysi qatorda faqat jarangsiz undoshlar berilgan?', ['p, t, k, s', 'b, d, g, z', 'm, n, l, r', 'p, d, k, z'], 'b, d, g, z — jarangli; m, n, l, r — sonor undoshlar.'],
  ["Qaysi so'z to'g'ri yozilgan?", ['taassurot', 'tassurot', 'taasurot', "ta'surot"], 'Taassurot — ikkita a va ikkita s bilan yoziladi.'],
  ["Qaysi so'z to'g'ri yozilgan?", ["san'at", 'sanat', "sa'nat", "sana't"], "Tutuq belgisi n harfidan keyin qo'yiladi: san'at."],
  ["Qaysi so'z to'g'ri yozilgan?", ['mutolaa', 'mutola', 'mutoala', "mutola'"], "Mutolaa — kitob o'qish; so'z oxirida ikkita a yoziladi."],
  // Leksika
  ["\"Go'zal\" so'zining sinonimini toping.", ['chiroyli', 'xunuk', 'baland', 'keng'], "Ma'nosi bir-biriga yaqin so'zlar sinonimlardir."],
  ['Qaysi juftlik antonimlardan iborat?', ['achchiq — shirin', 'katta — ulkan', 'yuz — bet', "bola — go'dak"], "Antonimlar — zid ma'noli so'zlar."],
  ["Shakli bir xil, ma'nosi har xil bo'lgan so'zlar nima deyiladi?", ['Omonimlar', 'Sinonimlar', 'Antonimlar', 'Paronimlar'], "Masalan: ot (hayvon) va ot (otmoq fe'lining buyruq shakli)."],
  ["Talaffuzi o'xshash, ma'nosi boshqa \"yonilg'i — yoqilg'i\" kabi so'zlar nima deyiladi?", ['Paronimlar', 'Omonimlar', 'Sinonimlar', 'Antonimlar'], "Paronimlar talaffuzi yaqin, lekin yozilishi va ma'nosi farqli so'zlardir."],
  ["\"Qo'li ochiq\" iborasining ma'nosi qaysi?", ['saxiy', 'mehnatkash', 'dangasa', 'chaqqon'], "Qo'li ochiq — saxovatli, mol-dunyosini ayamaydigan."],
  ["\"Og'zi qulog'ida\" iborasining ma'nosi qaysi?", ['juda xursand', 'juda charchagan', 'sergap', 'xafa'], "Bu ibora quvonchi yuzidan bilinib turgan kishiga nisbatan ishlatiladi."],
  ["Bugun mavjud bo'lmagan, o'tmishga oid narsa va tushunchalarni bildiruvchi so'zlar nima deyiladi?", ["Tarixiy so'zlar", 'Neologizmlar', 'Sinonimlar', "Shevaga xos so'zlar"], "Masalan: mingboshi, dorug'a. Neologizmlar esa tilga yangi kirgan so'zlardir."],
  // Morfologiya
  ["\"Kecha biz muzeyga bordik\" gapidagi \"kecha\" so'zi qaysi so'z turkumiga kiradi?", ['Ravish', 'Ot', 'Sifat', 'Olmosh'], "Qachon? so'rog'iga javob bo'lib, ish-harakat paytini bildiradi — payt ravishi."],
  ["O'zbek tilida nechta kelishik bor?", ['6 ta', '4 ta', '5 ta', '7 ta'], "Bosh, qaratqich, tushum, jo'nalish, o'rin-payt, chiqish kelishiklari."],
  ["\"Bolalar maktabga ketishdi\" gapidagi \"maktabga\" so'zi qaysi kelishikda?", ["Jo'nalish kelishigi", 'Tushum kelishigi', 'Chiqish kelishigi', "O'rin-payt kelishigi"], "-ga qo'shimchasi — jo'nalish kelishigi (qayerga?)."],
  ["\"U shahardan qaytdi\" gapidagi \"shahardan\" so'zi qaysi kelishikda?", ['Chiqish kelishigi', "Jo'nalish kelishigi", "O'rin-payt kelishigi", 'Qaratqich kelishigi'], "-dan qo'shimchasi — chiqish kelishigi (qayerdan?)."],
  ['"Kimdir eshikni taqillatdi" gapidagi "kimdir" olmoshning qaysi turi?', ['Gumon olmoshi', "So'roq olmoshi", "Bo'lishsizlik olmoshi", "Ko'rsatish olmoshi"], "-dir qo'shimchasi so'roq olmoshidan gumon olmoshi yasaydi."],
  ["Bo'lishsizlik olmoshini toping.", ['hech kim', 'hamma', 'allakim', 'shu'], "Bo'lishsizlik olmoshlari \"hech\" so'zi yordamida hosil bo'ladi."],
  ['Tartib son qaysi qatorda berilgan?', ['beshinchi', 'beshta', 'beshov', 'beshtadan'], '-(i)nchi — tartib son; beshta — dona, beshov — jamlovchi, beshtadan — taqsim son.'],
  ['"Bu uy unisidan balandroq" gapidagi sifat qaysi darajada?', ['Qiyosiy daraja', 'Oddiy daraja', 'Orttirma daraja', 'Ozaytirma daraja'], "-roq qo'shimchasi qiyosiy darajani hosil qiladi."],
  ['"Qip-qizil" sifati qaysi darajada?', ['Orttirma daraja', 'Oddiy daraja', 'Qiyosiy daraja', 'Ozaytirma daraja'], "Belgining me'yordan ortiqligi takroriy bo'g'in yordamida ifodalangan."],
  ["\"Xat kecha yozildi\" gapidagi fe'l qaysi nisbatda?", ['Majhul nisbat', 'Aniq nisbat', 'Orttirma nisbat', 'Birgalik nisbati'], "-il qo'shimchasi: ish bajaruvchi emas, ish obyekti birinchi o'ringa chiqqan."],
  ["\"U ukasiga xat yozdirdi\" gapidagi fe'l qaysi nisbatda?", ['Orttirma nisbat', 'Aniq nisbat', 'Majhul nisbat', "O'zlik nisbati"], "-dir qo'shimchasi ishni boshqa kishi orqali bajartirishni bildiradi."],
  ["\"Vaqtida kelsang, ulguramiz\" gapidagi \"kelsang\" fe'li qaysi maylda?", ['Shart mayli', 'Buyruq-istak mayli', 'Ijro mayli', 'Maqsad mayli'], "-sa qo'shimchasi shart maylini hosil qiladi."],
  ["\"Bola kulib gapirdi\" gapidagi \"kulib\" fe'lning qaysi shakli?", ['Ravishdosh', 'Sifatdosh', 'Harakat nomi', "Sof fe'l"], "-(i)b qo'shimchasi ravishdosh yasaydi; bu yerda u ish-harakat holatini bildiradi."],
  ["\"O'qigan kishi adashmaydi\" gapidagi \"o'qigan\" fe'lning qaysi shakli?", ['Sifatdosh', 'Ravishdosh', 'Harakat nomi', "Sof fe'l"], "-gan qo'shimchali sifatdosh otga bog'lanib, qanday? so'rog'iga javob bo'lyapti."],
  ["Juft so'z qaysi qatorda berilgan?", ['ota-ona', 'kitobxon', 'ishchi', 'gulzor'], "Juft so'z ikki so'zdan tuziladi va chiziqcha bilan yoziladi."],
  ['Yasama ot qaysi qatorda berilgan?', ['suvchi', 'suvni', 'suvlar', 'suvda'], "-chi — so'z yasovchi qo'shimcha; -ni, -lar, -da faqat so'z shaklini o'zgartiradi."],
  // Sintaksis
  ["\"Men yangi kitobni o'qidim\" gapida \"kitobni\" qaysi gap bo'lagi?", ["Vositasiz to'ldiruvchi", "Vositali to'ldiruvchi", 'Ega', 'Hol'], "Tushum kelishigidagi (nimani?) to'ldiruvchi — vositasiz to'ldiruvchi."],
  ["\"Ertaga biz tog'ga chiqamiz\" gapida \"ertaga\" qaysi gap bo'lagi?", ['Payt holi', "O'rin holi", "To'ldiruvchi", 'Aniqlovchi'], "Qachon? so'rog'iga javob bo'ladi — payt holi."],
  ["\"Akamning daftari stolda turibdi\" gapida \"akamning\" qaysi gap bo'lagi?", ['Qaratqich aniqlovchi', 'Sifatlovchi aniqlovchi', "To'ldiruvchi", 'Ega'], "Qaratqich kelishigidagi (kimning?) so'z — qaratqich aniqlovchi."],
  ["Yig'iq sodda gapni toping.", ['Bahor keldi.', 'Iliq bahor keldi.', 'Bahor qishloqqa keldi.', 'Bugun bahor keldi.'], "Yig'iq gapda faqat bosh bo'laklar — ega va kesim bo'ladi."],
  ["\"Qor yog'di va hamma yoq oqardi\" — bu qanday gap?", ["Bog'langan qo'shma gap", "Ergash gapli qo'shma gap", "Bog'lovchisiz qo'shma gap", 'Sodda gap'], "Ikki sodda gap teng bog'lovchi \"va\" yordamida bog'langan."],
  ['"Havo ochildi, quyosh chiqdi" — bu qanday gap?', ["Bog'lovchisiz qo'shma gap", "Bog'langan qo'shma gap", "Ergash gapli qo'shma gap", 'Sodda yoyiq gap'], "Sodda gaplar faqat ohang yordamida bog'langan."],
  ['"Bozordan olma, uzum va anor oldik" gapidagi "olma, uzum, anor" nima?', ["Uyushiq bo'laklar", "Ajratilgan bo'laklar", 'Undalmalar', "Kirish so'zlar"], "Bir xil so'roqqa javob bo'lib, bir bo'lakka bog'langan so'zlar uyushiq bo'laklardir."],
  ["\"Aziz do'stlar, bayramingiz muborak bo'lsin!\" gapidagi \"Aziz do'stlar\" nima?", ['Undalma', 'Ega', "Kirish so'z", 'Aniqlovchi'], "Nutq qaratilgan shaxsni bildiruvchi so'z — undalma."],
  // Adabiyot
  ["\"O'tkan kunlar\" romanining muallifi kim?", ['Abdulla Qodiriy', "Cho'lpon", 'Oybek', "G'afur G'ulom"], "\"O'tkan kunlar\" — o'zbek adabiyotidagi birinchi roman."],
  ['"Kecha va kunduz" romanining muallifi kim?', ["Cho'lpon", 'Abdulla Qodiriy', 'Oybek', 'Abdulla Qahhor'], 'Roman qahramonlari: Zebi, Akbarali mingboshi, Miryoqub.'],
  ["\"Qutlug' qon\" romanini kim yozgan?", ['Oybek', 'Abdulla Qahhor', 'Hamid Olimjon', 'Said Ahmad'], "Bosh qahramoni — Yo'lchi."],
  ['"Shum bola" qissasining muallifi kim?', ["G'afur G'ulom", "Xudoyberdi To'xtaboyev", "O'tkir Hoshimov", 'Abdulla Qahhor'], 'Qissa avtobiografik asosga ega.'],
  ['"Sarob" romanini kim yozgan?', ['Abdulla Qahhor', 'Oybek', 'Abdulla Qodiriy', 'Odil Yoqubov'], 'Romanning bosh qahramoni — Saidiy.'],
  ['"Yulduzli tunlar" romani kim haqida?', ['Zahiriddin Muhammad Bobur', "Mirzo Ulug'bek", 'Alisher Navoiy', 'Amir Temur'], "Pirimqul Qodirovning tarixiy romani Bobur hayotiga bag'ishlangan."],
  ["\"Ulug'bek xazinasi\" romanining muallifi kim?", ['Odil Yoqubov', 'Pirimqul Qodirov', 'Oybek', "O'tkir Hoshimov"], "Romanda Ulug'bek hayotining so'nggi davri va uning kutubxonasi taqdiri tasvirlangan."],
  ['"Dunyoning ishlari" qissasining muallifi kim?', ["O'tkir Hoshimov", 'Said Ahmad', "Tog'ay Murod", 'Erkin Vohidov'], "Asar ona siymosiga bag'ishlangan."],
  ['Alisher Navoiy "Xamsa"sining birinchi dostoni qaysi?', ['Hayrat ul-abror', 'Farhod va Shirin', 'Layli va Majnun', 'Saddi Iskandariy'], "Tartibi: Hayrat ul-abror, Farhod va Shirin, Layli va Majnun, Sab'ai sayyor, Saddi Iskandariy."],
  ["\"Qutadg'u bilig\" dostonining muallifi kim?", ['Yusuf Xos Hojib', "Mahmud Koshg'ariy", 'Ahmad Yugnakiy', 'Ahmad Yassaviy'], "Asar XI asrda yozilgan; nomi \"saodatga eltuvchi bilim\" ma'nosini beradi."],
  ["\"Devonu lug'otit turk\" asarining muallifi kim?", ["Mahmud Koshg'ariy", 'Yusuf Xos Hojib', 'Alisher Navoiy', 'Ahmad Yugnakiy'], "XI asrda yaratilgan turkiy so'zlar lug'ati."],
  ['"Padarkush" dramasining muallifi kim?', ["Mahmudxo'ja Behbudiy", 'Abdulla Avloniy', 'Hamza Hakimzoda Niyoziy', 'Fitrat'], "O'zbek adabiyotidagi birinchi drama hisoblanadi."],
  ["Mumtoz she'riyatda ikki misradan iborat birlik nima deyiladi?", ['Bayt', 'Band', 'Radif', 'Qofiya'], "Bayt — ikki misra. Radif — qofiyadan keyin takrorlanadigan so'z."],
])
