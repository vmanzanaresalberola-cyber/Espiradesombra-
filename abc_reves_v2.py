#!/usr/bin/env python3
"""
Búsqueda ABC de alta calidad (c >> rad(abc))
Definición exacta (al revés):

C = a + b = ∏_{x=p+1}^{Max} ( ∏_{n=p}^{x} (n# / p#) )
b = ∏_{x=p2+1}^{p} ( ∏_{n=p2}^{x} (n# / p2#) )   # interno depende de x

a = residual fuera de (p2, Max] y a < b.
CSV dinámico + reutilización de C anteriores + filtro q > 1.
"""

import sympy
import csv
import math
from pathlib import Path
from typing import Dict, Tuple, Optional, List

CSV_FILE = Path("/workspace/artifacts/abc_reves_v2_cache.csv")
HIGH_Q_FILE = Path("/workspace/artifacts/abc_reves_v2_high_quality.csv")

def get_primorial(n: int, cache: Dict[int, int]) -> int:
    if n in cache:
        return cache[n]
    if n < 2:
        return 1
    known = [k for k in cache if k <= n]
    start = max(known) if known else 1
    prod = cache.get(start, 1)
    for pr in sympy.primerange(start + 1, n + 1):
        prod *= pr
    cache[n] = prod
    return prod

def radical(n: int) -> int:
    """rad(n) = producto de los primos distintos que dividen n."""
    if n <= 1:
        return 1
    return math.prod(set(sympy.primefactors(n)))

def quality(a: int, b: int, c: int) -> float:
    if a <= 0 or b <= 0 or c != a + b:
        return 0.0
    rad = radical(a * b * c)
    return math.log(c) / math.log(rad) if rad > 1 else float("inf")

def inner_product(base: int, start_n: int, end_n: int, prim_cache: Dict[int, int]) -> int:
    """∏_{n=start_n}^{end_n} (n# / base#)."""
    prod = 1
    for n in range(start_n, end_n + 1):
        if n >= base:
            r = get_primorial(n, prim_cache) // get_primorial(base, prim_cache)
            prod *= r
    return prod

def compute_C_and_b(p: int, p2: int, Max: int, prim_cache: Dict[int, int],
                    prev_C: Optional[int] = None) -> Tuple[Optional[int], Optional[int], Optional[int], str]:
    notes = []

    # --- b ---
    # b = ∏_{x=p2+1}^{p} ( ∏_{n=p2}^{x} (n# / p2#) )
    b = 1
    for x in range(p2 + 1, p + 1):
        inner = inner_product(p2, p2, x, prim_cache)
        b *= inner

    # --- C ---
    # C = ∏_{x=p+1}^{Max} ( ∏_{n=p}^{x} (n# / p#) )
    C = 1
    for x in range(p + 1, Max + 1):
        inner = inner_product(p, p, x, prim_cache)
        C *= inner

    # Reutilizar C anterior (al revés)
    if prev_C is not None and prev_C > 1:
        notes.append(f"used_prev_C")
        # Fusión opcional: descomentar la que prefieras
        # C = C * prev_C // math.gcd(C, prev_C)

    a = None
    if C > b:
        candidate_a = C - b
        # a fuera de (p2, Max] y a < b
        if candidate_a < b and not (p2 < candidate_a <= Max):
            a = candidate_a
            notes.append("a_ok")
        else:
            notes.append(f"a_rejected a={candidate_a}")
    else:
        notes.append("C<=b")

    return a, b, C if a is not None else None, " | ".join(notes)

def append_csv(path: Path, rows: List[dict], fieldnames: List[str]):
    if not rows:
        return
    exists = path.exists()
    with open(path, "a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        if not exists:
            w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in fieldnames})

def search(max_limit: int = 32, step: int = 1, min_q: float = 1.0):
    prim_cache: Dict[int, int] = {}
    results = []
    high = []
    prev_C = None

    print(f"Búsqueda ABC (definición al revés v2) hasta Max={max_limit}")
    print(f"Filtro alta calidad: q >= {min_q}\n")

    for Max in range(10, max_limit + 1, step):
        p = sympy.prevprime(Max) if Max > 5 else 5
        p2 = sympy.prevprime(p) if p > 3 else 3

        a, b, C, notes = compute_C_and_b(p, p2, Max, prim_cache, prev_C)

        q = 0.0
        rad_val = 0
        if a and b and C and a + b == C and math.gcd(a, b) == 1:
            rad_val = radical(a * b * C)
            q = quality(a, b, C)
            if q >= min_q:
                high.append({
                    "a": a, "b": b, "c": C, "q": round(q, 6),
                    "rad": rad_val, "p": p, "p2": p2, "Max": Max,
                    "notes": notes + " HIGH"
                })
                print(f"*** q={q:.4f} *** Max={Max} a={a} b={b} c={C} rad={rad_val}")

        row = {
            "p": p, "p2": p2, "Max": Max,
            "a": a or "", "b": b or "", "c": C or "",
            "q": round(q, 6) if q else "",
            "rad": rad_val or "",
            "notes": notes,
            "used_prev": str(prev_C is not None)
        }
        results.append(row)

        if C and C > 1:
            prev_C = C

        if len(results) % 5 == 0:
            append_csv(CSV_FILE, results[-5:], list(results[0].keys()))

    if results:
        append_csv(CSV_FILE, results, list(results[0].keys()))
    if high:
        append_csv(HIGH_Q_FILE, high, ["a", "b", "c", "q", "rad", "p", "p2", "Max", "notes"])

    print(f"\nGuardado en {CSV_FILE}")
    print(f"Alta calidad ({len(high)} encontrados): {HIGH_Q_FILE}")

if __name__ == "__main__":
    search(max_limit=26, step=1, min_q=1.0)
