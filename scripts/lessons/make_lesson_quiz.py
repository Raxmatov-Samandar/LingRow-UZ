"""Video darslar mini-testi va mashqi:
quiz_a.txt + quiz_b.txt         -> src/data/lessonQuiz.json
practice_a.txt + practice_b.txt -> src/data/lessonPractice.json (so'zlar lug'atdan: dictionary.json)

    python -X utf8 scripts/lessons/make_lesson_quiz.py

Dars nomi, bloki va qoidasi video manbasidan (../video_lessons/tools/*_shorts.py).
Sayt darsni blok + sarlavha bo'yicha topadi, shuning uchun sarlavha o'zgarsa qayta ishga tushiring.
"""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT.parent / 'video_lessons' / 'tools'))

lessons = {}
for lvl in ('a1', 'a2', 'b1', 'b2', 'c1'):
    for s in __import__(f'{lvl}_shorts').SHORTS:
        lessons[f"{lvl}-{s['id']}"] = s

quiz, cur, errors = {}, None, []
for name in ('quiz_a.txt', 'quiz_b.txt'):
    for n, line in enumerate((HERE / name).read_text(encoding='utf8').splitlines(), 1):
        if not line.strip() or line.startswith('#'):
            continue
        if line.startswith('@'):
            cur = line[1:].strip()
            if cur in quiz or cur not in lessons:
                errors.append(f'{name}:{n} takror yoki notanish dars {cur}')
            quiz[cur] = []
            continue
        q, *opts = [p.strip() for p in line.split(' | ')]
        if len(opts) not in (3, 4) or len(set(opts)) != len(opts) or not all(opts):
            errors.append(f'{name}:{n} variantlar: {line}')
        if q.count('___') > 1:
            errors.append(f"{name}:{n} ikkita bo'sh joy")
        quiz[cur].append({'o': opts} if q == '=' else {'q': q, 'o': opts})

for i in lessons.keys() - quiz.keys():
    errors.append(f"testi yo'q dars: {i}")
seen = {}
for i, qs in quiz.items():
    if len(qs) != 5:
        errors.append(f'{i}: {len(qs)} ta savol')
    for q in qs:
        key = q.get('q') or q['o'][0]
        if key in seen:
            errors.append(f'{i}: savol {seen[key]} da ham bor: {key}')
        seen[key] = i
if errors:
    sys.exit('\n'.join(errors))

out = [{'id': i, 'block': lessons[i]['block'], 'title': lessons[i]['title'], 'rule': lessons[i]['rule'], 'questions': qs}
       for i, qs in quiz.items()]
dest = ROOT / 'src' / 'data' / 'lessonQuiz.json'
dest.write_text('[\n' + ',\n'.join(json.dumps(x, ensure_ascii=False) for x in out) + '\n]\n', encoding='utf8', newline='\n')
print(len(out), 'dars,', sum(len(x['questions']) for x in out), 'savol,', dest.stat().st_size // 1024, 'KB')

# ---- lug'at va talaffuz gaplari
# dictionary.json dagi xato transkripsiyalar (u yerda tuzatilsa, bu ro'yxat keraksiz bo'ladi)
IPA_FIX = {'number': '/ˈnʌmbɚ/', 'thank': '/θæŋk/', 'while': '/waɪl/', 'behind': '/bɪˈhaɪnd/', 'unless': '/ənˈlɛs/',
           'write': '/raɪt/', 'painting': '/ˈpeɪntɪŋ/', 'road': '/roʊd/', 'must': '/mʌst/'}
dic = {}
for x in json.loads((ROOT / 'src/data/vocabulary/dictionary.json').read_text(encoding='utf8')):
    dic.setdefault(x['en'].lower(), x)
UZ_FIX = {'cousin': 'amakivachcha, xolavachcha'}
def_fix = dict(l.split('|') for l in (HERE / 'words_fix.txt').read_text(encoding='utf8').splitlines() if l[:1] not in ('', '#'))


def clean(text):
    '''"a man : the man..." -> "a man"; ortiqcha bo'shliq va nuqtasiz.'''
    text = ' '.join(re.split(r'\s+:\s*', text)[0].split()).rstrip('.,: ')
    return text[0].lower() + text[1:]


words, practice = {}, {}
for name in ('practice_a.txt', 'practice_b.txt'):
    for n, line in enumerate((HERE / name).read_text(encoding='utf8').splitlines(), 1):
        if not line.strip() or line.startswith('#'):
            continue
        if line.startswith('@'):
            cur = line[1:].strip()
            if cur in practice or cur not in lessons:
                errors.append(f'{name}:{n} takror yoki notanish dars {cur}')
            practice[cur] = {'words': [], 'phrases': []}
        elif line.startswith('w:'):
            for w in (w.strip() for w in line[2:].split(',')):
                x = dic.get(w.lower())
                if not x or not all(x.get(k) for k in ('ipaUs', 'uz', 'ru', 'defEn', 'defUz')):
                    errors.append(f"{name}:{n} lug'atda yo'q yoki to'liq emas: {w}")
                    continue
                words[w] = {'ipa': IPA_FIX.get(w, x['ipaUs']), 'uz': UZ_FIX.get(w, x['uz']), 'ru': x['ru'],
                            'defEn': def_fix.get(w) or clean(x['defEn']), 'defUz': x['defUz']}
                practice[cur]['words'].append(w)
        else:
            en, uz = line.split(' = ')
            practice[cur]['phrases'].append([en.strip(), uz.strip()])
for i in lessons:
    p = practice.get(i, {'words': [], 'phrases': []})
    if len(set(p['words'])) != 8 or len({e for e, _ in p['phrases']}) != 5:
        errors.append(f"{i}: 8 ta so'z va 5 ta gap bo'lishi kerak")
errors += [f"words_fix.txt: {w} darslarda yo'q" for w in def_fix if w not in words]
if errors:
    sys.exit('\n'.join(errors))
dest = ROOT / 'src' / 'data' / 'lessonPractice.json'
dest.write_text('{"lessons": {\n' + ',\n'.join(f'{json.dumps(i)}: {json.dumps(p, ensure_ascii=False)}' for i, p in practice.items())
                + '\n},\n"words": {\n' + ',\n'.join(f'{json.dumps(w)}: {json.dumps(x, ensure_ascii=False)}' for w, x in words.items())
                + '\n}}\n', encoding='utf8', newline='\n')
print(len(practice), 'dars,', len(words), "so'z,", dest.stat().st_size // 1024, 'KB')
