#!/usr/bin/env python3
"""
Código de búsqueda optimizado con CSV dinámico para productos de ratios de primoriales.
Interpretación de la notación:
C = a + b = ∏_{x=p+1}^{Max} ( ∏_{n=p}^{x} (n# / p#) )
b = ∏_{x=p2+1}^{p} ( ∏_{n=p}^{x} (n# / p2#) )   [nota: límites pueden necesitar ajuste]
a = parte fuera de (p2, Max], o residual.

Uso de C previos para los próximos b (al revés / secuencial).
Cache en CSV dinámico para no recalcular.
"""

import sympy
import csv
import os
from pathlib import Path
from math import log, exp
from typing import Dict, Tuple, Optional

# Configuración
CSV_FILE = Path("/workspace/artifacts/primorial_products_cache.csv")
MAX_COMPUTE = 100  # límite seguro para evitar números enormes; ajustar
LOG_MODE = True  # usar logs para productos grandes si True

def get_primorial(n: int, cache: Dict[int, int]) -> int:
    """Primorial n# = producto de primos ≤ n. Con cache."""
    if n in cache:
        return cache[n]
    if n < 2:
        return 1
    # Calcular incrementalmente desde el mayor conocido menor
    known = [k for k in cache if k <= n]
    if known:
        start = max(known)
        prod = cache[start]
    else:
        start = 1
        prod = 1
    for p in sympy.primerange(start + 1, n + 1):
        prod *= p
    cache[n] = prod
    return prod

def ratio_primorial(n: int, base: int, prim_cache: Dict[int, int]) -> int:
    """n# / base# si n >= base, else 1."""
    if n < base:
        return 1
    return get_primorial(n, prim_cache) // get_primorial(base, prim_cache)

def inner_product(base: int, x: int, prim_cache: Dict[int, int], use_log: bool = False) -> float | int:
    """∏_{n=base}^{x} (n# / base#). Puede ser enorme."""
    if x < base:
        return 1
    if use_log:
        log_sum = 0.0
        for n in range(base, x + 1):
            r = ratio_primorial(n, base, prim_cache)
            if r > 1:
                log_sum += log(r)
        return log_sum  # devolver log para productos grandes
    else:
        prod = 1
        for n in range(base, x + 1):
            prod *= ratio_primorial(n, base, prim_cache)
        return prod

def outer_product(start_x: int, end_x: int, base: int, prim_cache: Dict[int, int], use_log: bool = False) -> float | int:
    """∏_{x=start_x}^{end_x} (inner_product(base, x))"""
    if end_x < start_x:
        return 1
    if use_log:
        total_log = 0.0
        for x in range(start_x, end_x + 1):
            inner_log = inner_product(base, x, prim_cache, use_log=True)
            total_log += inner_log
        return total_log
    else:
        prod = 1
        for x in range(start_x, end_x + 1):
            prod *= inner_product(base, x, prim_cache, use_log=False)
        return prod

def load_csv_cache() -> Dict[Tuple, dict]:
    """Cargar resultados previos del CSV dinámico."""
    cache = {}
    if CSV_FILE.exists():
        with open(CSV_FILE, "r", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                key = (int(row["p"]), int(row.get("p2", 0)), int(row["Max"]))
                cache[key] = row
    return cache

def save_to_csv(results: list):
    """Guardar/append al CSV. Crear si no existe."""
    fieldnames = ["p", "p2", "Max", "b_log", "a_log", "C_log", "b_exact", "a_exact", "C_exact", "notes"]
    file_exists = CSV_FILE.exists()
    with open(CSV_FILE, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        if not file_exists:
            writer.writeheader()
        for r in results:
            writer.writerow(r)

def compute_for_params(p: int, p2: int, Max: int, prim_cache: Dict[int, int], prev_C_log: Optional[float] = None) -> dict:
    """
    Calcular b, a, C.
    Si prev_C_log disponible, usarlo para próximos b (al revés).
    """
    use_log = True  # siempre log para seguridad; exact solo si pequeño

    # b = outer from x=p2+1 to p of inner with base p2
    b_log = outer_product(p2 + 1, p, p2, prim_cache, use_log=True) if p > p2 else 0.0

    # C = outer from x=p+1 to Max of inner with base p
    C_log = outer_product(p + 1, Max, p, prim_cache, use_log=True) if Max > p else 0.0

    # a = residual fuera de (p2, Max], o C - b si tiene sentido (en log no restable)
    # Para exact, solo si números pequeños
    a_log = C_log - b_log if C_log > b_log else 0.0  # aproximación logarítmica

    # Intentar exact solo si Max pequeño
    b_exact = a_exact = C_exact = None
    notes = "log mode"
    if Max <= 30:  # umbral seguro
        try:
            b_ex = outer_product(p2 + 1, p, p2, prim_cache, use_log=False)
            C_ex = outer_product(p + 1, Max, p, prim_cache, use_log=False)
            a_ex = C_ex - b_ex if C_ex >= b_ex else None
            b_exact = str(b_ex)
            C_exact = str(C_ex)
            a_exact = str(a_ex) if a_ex is not None else "N/A"
            notes = "exact + log"
        except Exception as e:
            notes = f"exact failed: {e}"

    # Si hay prev_C, incorporarlo (ejemplo: modular o sumar log)
    if prev_C_log is not None:
        # "lo de c que lo usen los próximos b": usar prev C en el cálculo de este b
        b_log = (b_log + prev_C_log) / 2  # ejemplo de fusión; ajustar según intención
        notes += " | used prev C"

    return {
        "p": p,
        "p2": p2,
        "Max": Max,
        "b_log": round(b_log, 6),
        "a_log": round(a_log, 6),
        "C_log": round(C_log, 6),
        "b_exact": b_exact or "",
        "a_exact": a_exact or "",
        "C_exact": C_exact or "",
        "notes": notes,
    }

def search_sequence(start_max: int = 10, end_max: int = 50, step: int = 5, use_prev_C: bool = True):
    """
    Búsqueda secuencial: para Max crecientes, calcular, y usar C previo para próximos b.
    Al revés: ir de mayor a menor o reutilizar.
    """
    prim_cache: Dict[int, int] = {}
    csv_cache = load_csv_cache()
    results_to_save = []
    prev_C_log = None

    primes = list(sympy.primerange(2, end_max + 1))

    for Max in range(start_max, end_max + 1, step):
        if Max not in primes and Max > 2:
            Max = sympy.nextprime(Max - 1)  # asegurar primo o cercano

        # Elegir p y p2 cercanos a Max (ejemplo: p ~ Max/2, p2 ~ Max/3)
        p = sympy.prevprime(Max) if Max > 2 else 2
        p2 = sympy.prevprime(p) if p > 2 else 2

        key = (p, p2, Max)
        if key in csv_cache:
            print(f"Cache hit para p={p}, p2={p2}, Max={Max}")
            prev_C_log = float(csv_cache[key].get("C_log", 0))
            continue

        res = compute_for_params(p, p2, Max, prim_cache, prev_C_log if use_prev_C else None)
        results_to_save.append(res)
        prev_C_log = res["C_log"]  # pasar a los próximos
        print(f"Computado: p={p}, p2={p2}, Max={Max}, C_log≈{res['C_log']}, notes={res['notes']}")

        # Guardar periódicamente
        if len(results_to_save) >= 5:
            save_to_csv(results_to_save)
            results_to_save = []

    if results_to_save:
        save_to_csv(results_to_save)

    print(f"\nResultados guardados/actualizados en {CSV_FILE}")
    print("Para reanudar, simplemente vuelve a ejecutar; usa el CSV dinámico.")

if __name__ == "__main__":
    print("Iniciando búsqueda con cache CSV dinámico...")
    search_sequence(start_max=10, end_max=40, step=5, use_prev_C=True)
    print("Hecho. Revisa el CSV para ver a, b, C (logs y exactos cuando posible).")
    print("Ajusta MAX_COMPUTE, step, o la lógica de fusión prev_C según tu intención exacta.")
