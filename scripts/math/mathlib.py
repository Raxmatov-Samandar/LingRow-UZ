"""Matematika darslari uchun yozuv yordamchilari va LaTeX tekshirgichi.

"="  — ayniyat: sonlarda ham, harflarning ixtiyoriy qiymatlarida ham to'g'ri bo'lishi shart.
"==" — shartli tenglik (tenglama, belgilash); saytda oddiy "=" bo'lib chiqadi. EX/Q ga root berilsa,
       har "==" ildiz(lar)dan kamida bittasida bajarilishi tekshiriladi.
Tengsizliklar: EX/Q ga sol=[...] berilsa, matndagi har bir x li tengsizlik va oraliq shu to'plamlardan
       biriga aynan teng ekani son o'qidagi nuqtalarda tekshiriladi (IQ buni o'zi qiladi).
"""
import math, random, re
from fractions import Fraction as F

def H(t): return {'t': 'h', 'x': t}
def P(t): return {'t': 'p', 'x': t}
def W(t): return {'t': 'w', 'x': t}
def FM(t): return {'t': 'f', 'x': t}
def L(items): return {'t': 'l', 'items': items}
def TB(head, rows): return {'t': 'tb', 'head': head, 'rows': rows}
def EX(p, steps, a, root=None, sol=None, sys=False):
    """sys=True: savoldagi tengsizliklar — sistema, sol[0] ularning umumiy yechimi ekani ham tekshiriladi."""
    return {'prompt': p, 'steps': steps, 'answer': a, 'root': root, 'sol': sol, 'sys': sys}
def Q(p, right, wrong, explain, check, root=None, sol=None):
    return {'prompt': p, 'right': right, 'wrong': wrong, 'explain': explain, 'check': check, 'root': root, 'sol': sol}
def IQ(p, right, wrong, explain, ineqs, sol=()):
    """Tengsizlik (ro'yxat bo'lsa — sistema): to'g'ri variant yechimlar to'plami bo'yicha topiladi."""
    ineqs = [ineqs] if isinstance(ineqs, str) else ineqs
    want = lambda: tuple(all(holds(i, {'x': x}) for i in ineqs) for x in GRID)
    return Q(p, right, wrong, explain, lambda: only(o for o in [right, *wrong] if xset(o) == want()), sol=[right, *ineqs, *sol])
def DQ(p, right, wrong, explain, expr, sol=()):
    """Aniqlanish sohasi: to'g'ri variant ifoda ma'noga ega bo'lgan nuqtalar bo'yicha topiladi."""
    want = lambda: tuple(at(expr, {'x': x}) is not None for x in GRID)
    return Q(p, right, wrong, explain, lambda: only(o for o in [right, *wrong] if xset(o) == want()), sol=[right, *sol])
def G(exprs, xr, yr, dots=(), asym=()):
    """Grafik: exprs — x ning LaTeX ifodalari, dots — [x, y] nuqtalar (grafikda yotishi tekshiriladi), asym — vertikal asimptotalar."""
    for x, y in dots: assert any(value(e, {'x': F(x)}) == F(y) for e in exprs), f'nuqta grafikda emas: {x}, {y}'
    lines = []
    for e in exprs:
        pts = []   # None — uzilish (aniqlanmagan yoki chizmadan tashqaridagi qism)
        for k in range(xr[0] * 10, xr[1] * 10 + 1):
            y = at(e, {'x': F(k, 10)})
            if y is not None and yr[0] <= y <= yr[1]: pts.append([k / 10, round(float(y), 3)])
            elif pts and pts[-1]: pts.append(None)
        lines.append({'x': f'$y={e}$', 'pts': pts if pts[-1] else pts[:-1]})
    g = {'t': 'g', 'xr': list(xr), 'yr': list(yr), 'lines': lines, 'dots': [[float(x), float(y)] for x, y in dots]}
    return {**g, 'asym': list(asym)} if asym else g
def topic(n, title, theory, examples, questions):
    return {'id': f'math-{n}', 'n': n, 'title': title, 'theory': theory, 'examples': examples, 'questions': questions}

def only(it):
    """Yechim yagona ekanini ham tekshiradi."""
    xs = list(it)
    assert len(xs) == 1, f'yagona yechim emas: {xs[:5]}'
    return xs[0]

def tx(v):
    """Sonning LaTeX yozuvi: butun, chekli o'nli yoki oddiy kasr."""
    v = F(v)
    if v.denominator == 1: return str(v.numerator)
    if 1000 % v.denominator == 0: return f'{float(v):g}'.replace('.', '{,}')
    return ('-' if v < 0 else '') + r'\frac{%d}{%d}' % (abs(v.numerator), v.denominator)
def va(xs): return ' va '.join(f'${tx(x)}$' for x in xs)
def pt(x, y): return f'$({tx(x)};{tx(y)})$'

class NotNumeric(Exception): pass
class Undefined(NotNumeric): pass   # shu nuqtada ma'nosi yo'q (manfiy son ildizi)

# Harflarga beriladigan tasodifiy (o'zgarmas urug'li) aniq qiymatlar; m, n, k — ko'rsatkich bo'lgani uchun butun.
def _point(seed):
    r = random.Random(seed)
    pool = [F(p, q) for p in range(-13, 14) for q in (1, 2, 3, 5) if p and F(p, q).denominator == q]
    env = dict(zip('abcdefghijlopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ', r.sample(pool, 49)))
    env.update(zip('mnk', r.sample(range(2, 8), 3)))
    env.update(zip(('x_1', 'x_2', 'y_1', 'y_2'), r.sample(pool, 4)))
    return {k: abs(v) for k, v in env.items()} if seed > 4 else env
POINTS = [_point(s) for s in (1, 2, 3, 4, 5, 6)]   # oxirgi ikkitasi musbat — ildizli ayniyatlar uchun

def _tokens(s):
    s = s.replace('\\,', '').replace('{,}', '.').replace('\\left', '').replace('\\right', '').replace('\\cdot', '*')
    # \log_2 8 va 2^3 da bir belgili asos/ko'rsatkich qavsga olinadi — bo'shliq o'chganda keyingi son bilan qo'shilmasin
    s = re.sub(r'(\\log_|\^)(\w)', r'\1{\2}', s)
    s = re.sub(r'\s+', '', s)
    out = re.findall(r'\d+\.\d*\(\d+\)|\d+\.\d+|\d+|\\frac|\\sqrt|\\%|\\log_|\\lg|[a-zA-Z]_\d|[a-zA-Z]_[a-z]|[a-zA-Z]_\{[^}]*\}|[a-zA-Z]|[-+*:^(){}\[\]|]', s)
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
    def implicit(): return peek() is not None and (peek() in ('(', '[', '\\frac', '\\sqrt', '\\log_', '\\lg') or peek()[0].isalpha())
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
            v = powr(v, e)
        return v
    def letter(c):
        if c not in env: raise NotNumeric(s)
        return F(env[c]) if isinstance(env[c], int) else env[c]
    def atom():
        c = eat()
        if c in '([': v = expr(); eat(')' if c == '(' else ']'); return v
        if c == '|': v = abs(expr()); eat('|'); return v
        if c == '\\frac': return frac()
        if c == '\\sqrt':
            n = 2
            if peek() == '[': eat(); n = int(expr()); eat(']')
            eat('{'); v = expr(); eat('}'); return rootn(v, n)
        if c in ('\\log_', '\\lg'):   # argument — bitta ko'paytuvchi: \\log_2 x^3, \\log_2(x+1); \\log_2^2 x — logarifm kvadrati
            b = 10
            if c == '\\log_': eat('{'); b = expr(); eat('}')
            k = 1
            if peek() == '^': eat(); eat('{'); k = int(expr()); eat('}')
            return log(power(), b) ** k
        if c[0].isalpha(): return letter(c)
        if not c[0].isdigit(): raise NotNumeric(s)
        v = _num(c)
        if peek() == '\\frac': eat(); v += frac()   # aralash son
        if peek() == '\\%': eat(); v /= 100
        return v
    def frac():
        eat('{'); a = expr(); eat('}'); eat('{'); b = expr(); eat('}'); return a / b if isinstance(a, float) else F(a) / b
    v = expr()
    if i != len(tk): raise NotNumeric(s)
    return v if isinstance(v, float) else F(v)

def root2(v):
    """Kvadrat ildiz: aniq chiqsa Fraction, bo'lmasa float."""
    if v < 0: raise Undefined(v)
    if isinstance(v, float): return math.sqrt(v)
    p, q = math.isqrt(F(v).numerator), math.isqrt(F(v).denominator)
    return F(p, q) if F(p, q) ** 2 == v else math.sqrt(v)

def rootn(v, n):
    """n-darajali ildiz (toq n da manfiy son ham mumkin); aniq chiqsa Fraction."""
    if n == 2: return root2(v)
    if v < 0:
        if n % 2 == 0: raise Undefined(v)
        return -rootn(-v, n)
    if isinstance(v, float): return v ** (1 / n)
    p, q = (round(x ** (1 / n)) for x in (F(v).numerator, F(v).denominator))
    return F(p, q) if F(p, q) ** n == v else float(v) ** (1 / n)

def powr(v, e):
    """v^e: kasr ko'rsatkich faqat manfiy bo'lmagan asosda; aniq chiqsa Fraction."""
    n = norm(e)
    if not isinstance(n, float) and F(n).denominator == 1: return (v if isinstance(v, float) else F(v)) ** int(n)
    if v < 0: raise Undefined(v)
    if v == 0:
        if e < 0: raise ZeroDivisionError
        return F(0)
    r = v if isinstance(n, float) else rootn(v, F(n).denominator)
    if not isinstance(n, float) and not isinstance(r, float): return r ** F(n).numerator
    return math.exp(min(700, float(e) * _ln(v)))

def _ln(v): return math.log(v) if isinstance(v, float) else math.log(F(v).numerator) - math.log(F(v).denominator)
def log(v, b):
    if v <= 0 or b <= 0 or b == 1: raise Undefined(v)
    x = _ln(v) / _ln(b); f = F(x).limit_denominator(12)
    exact = not isinstance(v, float) and not isinstance(b, float) and abs(f - x) < 1e-9 and F(v) ** f.denominator == F(b) ** f.numerator
    return f if exact else x

def norm(v):
    if not isinstance(v, float): return v
    f = F(v).limit_denominator(1000)
    return f if abs(float(f) - v) < 1e-10 * max(1, abs(v)) else round(v, 8)

def at(s, env):
    """Qiymat yoki None (shu nuqtada ifoda ma'noga ega emas)."""
    try: return norm(value(s, env))
    except (Undefined, ZeroDivisionError): return None

def same(xs):
    return all(abs(a - b) <= 1e-9 * max(1, abs(a)) if isinstance(a, float) or isinstance(b, float) else a == b for a, b in zip(xs, xs[1:]))

# --- Tengsizliklar ---
GRID = [F(k, 6) for k in range(-150, 151)]
OPS = {'<': lambda a, b: a < b, '>': lambda a, b: a > b, '\\le': lambda a, b: a <= b, '\\ge': lambda a, b: a >= b}
_OP = re.compile(r'(\\le(?!ft)|\\ge|<|>)')
def holds(chain, env):
    p = _OP.split(chain.strip('$'))
    vs = [at(x, env) for x in p[::2]]
    return None not in vs and all(OPS[o.strip()](a, b) for a, o, b in zip(vs, p[1::2], vs[1:]))

def _inside(iv, x):
    a, b = iv.strip()[1:-1].split(';')
    lo = '\\infty' in a or (x > value(a) or iv.strip()[0] == '[' and x == value(a))
    hi = '\\infty' in b or (x < value(b) or iv.strip()[-1] == ']' and x == value(b))
    return lo and hi

_SETS = {}
def xset(o):
    """Variant yoki tengsizlikning GRID dagi to'plami: "$x<3$", "$x<1$ yoki $x>5$", "$[2;5)\\cup(7;+\\infty)$"."""
    if o not in _SETS:
        def one(p, x):
            p = p.strip('$ ')
            if ';' in p: return any(_inside(i, x) for i in p.split('\\cup'))
            if '==' in p: l, r_ = p.split('=='); return at(l, {'x': x}) == at(r_, {'x': x}) is not None
            return holds(p, {'x': x})
        if o == "Yechimi yo'q": _SETS[o] = (False,) * len(GRID)
        elif o == "Istalgan son": _SETS[o] = (True,) * len(GRID)
        else: _SETS[o] = tuple(any(one(p, x) for p in o.split(' yoki ')) for x in GRID)
    return _SETS[o]

def agree(a, b):
    """Ikki "iz" bir xil ifodami: ikkalasi ham aniqlangan nuqtalarda solishtiriladi (kamida ikkita)."""
    if isinstance(a, str) or isinstance(b, str): return a == b
    a = a if isinstance(a, tuple) else (a,) * len(POINTS)
    b = b if isinstance(b, tuple) else (b,) * len(POINTS)
    ps = [p for p in zip(a, b) if None not in p]
    return len(ps) >= 2 and all(same(p) for p in ps)

def E(s):
    """Ifodaning "izi": sonli bo'lsa — qiymati, harfli bo'lsa — bir nechta nuqtadagi qiymatlari."""
    vs = tuple(at(s, p) for p in POINTS)
    assert sum(v is not None for v in vs) >= 2, s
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

def rts(eq):
    """Irratsional/darajali tenglamaning GRID dagi ildizlari (aniqlanish sohasi hisobga olinadi)."""
    l, r = eq.split('==')
    def ok(x):   # nisbiy solishtirish: 3^(-20) kabi juda kichik qiymatlar teng deb olinmasin
        try: a, b = value(l, {'x': x}), value(r, {'x': x})
        except (Undefined, ZeroDivisionError): return False
        return a == b or (isinstance(a, float) or isinstance(b, float)) and abs(a - b) <= 1e-10 * max(abs(a), abs(b))
    return [x for x in GRID if ok(x)]

def quad(eq):
    """Kvadrat tenglamaning haqiqiy ildizlari (o'sish tartibida)."""
    l, r = eq.strip('$').split('==')
    f = lambda x: value(l, {'x': F(x)}) - value(r, {'x': F(x)})
    c = f(0); a = (f(1) + f(-1)) / 2 - c; b = f(1) - a - c
    assert a and all(f(k) == a*k*k + b*k + c for k in (2, 5, -7)), f'kvadrat tenglama emas: {eq}'
    d = b*b - 4*a*c
    return [] if d < 0 else sorted({(-b + s * root2(d)) / (2*a) for s in (1, -1)})

def sys2(e1, e2):
    """Ikki noma'lumli chiziqli sistema: (x, y)."""
    rows = []
    for e in (e1, e2):
        l, r = e.split('==')
        f = lambda x, y: value(l, {'x': F(x), 'y': F(y)}) - value(r, {'x': F(x), 'y': F(y)})
        c = f(0, 0); a, b = f(1, 0) - c, f(0, 1) - c
        assert f(3, -5) == 3*a - 5*b + c, f'chiziqli emas: {e}'
        rows.append((a, b, -c))
    (a, b, c), (d, e, g) = rows
    D = a*e - b*d
    return (c*e - b*g) / D, (a*g - c*d) / D

def check_text(s, where, stats, root=None, sol=None):
    """Matndagi har bir $...$ ichidagi tengliklarni tekshiradi."""
    assert s.count('$') % 2 == 0, f'{where}: $ juft emas: {s}'
    assert '==' not in re.sub(r'\$[^$]*\$', '', s), f'{where}: == formuladan tashqarida: {s}'
    for m in re.findall(r'\$([^$]*)\$', s): check_chain(m, where, stats, root, sol)

def check_chain(m, where, stats, root=None, sol=None):
    for part in re.split(r'\\qquad', m):
        part = part.strip().rstrip(',')
        if part in OPS: continue   # belgining o'zi
        if '==' in part:
            sides = part.split('==')
            if root is None: stats['skip'].append(f'{where}: {part}'); continue
            envs = root if isinstance(root, list) else [root]
            def fits(r):
                rows = [[at(x, {**p, **r}) for x in sides] for p in POINTS]
                return all(None not in v and same(v) for v in rows)
            try: ok = any(fits(r) for r in envs)
            except NotNumeric: stats['skip'].append(f'{where}: {part}'); continue
            assert ok, f'{where}: ildizda bajarilmaydi: {part}'
            stats['ok'] += 1; continue
        if sol and (_OP.search(part) and 'x' in part or re.match(r'[(\[][^;]*;[^;]*[)\]]', part)):
            try: got = xset(part)
            except NotNumeric: stats['skip'].append(f'{where}: {part}'); continue
            assert any(got == xset(o) for o in sol), f'{where}: yechim boshqa: {part}'
            stats['ok'] += 1; continue
        if '=' in part:
            try: rows = [[at(x, p) for x in part.split('=')] for p in POINTS]
            except NotNumeric: stats['skip'].append(f'{where}: {part}'); continue
            rows = [v for v in rows if None not in v]
            assert len(rows) >= 2, f'{where}: tekshirib bo\'lmadi: {part}'
            for v in rows: assert same(v), f'{where}: XATO {part} -> {[str(x) for x in v]}'
            stats['ok'] += 1
        elif _OP.search(part):
            try: ok = [holds(part, p) for p in POINTS]
            except NotNumeric: ok = [False, True]
            if all(ok): stats['ok'] += 1; continue
            assert any(c.isalpha() for c in re.sub(r'\\[a-z]+', '', part)), f'{where}: XATO {part}'
            stats['skip'].append(f'{where}: {part}')
