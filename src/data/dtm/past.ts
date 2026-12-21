// =============================================================================
// O'tgan yillar — Bilim va malakalarni baholash agentligi e'lon qilgan namunaviy
// variantlar. Savol matni bu yerga ko'chirilmaydi: rasmiy PDF manbadan ochiladi,
// bizda faqat javob kaliti va o'zimiz yozgan izohlar. Rasmiy kalit e'lon
// qilinmagan — kalitni LingRow yechib tuzgan. PDF'larning tuzilgan sanasi 2022-yil may.
// =============================================================================
import type { DtmSubject } from './bank'

export interface PastPaper {
  id: string
  subject: DtmSubject
  block: 'core' | 'major'
  pdf: string
  /** Har savolga: to'g'ri variant va izoh (matematikada $...$). */
  key: readonly (readonly ['A' | 'B' | 'C' | 'D', string])[]
}

export const PAST_YEAR = 2022
/** Variantlar olingan sahifa. */
export const PAST_SOURCE = 'https://talimxabarlari.uz/5260/'
const FILES = 'https://talimxabarlari.uz/wp-content/uploads/'

export const PAST_PAPERS: readonly PastPaper[] = [
  {
    id: 'ona-tili-majburiy', subject: 'native', block: 'core', pdf: `${FILES}ona-tilim@talimxabarlari.pdf`,
    key: [
      ['D', "To'g'ri shakllari: g'alayon va tafakkur. Qolgan variantlardagi so'zlar imlo lug'atiga mos."],
      ['D', "Bir so'zning chiqish kelishigi bilan takrori (shirindan shirin) va \"har\" bilan kelgan birikma (har vaqt) ajratib yoziladi. Qolganlari qo'shma so'z, ular qo'shib yoziladi."],
      ['D', "Kirish so'z ikki tomondan vergul bilan ajratilgan. A da takror \"ham\" oldida vergul yo'q, B da vergul o'rnida tire turibdi, C da \"hamda\" oldidagi vergul ortiqcha."],
      ['B', "Suvning erkalanishi — jonlantirish: insonga xos harakat suvga ko'chirilgan. Qolgan so'zlar o'z ma'nosida."],
      ['B', "\"Ko'p\" miqdorni bildiradi. Jizzaki odam — tez odam, jadal — tez, yaqin kunlarda — tez kunlarda."],
      ['A', "\"Ichida\" so'zi qaratqich kelishigini talab qiladi: insonlarning ichida. Demak, -ni noo'rin."],
      ['C', "\"Qaysar\" shaxs, uning fe'li yoki jonlantirilgan narsa haqida aytiladi. So'zga nisbatan qo'pol, achchiq kabi sifatlar mos."],
      ['A', "Dag'al va boy — ikkisi ham xususiyat bildiradi. Qolgan gaplarda rang bildiruvchi sifat boshqa ma'no turi bilan birga kelgan."],
      ['B', "Qorni ukalari bilan birga kuraganlar — birgalik. A da holat, C da vosita, D da payt ma'nosi."],
      ['B', "Ikki sodda gap zidlov bog'lovchisi \"balki\" bilan bog'langan, demak bog'langan qo'shma gap."],
    ],
  },
  {
    id: 'matematika-majburiy', subject: 'math', block: 'core', pdf: `${FILES}matematikam-@talimxabarlari.pdf`,
    key: [
      ['B', 'Eng katta to\'rt xonali juft son $9998$, eng kichik uch xonali toq son $101$: $9998-101=9897$'],
      ['B', '$a<0$, $b>0$, $c>0$. Shuning uchun $ab<0$, $ac<0$, $abc<0$, $bc>0$'],
      ['A', '$9x+12=12x-3$, bundan $3x=15$, $x=5$'],
      ['A', 'Jami meva: $585+390=975$ kg. Sotilgani: $\\frac{585}{975}\\cdot 100\\%=60\\%$'],
      ['C', "Uchta turli raqamning o'rin almashtirishlari: $3!=6$"],
      ['B', '$10a-5b-24a+18b=-14a+13b$'],
      ['C', 'Ustunlar balandliklari yig\'indisi: $12+5+4+3+3=27$ $m^2$'],
      ['B', '$1000\\,cm^3=1\\,dm^3$, demak nisbat $50:1$'],
      ['A', "Radius $5$ dm. Chapdagi burchakchaning yuzi $25-\\frac{25\\pi}{4}$, o'ng yuqoridagi kvadrat $25$, o'ng pastdagi chorak doira $\\frac{25\\pi}{4}$. Yig'indi: $50$"],
      ['A', "Vertikal burchaklar teng, shuning uchun yuqori yarim tekislikda $50^\\circ$, izlangan burchak va $80^\\circ$ yonma-yon turadi: $180^\\circ-50^\\circ-80^\\circ=50^\\circ$"],
    ],
  },
  {
    id: 'ozbekiston-tarixi-majburiy', subject: 'history', block: 'core', pdf: `${FILES}o%E2%80%98zbekiston-tarixim@talimxabarlari.pdf`,
    key: [
      ['A', "Mitra — quyosh va yorug'lik xudosi. Ahuramazda — oliy ezgu xudo, Ahriman — yovuzlik timsoli, Anahita — suv va hosildorlik ma'budasi."],
      ['A', "Forobiy Aristotel asarlariga sharhlari uchun \"Sharq Arastusi\" va \"Ikkinchi muallim\" deb atalgan."],
      ['B', "Mahmud Torobiy 1238-yilda Buxoroda mo'g'ullarga qarshi bosh ko'targan. Qolgan uch nom Arab xalifaligi davriga tegishli."],
      ['C', 'Kubroviya tariqatiga Xorazmda Najmiddin Kubro asos solgan.'],
      ['D', "Ikkala madrasa ham XVI asrda, Shayboniylar davrida qurilgan."],
      ['C', "1512-yilda Xorazmda Elbarsxon boshchiligida shayboniylarning alohida tarmog'i (arabshohiylar) hokimiyatga kelgan. Ashtarxoniylar va mang'itlar Buxoroda hukmronlik qilgan."],
      ['C', "Arabcha \"jadid\" — yangi. Harakat nomi yangi usul maktablari bilan bog'liq."],
      ['C', "Skobelev Farg'ona viloyatining harbiy gubernatori bo'lgan. Kaufman, Vrevskiy va Duxovskoy — Turkiston general-gubernatorlari."],
      ['D', "Xorazm Respublikasi 1923-yilda SSR deb e'lon qilingan va 1924-yilgi chegaralanishgacha mavjud bo'lgan. O'zbekiston va Turkmaniston SSR shu chegaralanish natijasida tuzilgan, Tojikiston esa 1929-yilda SSR bo'lgan."],
      ['A', "O'zbekiston Xalq demokratik partiyasi hozir ham faoliyat yuritadi. \"Vatan taraqqiyoti\" 2000-yilda \"Fidokorlar\"ga qo'shilib ketgan."],
    ],
  },
]
