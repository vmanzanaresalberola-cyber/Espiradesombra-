// ============================================================
//  RESOLVER COMPLETO
//
//  - Salto exponencial: factor = 2 - 2·(a^d3-a^d2)/(a^d3-a^d1)
//                       f = |f|^|factor|
//  - Uno de cada lado → promedio
//  - Cuando hay dos promedios → ε-0.999 sobre los promedios
//  - Rellamada / salto desde el resultado para promediar antes
//  - Pulido final
//
//  Sin log. Sin Newton. Sin Lambert.
// ============================================================

#include <cmath>
#include <vector>
#include <utility>
#include <limits>
#include <functional>

std::pair<double, int> resolver(double a, double b, double j0,
                                int    max_rec = 6,
                                double tol     = 1e-14)
{
    auto step = [&](double j) -> double {
        return (a + a / std::pow(b, j) - 1.0) / a;
    };

    auto epsilon_999 = [](const std::vector<double>& h) -> double {
        if (h.size() < 3)
            return 0.5 * (h.back() + h[h.size()-2]);
        double d1 = h[h.size()-1] - h[h.size()-2];
        double d2 = h[h.size()-2] - h[h.size()-3];
        if (std::abs(d2) < 1e-18) return h.back();
        double lam = d1 / d2;
        const double clamp = 0.999;
        if (lam >  clamp) lam =  clamp;
        if (lam < -clamp) lam = -clamp;
        double val = h.back() + d1 * lam / (1.0 - lam);
        return (std::isfinite(val) && std::abs(val) < 1e5) ? val : h.back();
    };

    int total_evals = 0;

    std::function<double(double, int, std::vector<double>&)> run =
        [&](double j_start, int depth, std::vector<double>& avgs) -> double {

            if (depth > max_rec) return j_start;

            double j = j_start;
            double last_below = std::numeric_limits<double>::quiet_NaN();
            double last_above = std::numeric_limits<double>::quiet_NaN();
            double d1 = 0.0, d2 = 0.0, d3 = 0.0;

            for (int it = 0; it < 30; ++it) {
                double ja = j;
                double f  = step(j);
                ++total_evals;
                if (!std::isfinite(f))
                    return std::numeric_limits<double>::quiet_NaN();

                // diferencias
                d3 = d2; d2 = d1; d1 = f - ja;

                // -------- salto exponencial --------
                if (std::abs(d3) > 1e-15 && std::abs(d1) > 1e-15) {
                    double top = std::pow(a, d3) - std::pow(a, d2);
                    double bot = std::pow(a, d3) - std::pow(a, d1);
                    if (std::abs(bot) > 1e-12) {
                        double factor = 2.0 - 2.0 * top / bot;
                        if (factor >= 0.0 && factor <= 2.0) {
                            double nf = std::pow(std::abs(f), std::abs(factor));
                            if (std::isfinite(nf)) f = nf;
                        }
                    }
                }

                double res = ja - f;          // signo respecto al punto fijo
                if (std::abs(res) < tol) return f;

                if (res > 0.0) last_above = ja;
                else           last_below = ja;

                // -------- uno de cada lado → promedio --------
                if (std::isfinite(last_below) && std::isfinite(last_above)) {
                    double avg = 0.5 * (last_below + last_above);
                    avgs.push_back(avg);

                    double next = avg;
                    // cuando hay dos o más promedios → ε-0.999
                    if (avgs.size() >= 2)
                        next = epsilon_999(avgs);

                    avgs.push_back(next);

                    // rellamada / salto
                    return run(next, depth + 1, avgs);
                }

                j = f;
            }
            return j;
        };

    std::vector<double> avgs;
    double result = run(j0, 0, avgs);

    // -------- pulido final --------
    if (std::isfinite(result)) {
        for (int p = 0; p < 4; ++p) {
            double jn = step(result);
            ++total_evals;
            if (std::abs(jn - result) < tol)
                return {jn, total_evals};
            result = jn;
        }
    }
    return {result, total_evals};
}
