"""
Problem 4.9 – Beta Manufacturing Profit Maximization (Hooke & Jeeves)
======================================================================
A frustum with half-angle θ = 56.3°.

Order 1 : 100 open-ended buckets  – lateral area  S_L = 2.0615 m²
Order 2 : 10  solid corks          – total ext area S_T = 4.25   m²

Unit profit:
    Pb(r1, r2) = 10  – exp(3*r1² – 0.7*r2)   [buckets]
    Pc(r1, r2) = 100 – exp(2*r1² – 0.7*r2)   [corks]

Objective : maximize total profit for each order.
Method    : Hooke & Jeeves (1-D, r2 eliminated via area constraint).
"""

import math


# ── Geometry helpers ──────────────────────────────────────────────────────────

THETA = math.radians(56.3)
TAN_T = math.tan(THETA)          # ≈ 1.5
SEC_T = 1.0 / math.cos(THETA)   # ≈ 1.802775
K     = math.pi * SEC_T         # ≈ 5.662958   (K = π·sec θ)


def frustum_geometry(r1, r2):
    """Return (h, s, V) for a frustum given r1 < r2 and fixed θ."""
    h = TAN_T * (r2 - r1)
    s = SEC_T * (r2 - r1)
    V = (math.pi * h / 3.0) * (r1 ** 2 + r1 * r2 + r2 ** 2)
    return h, s, V


# ── Per-item profit functions (1-D in r1) ─────────────────────────────────────

S_L = 2.0615      # m²  lateral area for bucket
S_T = 4.25        # m²  total exterior area for cork
CB  = S_L / K     # r2² – r1² = CB  (bucket constraint)


def profit_bucket(r1):
    """Per-item profit for one bucket (lateral-area constraint)."""
    if r1 <= 0:
        return -math.inf
    r2_sq = r1 ** 2 + CB
    if r2_sq <= 0:
        return -math.inf
    r2 = math.sqrt(r2_sq)
    if r2 <= r1:
        return -math.inf
    _, _, V = frustum_geometry(r1, r2)
    P = 10.0 - math.exp(3.0 * r1 ** 2 - 0.7 * r2)
    return P * V


def profit_cork(r1):
    """Per-item profit for one cork (total-area constraint)."""
    if r1 <= 0:
        return -math.inf
    num = S_T - (math.pi - K) * r1 ** 2
    if num <= 0:
        return -math.inf
    r2 = math.sqrt(num / (math.pi + K))
    if r2 <= r1:
        return -math.inf
    _, _, V = frustum_geometry(r1, r2)
    P = 100.0 - math.exp(2.0 * r1 ** 2 - 0.7 * r2)
    return P * V


# ── 1-D Hooke & Jeeves maximizer ─────────────────────────────────────────────

def hj_1d_maximize(fun, x0, delta0, eps, alpha=1.0, max_iter=50_000):
    """
    1-D Hooke & Jeeves to MAXIMIZE fun(x),  x > 0.

    Returns
    -------
    x      : float – approximate maximizer
    fx     : float – objective value at x
    iters  : int   – iterations performed
    fevals : int   – function evaluations
    """
    x  = float(x0)
    fx = fun(x)
    fevals = 1
    delta  = float(delta0)
    iters  = 0

    while delta > eps and iters < max_iter:
        iters   += 1
        x_base   = x
        improved = False

        # Try +delta
        xr = x + delta
        fr = fun(xr); fevals += 1
        if fr > fx:
            x, fx = xr, fr
            improved = True
        else:
            # Try –delta
            xl = x - delta
            fl = fun(xl) if xl > 0 else -math.inf
            if xl > 0:
                fevals += 1
            if fl > fx:
                x, fx = xl, fl
                improved = True

        if improved:
            # Pattern step
            xp = x + alpha * (x - x_base)
            if xp > 0:
                fp = fun(xp); fevals += 1
                if fp > fx:
                    x, fx = xp, fp
        else:
            delta /= 2.0

    return x, fx, iters, fevals


# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    r1_0   = 0.20
    delta0 = 0.10
    eps    = 1e-6
    alpha  = 1.0

    print(f"\n=== Problem 4.9 – Beta Manufacturing (Hooke & Jeeves) ===")
    print(f"θ = 56.3°  |  tan θ = {TAN_T:.6f}  |  sec θ = {SEC_T:.6f}  |  K = {K:.6f}\n")

    # ── Bucket ──
    r1b, pib, itb, feb = hj_1d_maximize(profit_bucket, r1_0, delta0, eps, alpha)
    r2b  = math.sqrt(r1b ** 2 + CB)
    hb, sb, Vb = frustum_geometry(r1b, r2b)
    Pb   = 10.0 - math.exp(3.0 * r1b ** 2 - 0.7 * r2b)
    total_bucket = 100 * pib

    # ── Cork ──
    r1c, pic, itc, fec = hj_1d_maximize(profit_cork, r1_0, delta0, eps, alpha)
    r2c  = math.sqrt((S_T - (math.pi - K) * r1c ** 2) / (math.pi + K))
    hc, sc, Vc = frustum_geometry(r1c, r2c)
    Pc   = 100.0 - math.exp(2.0 * r1c ** 2 - 0.7 * r2c)
    total_cork = 10 * pic

    # ── Boundary sanity check (r1 → 0+) ──
    r1tiny = 1e-12
    r2b0   = math.sqrt(r1tiny ** 2 + CB)
    _, _, Vb0 = frustum_geometry(r1tiny, r2b0)
    Pb0  = 10.0 - math.exp(3 * r1tiny ** 2 - 0.7 * r2b0)
    TB0  = 100 * Pb0 * Vb0

    r2c0 = math.sqrt((S_T - (math.pi - K) * r1tiny ** 2) / (math.pi + K))
    _, _, Vc0 = frustum_geometry(r1tiny, r2c0)
    Pc0  = 100.0 - math.exp(2 * r1tiny ** 2 - 0.7 * r2c0)
    TC0  = 10 * Pc0 * Vc0

    # ── Print results ──
    hdr = (f"{'Order':<8} {'r1 [m]':<10} {'r2 [m]':<10} {'h [m]':<10} "
           f"{'s [m]':<10} {'V [m³]':<12} {'P [$/m³]':<14} "
           f"{'Per-item [$]':<14} {'Total [$]':<14}")
    print(hdr)
    print("-" * len(hdr))

    def row(name, r1, r2, h, s, V, P, per, tot):
        print(f"{name:<8} {r1:<10.6f} {r2:<10.6f} {h:<10.6f} {s:<10.6f} "
              f"{V:<12.6f} {P:<14.6f} {per:<14.6f} {tot:<14.4f}")

    row("Bucket", r1b, r2b, hb, sb, Vb, Pb, pib, total_bucket)
    row("Cork",   r1c, r2c, hc, sc, Vc, Pc, pic, total_cork)

    print(f"\n[Boundary r1→0+]  Bucket ≈ ${TB0:.4f}  |  Cork ≈ ${TC0:.4f}")

    print(f"\nH–J iterations  – Bucket: {itb:,}  |  Cork: {itc:,}")
    print(f"Function evals  – Bucket: {feb:,}  |  Cork: {fec:,}")

    print("\n=== CONCLUSION ===")
    print(f"  Profit (buckets) ≈ ${total_bucket:.2f}")
    print(f"  Profit (corks)   ≈ ${total_cork:.2f}")

    if total_cork > total_bucket:
        print("\n  ✔  Accept the CORK order first (Order 2 – higher total profit).")
    elif total_bucket > total_cork:
        print("\n  ✔  Accept the BUCKET order first (Order 1 – higher total profit).")
    else:
        print("\n  Both orders yield equal total profit.")


if __name__ == "__main__":
    main()
