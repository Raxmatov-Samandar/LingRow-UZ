"""Matematika darslari uchun yozuv yordamchilari va LaTeX tekshirgichi.

"="  — ayniyat: sonlarda ham, harflarning ixtiyoriy qiymatlarida ham to'g'ri bo'lishi shart.
"==" — shartli tenglik (tenglama, belgilash); saytda oddiy "=" bo'lib chiqadi. EX/Q ga root berilsa,
       har "==" ildiz(lar)dan kamida bittasida bajarilishi tekshiriladi.
"""
import random, re
from fractions import Fraction as F

def H(t): return {'t': 'h', 'x': t}
def P(t): return {'t': 'p', 'x': t}
def W(t): return {'t': 'w', 'x': t}
def FM(t): return {'t': 'f', 'x': t}
def L(items): return {'t': 'l', 'items': items}
def TB(head, rows): return {'t': 'tb', 'head': head, 'rows': rows}
def EX(p, steps, a, root=None): return {'prompt': p, 'steps': steps, 'answer': a, 'root': root}
def Q(p, right, wrong, explain, check, root=None):
    return {'prompt': p, 'right': right, 'wrong': wrong, 'explain': explain, 'check': check, 'root': root}
def topic(n, title, theory, examples, questions):
    return {'id': f'math-{n}', 'n': n, 'title': title, 'theory': theory, 'examples': examples, 'questions': questions}

def only(it):
    """Yechim yagona ekanini ham tekshiradi."""
    xs = list(it)
    assert len(xs) == 1, f'yagona yechim emas: {xs[:5]}'
    return xs[0]

class NotNumeric(Exception): pass

# Harflarga beriladigan tasodifiy (o'zgarmas urug'li) aniq qiymatlar; m, n, k — ko'rsatkich bo'lgani uchun butun.
def _point(seed):
    r = random.Random(seed)
    pool = [F(p, q) for p in range(-13, 14) for q in (1, 2, 3, 5) if p and F(p, q).denominator == q]
    env = dict(zip('abcdefghijlopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ', r.sample(pool, 49)))
    env.update(zip('mnk', r.sample(range(2, 8), 3)))
    return env
POINTS = [_point(s) for s in (1, 2, 3, 4)]

def _tokens(s):
    s = s.replace('\\,', '').replace('{,}', '.').replace('\\left', '').replace('\\right', '').replace('\\cdot', '*')
    s = re.sub(r'\s+', '', s)
    out = re.findall(r'\d+\.\d*\(\d+\)|\d+\.\d+|\d+|\\frac|[a-zA-Z]|[-+*:^(){}\[\]|]', s)
    if ''.join(out) != s: raise NotNumeric(s)
    return out

def _num(t):
    if '(' not in t: return F(t)
    whole, a, b = re.fullmatch(r'(\d+)\.(\d*)\((\d+)\)', t).groups()   # davriy kasr: 0{,}1(6)
    return int(whole) + (F(int(a + b) - int(a or 0), (10 ** len(b) - 1) * 10 ** len(a)))

def value(s, env=None):
    """LaTeX ifodaning aniq qiymati (Fraction); env — harflar qiymati."""
    env = env or {}
    tk = _tokens(s); i = 0
    if not tk: raise NotNumeric(s)
    def peek(): return tk[i] if i < len(tk) else None
    def eat(x=None):
        nonlocal i
        c = peek()
        if c is None or (x and c != x): raise NotNumeric(s)
        i += 1
        return c
    def expr():
        sign = 1
        if peek() == '-': eat(); sign = -1
        v = sign * term()
        while peek() in ('+', '-'): v = v + term() if eat() == '+' else v - term()
        return v
    def implicit(): return peek() is not None and (peek() in ('(', '[', '\\frac') or peek().isalpha())
    def term():
        v = power(); div = False
        while peek() in ('*', ':') or implicit():
            if implicit():
                assert not div, f'":" dan keyingi ko\'paytma qavssiz (ikki xil o\'qiladi): {s}'
                v = v * power(); continue
            if eat() == '*': v = v * power(); div = False
            else: v = v / power(); div = True
        return v
    def power():
        v = atom()
        if peek() == '^':
            eat()
            if peek() == '{': eat(); e = expr(); eat('}')
            else:
                c = eat(); e = letter(c) if c.isalpha() else F(c)
            if F(e).denominator != 1: raise NotNumeric(s)
            v = F(v) ** int(e)
        return v
    def letter(c):
        if c not in env: raise NotNumeric(s)
        return env[c]
    def atom():
        c = eat()
        if c in '([': v = expr(); eat(')' if c == '(' else ']'); return v
        if c == '|': v = abs(expr()); eat('|'); return v
        if c == '\\frac': return frac()
        if c.isalpha(): return letter(c)
        if not c[0].isdigit(): raise NotNumeric(s)
        v = _num(c)
        if peek() == '\\frac': eat(); v += frac()   # aralash son
        return v
    def frac():
        eat('{'); a = expr(); eat('}'); eat('{'); b = expr(); eat('}'); return F(a) / b
    v = expr()
    if i != len(tk): raise NotNumeric(s)
    return F(v)

def E(s):
    """Ifodaning "izi": sonli bo'lsa — qiymati, harfli bo'lsa — bir nechta nuqtadagi qiymatlari."""
    vs = tuple(value(s, p) for p in POINTS)
    return vs[0] if len(set(vs)) == 1 else vs

def lin(eq):
    """Chiziqli tenglama "l==r" → l-r = a·x+b dagi (a, b)."""
    l, r = eq.strip('$').split('==')
    f = lambda x: value(l, {'x': F(x)}) - value(r, {'x': F(x)})
    assert f(2) - f(1) == f(1) - f(0), f'chiziqli emas: {eq}'
    return f(1) - f(0), f(0)

def solve(eq):
    a, b = lin(eq)
    return -b / a

def roots(eq, lo=-30, hi=30):
    """Tenglamaning [lo; hi] dagi ildizlari, qadam 1/2 (kvadrat tenglamalarni to'liq tekshirish uchun)."""
    l, r = eq.split('==')
    return [F(k, 2) for k in range(2 * lo, 2 * hi + 1) if value(l, {'x': F(k, 2)}) == value(r, {'x': F(k, 2)})]

def check_text(s, where, stats, root=None):
    """Matndagi har bir $...$ ichidagi tengliklarni tekshiradi."""
    assert s.count('$') % 2 == 0, f'{where}: $ juft emas: {s}'
    assert '==' not in re.sub(r'\$[^$]*\$', '', s), f'{where}: == formuladan tashqarida: {s}'
    for m in re.findall(r'\$([^$]*)\$', s): check_chain(m, where, stats, root)

def check_chain(m, where, stats, root=None):
    for part in re.split(r'\\qquad', m):
        part = part.strip().rstrip(',')
        if '==' in part:
            sides = part.split('==')
            if root is None: stats['skip'].append(f'{where}: {part}'); continue
            envs = root if isinstance(root, list) else [root]
            def holds(r):
                return all(len({value(x, {**p, **r}) for x in sides}) == 1 for p in POINTS)
            try: ok = any(holds(r) for r in envs)
            except NotNumeric: stats['skip'].append(f'{where}: {part}'); continue
            assert ok, f'{where}: ildizda bajarilmaydi: {part}'
            stats['ok'] += 1; continue
        op = next((o for o in '=><' if o in part), None)
        if not op: continue
        try: rows = [[value(x, p) for x in part.split(op)] for p in POINTS]
        except NotNumeric: stats['skip'].append(f'{where}: {part}'); continue
        cmp = {'=': lambda a, b: a == b, '>': lambda a, b: a > b, '<': lambda a, b: a < b}[op]
        for vals in rows:
            assert all(cmp(a, b) for a, b in zip(vals, vals[1:])), f'{where}: XATO {part} -> {[str(v) for v in vals]}'
        stats['ok'] += 1
