# 7-bo'lim yordamchilari: hosila va integral savollarining javobini mustaqil hisoblash. Yozuv qoidalari — b1.py va mathlib.py boshida.
# Matnda "$f(x)=...$" yozilsa, shu savol ichidagi f(2), f'(x), f''(x) lar o'sha ta'rif bo'yicha tekshiriladi (mathlib.define).
import math
from mathlib import *
from mathlib import deriv, quadr

INF = r'\infty'
def X(*xs): return [{'x': F(x) if not isinstance(x, float) else x} for x in xs]
def f_(expr, v='x'): return lambda t: value(expr, {v: t})
def dv(expr, x, k=1, v='x'):
    """k-tartibli hosilaning x dagi qiymati."""
    g = f_(expr, v)
    for _ in range(k): g = (lambda h: lambda t: deriv(h, t))(g)
    return norm(g(F(x) if not isinstance(x, float) else x))

def DV(expr, right, wrong, explain, pre='Hosilasini toping: ', name='f(x)'):
    """Hosila funksiyani topish: variantlar $...$ ifoda."""
    return Q(f'{pre}${name}={expr}$', right, wrong, explain, lambda: E(f"({expr})'"))
def DA(expr, x0, right, wrong, explain, k=1):
    """Hosilaning nuqtadagi qiymati; x0 — LaTeX."""
    return Q(f"$f(x)={expr}$ bo'lsa, $f{chr(39) * k}({x0})$ ni toping.", right, wrong, explain, lambda: dv(expr, value(x0), k))
def EQ7(expr, right, wrong, explain): return Q(f'Hisoblang: ${expr}$', right, wrong, explain, lambda: E(expr))

def sgn(expr, s=1):
    """GRID nuqtalarida hosila ishorasi s bilan bir xilmi."""
    out = []
    for x in GRID:
        try: d = deriv(f_(expr), x)   # norm emas: juda kichik qiymat nolga yaxlitlanmasin
        except (Undefined, ZeroDivisionError): d = None
        out.append(d is not None and abs(d) > 5e-11 and d * s > 0)
    return tuple(out)
def MONO(p, right, wrong, explain, expr, s=1, root=None):
    """O'sish (s=1) yoki kamayish (s=-1) oraliqlari: variantlar — ochiq oraliqlar."""
    return Q(p, right, wrong, explain, lambda: only(o for o in [right, *wrong] if xset(o) == sgn(expr, s)), root, sol=[right])
def ext(expr, kind=None):
    """GRID dagi ekstremum nuqtalar: hosila nol va ishorasi almashadi. kind: 'max', 'min' yoki None."""
    out = []
    for x in GRID:
        try:
            if dv(expr, x) != 0: continue
            a, b = dv(expr, x - F(1, 100)), dv(expr, x + F(1, 100))
        except (Undefined, ZeroDivisionError): continue
        if a * b < 0 and (kind is None or (kind == 'max') == (a > 0)): out.append(x)
    return out
def seg(expr, a, b, pick):
    """[a; b] kesmadagi eng katta (pick=max) yoki eng kichik (pick=min) qiymat; a, b — LaTeX."""
    u, w = value(a), value(b)
    return norm(pick(v for k in range(1441) if (v := at(expr, {'x': u + (w - u) * F(k, 1440) if not isinstance(w - u, float) else float(u) + float(w - u) * k / 1440})) is not None))

def tangent(expr, x0):
    k, y0 = dv(expr, x0), at(expr, {'x': F(x0)})
    return k, y0 - k * x0
def LINE(p, right, wrong, explain, line):
    """Variantlar — $y==kx+b$; line — hisoblangan (k, b)."""
    def kb(o): r = o.strip('$').split('==')[1]; b = value(r, {'x': F(0)}); return norm(value(r, {'x': F(1)}) - b), norm(b)
    return Q(p, right, wrong, explain, lambda: only(o for o in [right, *wrong] if kb(o) == tuple(line())))

def AQ(g, right, wrong, explain, pre='Boshlang\'ich funksiyalarini toping: ', name='f(x)'):
    """Boshlang'ich funksiya / aniqmas integral: hosilasi g ga teng variant yagona."""
    s = f'{pre}${name}={g}$' if name else f'{pre}$\\int {g}\\,dx$'
    return Q(s, right, wrong, explain, lambda: E(only(o for o in [right, *wrong] if agree(E(f"({o.strip('$')})'"), E(g))).strip('$')))
def area(top, bottom, a, b):
    """|top - bottom| ning [a; b] dagi integrali; a, b — LaTeX."""
    f, g, lo, hi = f_(top), f_(bottom), value(a), value(b)
    return norm(quadr(lambda x: abs(float(f(x)) - float(g(x))), lo, hi, True))
def cross(expr, a):
    """expr == a tenglamaning haqiqiy ildizlari soni (ekstremumlari GRID da yotgan ko'phad uchun)."""
    vs = [value(expr, {'x': F(x)}) - a for x in (-25, *ext(expr), 25)]
    return sum(v == 0 for v in vs) + sum(u * v < 0 for u, v in zip(vs, vs[1:]))
def rootof(expr, a, lo, hi):
    """expr == a ning [lo; hi] dagi yagona ildizi (ikkiga bo'lish)."""
    f = lambda x: float(value(expr, {'x': x})) - a
    lo, hi = float(lo), float(hi); s = f(lo)
    for _ in range(80):
        m = (lo + hi) / 2
        if f(m) * s > 0: lo = m
        else: hi = m
    return lo
