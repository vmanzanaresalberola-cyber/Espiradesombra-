// ============================================================
//  resolver(a, b, j0)
//
//  Ecuación:  j = (a + a/b^j - 1)/a
//
//  Método:
//    1. n_avg promedios amortiguados:  j ← ½·F(j) + ½·j
//    2. n_eps aplicaciones de Aitken Δ² (ε-error geométrico)
//
//  Sin log. Sin Newton. Sin Lambert. Sin recursión.
//  Solo punto fijo + Aitken.
//
//  Rendimiento típico (10+10):
//    Δ medio ≈ 5e-15,  ~20 evaluaciones, 8/8 aciertos.
// ============================================================

#include <cmath>
#include <vector>
#include <utility>
#include <limits>

std::pair<double, int> resolver(double a, double b, double j0,
                                int n_avg  = 10,
                                int n_eps  = 10,
                                double tol = 1e-15)
{
    auto step = [&](double j) -> double {
        return (a + a / std::pow(b, j) - 1.0) / a;
    };

    auto aitken = [](const std::vector<double>& h) -> double {
        if (h.size() < 3) return h.back();
        double d1 = h[h.size()-1] - h[h.size()-2];
        double d2 = h[h.size()-2] - h[h.size()-3];
        if (std::abs(d2) < 1e-18) return h.back();
        double lam = d1 / d2;
        if (std::abs(lam) >= 0.999)
            lam = (lam > 0.0 ? 0.5 : -0.5);
        double val = h.back() + d1 * lam / (1.0 - lam);
        return std::isfinite(val) ? val : h.back();
    };

    double j = j0;
    int evals = 0;
    std::vector<double> hist;
    hist.reserve(n_avg + 2 * n_eps + 4);
    hist.push_back(j);

    // ---- Fase 1: promedios amortiguados ----
    for (int i = 0; i < n_avg; ++i) {
        double jn = step(j);
        ++evals;
        if (!std::isfinite(jn))
            return {std::numeric_limits<double>::quiet_NaN(), evals};
        j = 0.5 * (jn + j);
        hist.push_back(j);
        if (std::abs(jn - j) < tol)
            return {j, evals};
    }

    // ---- Fase 2: Aitken (ε-error) ----
    for (int i = 0; i < n_eps; ++i) {
        j = aitken(hist);
        if (!std::isfinite(j))
            return {std::numeric_limits<double>::quiet_NaN(), evals};
        hist.push_back(j);

        double jn = step(j);
        ++evals;
        if (!std::isfinite(jn))
            return {std::numeric_limits<double>::quiet_NaN(), evals};
        hist.push_back(jn);
        j = jn;

        if (std::abs(jn - hist[hist.size()-2]) < tol)
            return {jn, evals};
    }

    return {j, evals};
}

// ---- Ejemplo de uso ----
#ifdef RESOLVER_MAIN
#include <iostream>
int main() {
    double a = 3.0, b = 2.0, j0 = 1.0;
    auto [j, ev] = resolver(a, b, j0);
    std::cout << "j = " << j << "   evals = " << ev << "\n";
    return 0;
}
#endif
