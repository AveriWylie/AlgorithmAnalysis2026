import time
import math
import statistics

# Each entry: (label, transform_fn)
# transform_fn maps n -> basis value; we fit t ≈ c * basis via least squares

_MODELS = [("O(1)",       lambda n: 1),
           ("O(log n)",   lambda n: math.log2(n)),
           ("O(n)",       lambda n: n),
           ("O(n log n)", lambda n: n * math.log2(n)),
           ("O(n^2)",     lambda n: n ** 2),
           ("O(n^3)",     lambda n: n ** 3)]


"""
-----------------------------------------------------------------------
Fit t ≈ c * basis(n) via OLS; return (c, R²).
c = sum(b*y) / sum(b*b).
-----------------------------------------------------------------------
"""

def _fit_r2(xs, ys, basis_fn):

    bs = [basis_fn(x) for x in xs]
    num = sum(b * y for b, y in zip(bs, ys))
    den = sum(b * b for b in bs)

    if den == 0:
        return 0.0, -float("inf")

    c = num / den
    y_mean = statistics.mean(ys)

    ss_res = sum((y - c * b) ** 2 for y, b in zip(ys, bs))
    ss_tot = sum((y - y_mean) ** 2 for y in ys)

    r2 = 1 - ss_res / ss_tot if ss_tot != 0 else 1.0

    return c, r2

"""
-----------------------------------------------------------------------
Time a single function call over `trials` repetitions.
Returns dict with mean, median, min, max (all in seconds).
-----------------------------------------------------------------------
"""
def time_function(func, *args, trials: int = 200, **kwargs) -> dict:

    times = []

    for _ in range(trials):
        t0 = time.perf_counter()
        func(*args, **kwargs)
        times.append(time.perf_counter() - t0)

    return {"mean": statistics.mean(times), "median": statistics.median(times),
            "min": min(times), "max": max(times),"trials": trials,}


"""
-----------------------------------------------------------------------
Estimate Big-O complexity of `func` by timing it at each input size.

Args:
    func:       the algorithm under test
    input_gen:  callable(n) -> args_tuple passed to func via func(*args)
    sizes:      list of input sizes, e.g. [100, 500, 1000, 5000, 10000]
    trials:     repetitions per size (median is used to suppress noise)

Returns dict with per-size timings and best-fit complexity label.
-----------------------------------------------------------------------
"""
def estimate_complexity(func, input_gen, sizes: list[int], trials: int = 50) -> dict:

    size_results = {}
    medians = []

    for n in sizes:
        args = input_gen(n)
        times = []

        for _ in range(trials):
            t0 = time.perf_counter()
            func(*args)
            times.append(time.perf_counter() - t0)

        med = statistics.median(times)
        size_results[n] = {"median_s": med, "mean_s": statistics.mean(times), "min_s": min(times), "max_s":max(times)}
        medians.append(med)

    # fit each complexity model
    fits = []

    for label, basis_fn in _MODELS:
        try:
            c, r2 = _fit_r2(sizes, medians, basis_fn)
            fits.append((label, c, r2))

        except Exception:
            pass

    fits.sort(key=lambda x: -x[2])
    best_label, best_c, best_r2 = fits[0]

    return {"per_size": size_results, "best_fit": best_label, "best_fit_r2": best_r2,
            "all_fits": fits}


def _fmt(seconds: float) -> str:

    if seconds < 1e-6:
        return f"{seconds * 1e9:.2f} ns"

    if seconds < 1e-3:
        return f"{seconds * 1e6:.2f} µs"

    if seconds < 1:
        return f"{seconds * 1e3:.2f} ms"

    return f"{seconds:.4f} s"


def print_timing(result: dict, label: str = ""):

    header = f"Timing: {label}" if label else "Timing"

    print(f"\n{'='*40}")
    print(header)
    print(f"  trials : {result['trials']}")
    print(f"  mean   : {_fmt(result['mean'])}")
    print(f"  median : {_fmt(result['median'])}")
    print(f"  min    : {_fmt(result['min'])}")
    print(f"  max    : {_fmt(result['max'])}")
    print('='*40)


def print_complexity(result: dict, label: str = ""):

    header = f"Complexity estimate: {label}" if label else "Complexity estimate"
    print(f"\n{'='*50}")
    print(header)
    print(f"{'=' * 50}")
    print(f"  {'Size':>8}  {'Median time':>12}  {'Mean time':>12}")
    print(f"  {'-'*8}  {'-'*12}  {'-'*12}")

    for n, r in result["per_size"].items():
        print(f"  {n:>8}  {_fmt(r['median_s']):>12}  {_fmt(r['mean_s']):>12}")

    print(f"\n{'-' * 50}")
    print(f"\n  All fits (sorted by R²):\n")
    for label_f, c, r2 in result["all_fits"]:
        print(f"    {label_f:<12}  R² = {r2:>7.4f}")

    print(f"\n  Best fit : {result['best_fit']}  (R² = {result['best_fit_r2']:.4f})")

    print(f"\n{'='*50}")
