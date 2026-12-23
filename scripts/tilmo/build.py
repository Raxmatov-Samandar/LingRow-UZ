# Tilmo bilim bazasi va savolni tushunish modelini yasaydi: python -X utf8 scripts/tilmo/build.py
#   src/data/tutor/bilim.json — juftliklar, iboralar, predloglar, darslar (ilova kontentidan ham), talaffuz
#   src/data/tutor/model.json — savol → mavzu modeli (harf bo'laklari ustida o'qitilgan kichik neyron tarmoq)
# DIQQAT: savollar.txt (sinov to'plami) bu yerda ISHLATILMAYDI — model uni ko'rmasligi kerak.
import base64,json,os,random,re,sys
import numpy as np
H=os.path.dirname(os.path.abspath(__file__)); W=H+'/../../src/data/'; A=H+'/../../../lingrow_flutter/assets/data/'
J=lambda p:json.load(open(p,encoding='utf-8')); T=lambda f:[l.split('|') for l in open(H+'/'+f,encoding='utf-8').read().strip().split('\n') if l and l[0]!='#']
random.seed(7); np.random.seed(7)

# ── Bilim ────────────────────────────────────────────────────────────────────
pairs=[{'t':x[:-4],'uz':x[-4],'ru':x[-3],'en':x[-2],'ex':x[-1].split(';')} for x in T('juftliklar.txt')]
phrases={x[0]:[x[1],x[2],x[3],x[4]] for x in T('iboralar.txt')}
for i in J(W+'idioms.json')['idioms']: phrases.setdefault(i['idiom'].lower(),[i['uz'],i['ru'],i['en'],re.sub(r'[\[\]]','',i['ex'])])
vocab=J(A+'vocab_topics.json'); more={}
for t in vocab:
    for s in t['sections']:
        tb=s.get('table') or []
        if len(tb)>1 and tb[0][1].startswith("Ma'no"):
            for r in tb[1:]:
                for w in re.split(r'\s*/\s*',r[0]) if '/' in r[0] and len(r[0])<40 else [r[0]]:
                    k=re.sub(r'\s*\(.*?\)','',w).strip().lower()
                    if re.fullmatch(r"[a-z][a-z' -]{2,40}",k) and k not in phrases: more.setdefault(k,[r[1],'','',r[2] if len(r)>2 else ''])
preps=[[x[0],x[1],x[2]] for x in T('predloglar.txt')]
meta={x[0]:x for x in T('mavzular.txt')}
def lesson(id,t,level):
    m=meta.get(id)
    secs=[[s['heading'],s.get('text',''),[r for r in (s.get('table') or [])][:8],(s.get('examples') or [])[:3]] for s in t['sections']]
    quiz=[[e['q'],e['options'],e['answer'],e.get('explain','')] for e in t['exercises'] if e.get('type')=='choice' and 2<=len(e['options'])<=4 and not e.get('say')][:10]
    return {'id':id,'level':level,'title':t['title'],'intro':t.get('intro',''),'s':secs,'m':t['mistakes'][:8],'q':quiz,'en':m[2] if m else '','ru':m[3] if m else ''}
lessons=[]; web=set()
for l in ('beginner','elementary','intermediate','advanced','extra'):
    for k,t in J(W+f'path/lessons/{l}.json').items():
        web.add(k)
        if k in meta: lessons.append(lesson(k,t,l))
have={x['id'] for x in lessons}
for f in ('grammar_topics.json','sounds.json'):
    for t in J(A+f):
        if t['id'] not in have and t['id'] in meta: lessons.append(lesson(t['id'],t,t['level']))
for x in lessons: x['web']=x['id'] in web
missing=set(meta)-{x['id'] for x in lessons}
if missing: print('kontent topilmadi:',missing)
wrong={}   # darslardagi "xato gap → to'g'risi, izoh": aynan shu gap yozilsa, darhol tanib olinadi
for t in [*J(A+'grammar_topics.json'),*vocab]+[t for l in ('beginner','elementary','intermediate','advanced') for t in J(W+f'path/lessons/{l}.json').values()]:
    for m in t['mistakes']:
        if len(m)>2 and re.match(r"[A-Za-z\"']",m[0]) and len(m[0].split())>1: wrong[re.sub(r"[^a-z' ]",'',m[0].lower()).strip()]=[m[1],m[2]]
bilim={'pairs':pairs,'phrases':phrases,'more':more,'preps':preps,'lessons':lessons,'wrong':wrong}
json.dump(bilim,open(W+'tutor/bilim.json','w',encoding='utf-8',newline='\n'),ensure_ascii=False,separators=(',',':'))
print(f"juftlik {len(pairs)}, ibora {len(phrases)}+{len(more)}, dars {len(lessons)}, xato gap {len(wrong)}, {os.path.getsize(W+'tutor/bilim.json')//1024} KB")

# ── O'qitish to'plami ────────────────────────────────────────────────────────
bot=J(W+'tutor/tilmo-bot.json')
MERGE={'articles_grammar':'g-articles','prepositions':'g-dep-prep','conditionals':'int-06','passive':'int-05','modals':'int-03','phrasal_verbs':'g-phrasal','comparatives':'ele-05','countable':'beg-06','gerund_infinitive':'int-08','reported_speech':'int-09','relative_clauses':'int-12','question_forms':'g-questions','irregular_verbs':'ele-02','common_mistakes':'int-16','linking_words':'int-15','paraphrase':'adv-11'}
SKIP={'translate','greeting_x'}
alias={}
for k,m in meta.items(): alias[k]=[a.strip() for a in m[1].split(',') if a.strip()]
OWN={a for v in alias.values() for a in v}   # mavzular.txt dagi atama boshqa mavzuga qo'shilib ketmasin
for i in bot['intents']:
    if i['id'] in SKIP: continue
    alias.setdefault(MERGE.get(i['id'],i['id']),[]).extend(k for k in i['keywords'] if i['id'] not in MERGE or k not in OWN)
for x in T('niyatlar.txt'): alias.setdefault(x[0],[]).extend(a.strip() for a in x[1].split(',') if a.strip())
GRAM=set(meta)
UZ=['{} nima','{} nima degani','{} qanday ishlatiladi','{} qachon ishlatiladi','{} qoidasi','{} haqida','{} haqida tushuntir','{} tushuntirib ber','{} ni tushuntiring','{} ga misol','{} misol ber','{} qanday yasaladi','{} formulasi','{} ni qanday ishlataman','{} qaysilar','{} mavzusi','{} qoidasini ayt','{} bilmayman','{} tushunmayapman','{} qiyin','{} uchun mashq','menga {} kerak','{} bilan gap tuz','{} ni tushuntirib bering iltimos','{} qanaqa boladi','{} nimaga kerak','{} qoyilmaydigan holatlar','{} da qanday ozgaradi','{} haqida batafsil','{} haqida malumot ber','{} qanday boladi','menga {} ni orgat','{} mavzusini tushunmadim','{} dars','{}']
EN=['what is {}','how do i use {}','when do i use {}','how to use {}','explain {}','tell me about {}','{} rules','{} examples','example of {}','how to make {}','how does {} work','i dont understand {}','help with {}','{}']
RU=['что такое {}','как использовать {}','когда используется {}','объясни {}','правило {}','примеры {}','как образуется {}','расскажи про {}','не понимаю {}','{}']
PL=['{}','{}?','{} qanaqa','{} haqida','bilasizmi {}','{} aytib bering','{} desangiz','qani {}','{} menga','{} hozir','iltimos {}','{} ayting','{} bilmoqchiman','ayt {}','{} kerak edi','salom {}','{} yordam ber','men {}','{} qanday','please {}','{} help','подскажи {}','скажи {}','{} пожалуйста']
cyr=lambda s:bool(re.search('[а-яё]',s))
LAT=re.compile("[a-z]")
def noise(s):
    s=s.replace("'",'') if random.random()<.45 else s
    if random.random()<.45 and len(s)>6:
        for _ in range(1+(random.random()<.25)):
            i=random.randrange(1,len(s)-1); r=random.random()
            s=s[:i]+s[i+1:] if r<.35 else s[:i]+s[i]+s[i:] if r<.55 else s[:i]+s[i+1]+s[i]+s[i+2:] if r<.8 else s[:i]+random.choice('aeiouqhksn')+s[i+1:]
    return s
classes=sorted(alias); X=[]; Y=[]
PER=170
for ci,c in enumerate(classes):
    al=list(dict.fromkeys(a.lower() for a in alias[c])); own=[]
    for a in al: own.append(a)
    while len(own)<PER:
        a=random.choice(al); f=RU if cyr(a) else (EN if c in GRAM and random.random()<.35 else UZ) if c in GRAM else PL
        s=random.choice(f).format(a)
        if random.random()<.12 and c in GRAM and len(al)>1: s=random.choice(al[:6])+' '+s
        own.append(noise(s))
    X+=own; Y+=[ci]*len(own)
print('sinflar',len(classes),'namunalar',len(X))

# ── Model: harf 3–5 bo'laklari va so'zlar → 28 o'lchamli vektor → mavzu ──────
DIM,EMB=8192,28
def fnv(s):
    h=2166136261
    for c in s: h=((h^ord(c))*16777619)&0xffffffff
    return h
def norm(s): return re.sub(r'\s+',' ',re.sub(r"[^0-9a-zа-я /.-]",' ',re.sub("[‘’ʻʼ`´']",'',s.lower().replace('ё','е')))).strip()
def feats(s):
    f=set()
    for w in norm(s).split(' ')[:24]:
        if not w: continue
        f.add('='+w); p='<'+w+'>'
        for n in (3,4,5):
            for i in range(len(p)-n+1): f.add(p[i:i+n])
    ws=norm(s).split(' ')
    for a,b in zip(ws,ws[1:]): f.add(a+'_'+b)
    return [fnv(x)%DIM for x in f] or [0]
F=[feats(x) for x in X]; M=min(110,max(map(len,F))); idx=np.full((len(F),M),DIM,int); 
for i,f in enumerate(F): f=f[:M]; idx[i,:len(f)]=f
cnt=np.minimum([len(f) for f in F],M).astype(np.float32); y=np.array(Y); K=len(classes)
E=np.random.normal(0,.08,(DIM+1,EMB)).astype(np.float32); E[DIM]=0; C=np.random.normal(0,.08,(K,EMB)).astype(np.float32); B=np.zeros(K,np.float32)
opt=[[np.zeros_like(p),np.zeros_like(p)] for p in (E,C,B)]; step=0; lr=.012
for ep in range(9):
    order=np.random.permutation(len(y)); loss=ok=0
    for k in range(0,len(y),384):
        b=order[k:k+384]; I=idx[b]; keep=(np.random.random(I.shape)>.15)[...,None]; e=E[I]*keep; s=np.sqrt(cnt[b])[:,None]; h=e.sum(1)/s
        z=h@C.T+B; z-=z.max(1,keepdims=True); p=np.exp(z); p/=p.sum(1,keepdims=True); loss-=np.log(p[np.arange(len(b)),y[b]]+1e-9).sum(); ok+=(p.argmax(1)==y[b]).sum()
        p[np.arange(len(b)),y[b]]-=1; p/=len(b); gC=p.T@h+1e-5*C; gB=p.sum(0); gh=(p@C)/s; gE=np.zeros_like(E); np.add.at(gE,I.ravel(),(np.repeat(gh[:,None,:],M,1)*keep).reshape(-1,EMB)); gE[DIM]=0
        step+=1
        for P,g,(m,v) in zip((E,C,B),(gE,gC,gB),opt): m*=.9; m+=.1*g; v*=.999; v+=.001*g*g; P-=lr*(m/(1-.9**step))/(np.sqrt(v/(1-.999**step))+1e-8)
        E[DIM]=0
    lr*=.8; print(f'{ep+1}: xato {loss/len(y):.3f}, to\'g\'ri {ok/len(y)*100:.1f}%',flush=True)
q=lambda P:(base64.b64encode(np.clip(np.round(P/np.abs(P).max()*127),-127,127).astype(np.int8).tobytes()).decode(),float(np.abs(P).max()/127))
e,es=q(E[:DIM]); c,cs=q(C)
json.dump({'dim':DIM,'emb':EMB,'classes':classes,'e':e,'es':es,'c':c,'cs':cs,'b':[round(float(x),4) for x in B],'keys':{c:' '.join(sorted({w for a in alias[c] for w in norm(a).split(' ') if len(w)>1})) for c in classes if c!='unknown'},'alias':{c:list(dict.fromkeys(re.sub("[‘’ʻʼ`´']",'',a.lower().replace('ё','е')) for a in alias[c])) for c in GRAM}},open(W+'tutor/model.json','w',encoding='utf-8',newline='\n'),ensure_ascii=False,separators=(',',':'))
print('model',os.path.getsize(W+'tutor/model.json')//1024,'KB')
