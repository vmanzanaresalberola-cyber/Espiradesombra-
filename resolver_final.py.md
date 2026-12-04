"""
resolver(a, b, j0)

Ecuación: j = (a + a/b**j - 1)/a

Método:
  1. n_avg promedios amortiguados: j ← ½·F(j) + ½·j
  2. n_eps aplicaciones de Aitken Δ²

Sin log. Sin Newton. Sin Lambert.
"""

import math

def resolver(a, b, j0, n_avg=10, n_eps=10, tol=1e-15):
    def step(j):
        return (a + a / math.pow(b, j) - 1.0) / a

    def aitken(h):
        if len(h) < 3:
            return h[-1]
        d1 = h[-1] - h[-2]
        d2 = h[-2] - h[-3]
        if abs(d2) < 1e-18:
            return h[-1]
        lam = d1 / d2
        if abs(lam) >= 0.999:
            lam = 0.5 if lam > 0 else -0.5
        val = h[-1] + d1 * lam / (1.0 - lam)
        return val if math.isfinite(val) else h[-1]

    j = float(j0)
    evals = 0
    hist = [j]

    for _ in range(n_avg):
        jn = step(j)
        evals += 1
        if not math.isfinite(jn):
            return float('nan'), evals
        j = 0.5 * (jn + j)
        hist.append(j)
        if abs(jn - j) < tol:
            return j, evals

    for _ in range(n_eps):
        j = aitken(hist)
        if not math.isfinite(j):
            return float('nan'), evals
        hist.append(j)
        jn = step(j)
        evals += 1
        if not math.isfinite(jn):
            return float('nan'), evals
        hist.append(jn)
        j = jn
        if abs(jn - hist[-2]) < tol:
            return jn, evals

    return j, evals


if __name__ == "__main__":
    j, ev = resolver(3.0, 2.0, 1.0)
    print(f"j = {j:.16f}   evals = {ev}")
