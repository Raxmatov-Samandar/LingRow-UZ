"""Video darslar mini-testi: quiz_a.txt + quiz_b.txt -> src/data/lessonQuiz.json

    python -X utf8 scripts/lessons/make_lesson_quiz.py

Dars nomi, bloki va qoidasi video manbasidan (../video_lessons/tools/*_shorts.py).
Sayt darsni blok + sarlavha bo'yicha topadi, shuning uchun sarlavha o'zgarsa qayta ishga tushiring.
"""
import json, sys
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

out = [{'block': lessons[i]['block'], 'title': lessons[i]['title'], 'rule': lessons[i]['rule'], 'questions': qs}
       for i, qs in quiz.items()]
dest = ROOT / 'src' / 'data' / 'lessonQuiz.json'
dest.write_text('[\n' + ',\n'.join(json.dumps(x, ensure_ascii=False) for x in out) + '\n]\n', encoding='utf8', newline='\n')
print(len(out), 'dars,', sum(len(x['questions']) for x in out), 'savol,', dest.stat().st_size // 1024, 'KB')
