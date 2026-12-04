#!/usr/bin/env python3
"""
Procedimiento pedido:

1. Haz C (productorio de C).
2. Calcula todos los b para ese C mientras b < C.
3. Saca a = C - b.
4. Filtra y mide calidad abc.

C = ∏_{x=p+1}^{Max} ( ∏_{n=p}^{x} (n# / p#) )
b = ∏_{x=p2+1}^{p} ( ∏_{n=p2}^{x} (n# / p2#) )

CSV dinámico + detección de q > 1.
"""

import sympy
import csv
import math
from pathlib import Path
from typing import Dict, List, Optional

CSV_FILE = Path("/workspace/artifacts/procedimiento_abc.csv")
HIGH_Q_FILE = Path("/workspace/artifacts/procedimiento_abc_high.csv")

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
    if n <= 1:
        return 1
    return math.prod(set(sympy.primefactors(n)))

def quality(a: int, b: int, c: int) -> float:
    if a <= 0 or b <= 0 or c != a + b:
        return 0.0
    rad = radical(a * b * c)
    return math.log(c) / math.log(rad) if rad > 1 else float("inf")

def inner_product(base: int, start_n: int, end_n: int, prim_cache: Dict[int, int]) -> int:
    prod = 1
    for n in range(start_n, end_n + 1):
        if n >= base:
            r = get_primorial(n, prim_cache) // get_primorial(base, prim_cache)
            if r > 1:
                prod *= r
    return prod

def compute_C(p: int, Max: int, prim_cache: Dict[int, int]) -> int:
    """C = ∏_{x=p+1}^{Max} ( ∏_{n=p}^{x} (n# / p#) )"""
    C = 1
    for x in range(p + 1, Max + 1):
        inner = inner_product(p, p, x, prim_cache)
        C *= inner
    return C

def compute_b(p2: int, p: int, prim_cache: Dict[int, int]) -> int:
    """b = ∏_{x=p2+1}^{p} ( ∏_{n=p2}^{x} (n# / p2#) )"""
    b = 1
    for x in range(p2 + 1, p + 1):
        inner = inner_product(p2, p2, x, prim_cache)
        b *= inner
    return b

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

def procedimiento(max_limit: int = 35, min_q: float = 1.0):
    prim_cache: Dict[int, int] = {}
    results = []
    high = []

    print(f"Procedimiento: haz C, luego todos los b < C, saca a")
    print(f"Max hasta {max_limit}\n")

    for Max in range(12, max_limit + 1):
        p = sympy.prevprime(Max)
        if p < 5:
            continue

        C = compute_C(p, Max, prim_cache)
        if C <= 1:
            continue

        print(f"Max={Max} p={p}  C tiene {len(str(C))} dígitos")

        # Ahora todos los p2 < p, calcular b mientras b < C
        for p2 in sympy.primerange(2, p):
            b = compute_b(p2, p, prim_cache)
            if b >= C or b <= 0:
                continue

            a = C - b
            if a <= 0 or a >= b:
                continue

            # a fuera de (p2, Max]
            if p2 < a <= Max:
                continue

            if math.gcd(a, b) != 1:
                continue

            rad = radical(a * b * C)
            q = quality(a, b, C)

            row = {
                "Max": Max, "p": p, "p2": p2,
                "a": a, "b": b, "c": C,
                "q": round(q, 6),
                "rad": rad,
                "C_digits": len(str(C)),
                "b_digits": len(str(b)),
                "notes": "ok"
            }
            results.append(row)

            if q >= min_q:
                high.append(row)
                print(f"  *** q={q:.4f} *** p2={p2} a={a} b={b}")

        if len(results) >= 10:
            append_csv(CSV_FILE, results[-10:], list(results[0].keys()))
            results = results[-10:]  # keep only recent for next append control

    # final save
    if results:
        append_csv(CSV_FILE, results, list(results[0].keys()) if results else [])
    if high:
        append_csv(HIGH_Q_FILE, high, ["Max","p","p2","a","b","c","q","rad","C_digits","b_digits","notes"])

    print(f"\nGuardado en {CSV_FILE}")
    print(f"Alta calidad (q>={min_q}): {len(high)} → {HIGH_Q_FILE}")

if __name__ == "__main__":
    procedimiento(max_limit=30, min_q=1.0)
