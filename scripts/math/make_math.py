"""DTM Matematika darslari generatori: python -X utf8 scripts/math/make_math.py [-v]
Har javob mustaqil hisob bilan, matndagi har bir tenglik aniq kasrlarda tekshiriladi (qoidasi — mathlib.py);
xato bo'lsa to'xtaydi. -v: dastur tekshira olmagan formulalar ro'yxati (qo'lda ko'rish uchun)."""
import json, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from mathlib import E, agree, NotNumeric, check_text, check_chain, define, norm, holds, xset, GRID
import re
import b1, b1_2, b1_3, b2_1, b2_2, b2_3, b2_4, b3_1, b3_2, b3_3, b4_1, b4_2, b4_3, b5_1, b5_2, b5_3, b5_4, b7_1, b7_2, b7_3

OUT = Path(__file__).resolve().parents[2] / 'src/data/dtm/math'
SECTIONS = {1: b1.TOPICS + b1_2.TOPICS + b1_3.TOPICS,
            2: b2_1.TOPICS + b2_2.TOPICS + b2_3.TOPICS + b2_4.TOPICS,
            3: b3_1.TOPICS + b3_2.TOPICS + b3_3.TOPICS,
            4: b4_1.TOPICS + b4_2.TOPICS + b4_3.TOPICS,
            5: b5_1.TOPICS + b5_2.TOPICS + b5_3.TOPICS + b5_4.TOPICS,
            7: b7_1.TOPICS + b7_2.TOPICS + b7_3.TOPICS}   # 6-bo'limda (kitobda) faqat variantlar

def opt_value(s):
    if s.count('$') != 2 or s[0] != '$' or s[-1] != '$' or '=' in s or ';' in s or ',' in s.replace('{,}', '').replace('\\,', ''): return s
    if '\\pi' in s and re.search(r'(?<![a-z\\])n', s): return s   # umumiy yechim: to'plam bo'yicha solishtiriladi
    try: return E(s.strip('$'))
    except NotNumeric: return s

def show(x):
    """Shartli tenglik belgisi "==" saytda "=" bo'lib chiqadi."""
    if isinstance(x, str): return x.replace('==', '=')
    if isinstance(x, list): return [show(v) for v in x]
    if isinstance(x, dict): return {k: show(v) for k, v in x.items() if k not in ('root', 'sol', 'sys')}
    return x

def build(tp, stats):
    w = tp['id']
    # Hosila mavzularida nazariyadagi umumiy f, g, u, v — namuna funksiyalar; savolda ta'rif uning o'z matnidan olinadi.
    BASE = {'u': ('x', 'x^3+2x', False), 'v': ('x', '\\sin x+3', False), 'f': ('x', 'x^3+\\sin x', True), 'g': ('x', 'x^2+1', True)} if tp['n'] >= 95 else {}
    scope = lambda *t: define(t, BASE) if BASE else None
    define([])
    for b in tp['theory']:
        scope(b.get('x', ''))
        if b['t'] == 'f': check_chain(b['x'], w, stats); continue
        if b['t'] in 'gc': continue
        for s in [b.get('x', '')] + b.get('items', []) + [c for r in b.get('rows', []) for c in r]: check_text(s, w, stats)
    assert len(tp['examples']) == 4, w
    for i, e in enumerate(tp['examples'], 1):
        scope(e['prompt'], *e['steps'])
        for s in [e['prompt'], *e['steps'], e['answer']]: check_text(s, f'{w} misol {i}', stats, e['root'], e['sol'])
        if e['sys']:
            parts = re.findall(r'\$([^$]*)\$', e['prompt'])
            assert xset(e['sol'][0]) == tuple(all(holds(p, {'x': x}) for p in parts) for x in GRID), f'{w} misol {i}: sistema'
    assert len(tp['questions']) == 10, w
    assert len({q['prompt'] for q in tp['questions']}) == 10, f'{w}: takror savol'
    # To'g'ri javob o'rni: har mavzuda A–D teng taqsimlanadi, urug' o'zgarmas — qayta generatsiyada tartib saqlanadi.
    rnd = random.Random(w); slots = [0, 1, 2, 3] * 2 + rnd.sample(range(4), 2); rnd.shuffle(slots)
    qs = []
    for i, (q, slot) in enumerate(zip(tp['questions'], slots), 1):
        at = f'{w} savol {i}'
        scope(q['prompt'], q['explain'])
        check_text(q['prompt'], at, stats, q['root'], q['sol']); check_text(q['explain'], at, stats, q['root'], q['sol'])
        right, wrong = opt_value(q['right']), [opt_value(x) for x in q['wrong']]
        got = norm(q['check']())
        assert agree(got, right), f"{at}: hisob {got} != javob {q['right']}"
        assert len(wrong) == 3 and len({right, *wrong}) == 4 and not any(agree(right, x) for x in wrong), f'{at}: variantlar takror'
        opts = list(q['wrong']); opts.insert(slot, q['right'])
        qs.append({'prompt': q['prompt'], 'options': opts, 'answer': slot, 'explain': q['explain']})
    return show({**tp, 'questions': qs})

for n, topics in SECTIONS.items():
    stats = {'ok': 0, 'skip': []}
    data = {'section': n, 'topics': [build(t, stats) for t in topics]}
    assert [t['n'] for t in topics] == list(range(topics[0]['n'], topics[0]['n'] + len(topics)))
    (OUT / f'{n}.json').write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f"{n}-bo'lim: {len(topics)} mavzu, {sum(len(t['questions']) for t in topics)} savol; "
          f"{stats['ok']} tenglik tekshirildi, {len(stats['skip'])} tasi qo'lda ko'riladi")
    if '-v' in sys.argv: print(*stats['skip'], sep='\n')
