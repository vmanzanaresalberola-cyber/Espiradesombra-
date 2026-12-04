// ============================================================
//  resolver — niveles de medias + ε-0.9999
//
//  Idea original (two_cross / cada dos medias otra):
//    Se acumulan puntos por encima y por debajo.
//    Cada dos de cada lado → media, y media de esas medias.
//    Eso “come” error por niveles.
//
//  Luego:
//    10 aplicaciones de Aitken con clamp 0.9999
//
//  Sin log. Sin Newton. Sin Lambert.
// ============================================================

#include <cmath>
#include <vector>
#include <utility>
#include <limits>

std::pair<double, int> resolver(double a, double b, double j0,
                                int n_levels = 10,
                                int n_eps    = 10,
                                double tol   = 1e-15)
{
    auto step = [&](double j) -> double {
        return (a + a / std::pow(b, j) - 1.0) / a;
    };

    auto aitken = [](const std::vector<double>& h, double clamp = 0.9999) -> double {
        if (h.size() < 3) return h.back();
        double d1 = h[h.size()-1] - h[h.size()-2];
        double d2 = h[h.size()-2] - h[h.size()-3];
        if (std::abs(d2) < 1e-18) return h.back();
        double lam = d1 / d2;
        if (lam >  clamp) lam =  clamp;
        if (lam < -clamp) lam = -clamp;
        double val = h.back() + d1 * lam / (1.0 - lam);
        return (std::isfinite(val) && std::abs(val) < 1e6) ? val : h.back();
    };

    double j = j0;
    int evals = 0;
    std::vector<double> hist;
    hist.push_back(j);

    std::vector<double> belows, aboves;

    // ---- Niveles de medias (cada dos → otra, comiendo error) ----
    int levels_done = 0;
    for (int it = 0; it < 200 && levels_done < n_levels; ++it) {
        double f = step(j);
        ++evals;
        if (!std::isfinite(f))
            return {std::numeric_limits<double>::quiet_NaN(), evals};

        double res = j - f;
        if (std::abs(res) < tol)
            return {j, evals};

        if (res > 0.0) aboves.push_back(j);
        else           belows.push_back(j);

        // Cada dos de cada lado → media de medias (un nivel)
        if (belows.size() >= 2 && aboves.size() >= 2) {
            double m_below = 0.5 * (belows.back() + belows[belows.size()-2]);
            double m_above = 0.5 * (aboves.back() + aboves[aboves.size()-2]);
            j = 0.5 * (m_below + m_above);          // nivel superior
            hist.push_back(j);
            belows.clear();
            aboves.clear();
            ++levels_done;
            continue;
        }
        j = f;
        hist.push_back(j);
    }

    // ---- 10 × ε-0.9999 ----
    for (int i = 0; i < n_eps; ++i) {
        j = aitken(hist, 0.9999);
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
