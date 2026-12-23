# Ingliz tilida ishlatiladigan so'zlarning siqilgan ro'yxati (Bloom filtri): imlo tekshiruvi to'g'ri, lekin kam
# uchraydigan so'zni "xato" demasligi uchun. Manba: lug'at ish fayllari (_vocab_work/data) va o'z kontentimizdagi inglizcha matn.
import base64,glob,json,os,re
H=os.path.dirname(os.path.abspath(__file__)); W=H+'/../../../_vocab_work/data/'; F=H+'/../../src/data/tutor/shakllar.json'
bad=set(json.load(open(F,encoding='utf-8'))['misspelt'])
def fnv(s,seed):
    h=2166136261^seed
    for c in s.encode(): h=((h^c)*16777619)&0xffffffff
    return h
R=lambda p:open(p,encoding='utf-8',errors='ignore').read()
base={x['en'].lower() for x in json.load(open(W+'candidates.json',encoding='utf-8'))}
words=set(base)
for p in [W+f for f in ('wikt.jsonl','wikt_b.jsonl','wikt_c.jsonl','wikt_d.jsonl','build3_dict.json')]+glob.glob(H+'/../../src/data/library/**/*',recursive=True)+glob.glob(H+'/../../src/data/multilevel/*.ts'):
    if os.path.isfile(p): words|=set(re.findall(r'(?<![A-Za-z\'])[a-z]{4,}(?![a-z])',R(p)))
for w in base:   # yasama shakllar: -s, -ed, -ing, -er, -est, -ly
    e=w[:-1] if w.endswith('e') else w; y=w[:-1]+'i' if w.endswith('y') else e
    words|={w+'s',w+'es',y+'es',y+'ed',e+'ing',y+'er',y+'est',w+'ly',y+'ly',w+w[-1]+'er',w+w[-1]+'est',w+w[-1]+'ed',w+w[-1]+'ing',y+'ness'}
words|=set('plov samsa lagman mahalla sped rote'.split())
words={w for w in words if re.fullmatch(r'[a-z]{4,}',w)}-bad
bits=len(words)*10//8*8; K=6; b=bytearray(bits//8)
for w in words:
    h1,h2=fnv(w,0),fnv(w,0x9e3779b9)|1
    for k in range(K): i=(h1+k*h2)%bits; b[i>>3]|=1<<(i&7)
json.dump({'bits':bits,'k':K,'data':base64.b64encode(bytes(b)).decode()},open(H+'/../../src/data/tutor/tanish.json','w'))
print(len(words),'so\'z,',bits//8//1024,'KB')
