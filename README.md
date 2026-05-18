# Hooke & Jeeves Direct Search Method

Python implementations of the **Hooke and Jeeves pattern search** algorithm applied to two engineering optimization problems.

> Course: Systems Engineering / Optimization  
> Tennessee State University – MS Computer & Information Systems Engineering  
> Author: Parth Pandya

---

## Overview

The **Hooke and Jeeves** method is a derivative-free, direct search optimization algorithm. It alternates between two types of moves:

- **Exploratory moves** – probe each coordinate direction (±Δ) to find a descent/ascent direction.
- **Pattern moves** – accelerate progress by extrapolating in the direction of recent improvement.

The step size Δ is halved whenever no improvement is found, and the algorithm terminates when Δ ≤ ε.

---

## Problems

### Problem 4.4 – Rosenbrock Function Minimization

**File:** `problem_4_4_rosenbrock.py`

Minimize the classic Rosenbrock (banana) function:

```
f(x1, x2) = 100·(x2 − x1²)² + (1 − x1)²
```

| Parameter | Value |
|-----------|-------|
| Starting point | (1, −1) |
| Initial step Δ₀ | 0.4 |
| Max step per direction | 0.6 |
| Acceleration factor α | 1.0 |
| Tolerance ε | 1 × 10⁻¹⁰ |
| Known global minimum | (1, 1), f = 0 |

**Result:**

```
x* ≈ [1.000000, 1.000000]
f(x*) ≈ 1.39e-15  (effectively 0)
```

---

### Problem 4.9 – Beta Manufacturing Profit Maximization

**File:** `problem_4_9_manufacturing.py`

A frustum-shaped product (half-angle θ = 56.3°) with two customer orders:

| Order | Product | Quantity | Constraint |
|-------|---------|----------|------------|
| 1 | Open-ended buckets | 100 | Lateral area S_L = 2.0615 m² |
| 2 | Solid corks | 10 | Total exterior area S_T = 4.25 m² |

Unit profit functions:

```
Pb(r1, r2) = 10  − exp(3·r1² − 0.7·r2)   [buckets]
Pc(r1, r2) = 100 − exp(2·r1² − 0.7·r2)   [corks]
```

Because r2 is eliminated via the area constraint, this reduces to a **1-D optimization in r1**.

**Result:**

```
Profit (buckets) ≈ $541.23
Profit (corks)   ≈ $529.44

Recommendation: Accept the BUCKET order first (Order 1 – higher total profit)
```

---

## Repository Structure

```
hooke-jeeves/
├── problem_4_4_rosenbrock.py      # Rosenbrock minimization (2-D H&J)
├── problem_4_9_manufacturing.py   # Beta Mfg profit maximization (1-D H&J)
└── README.md
```

---

## Requirements

- Python 3.8+
- No external dependencies (uses only the standard library `math` module)

---

## Usage

```bash
# Problem 4.4 – Rosenbrock
python problem_4_4_rosenbrock.py

# Problem 4.9 – Beta Manufacturing
python problem_4_9_manufacturing.py
```

Each script prints a full iteration trace followed by a summary of results.

---

## Algorithm Summary

```
1. Start at X_k, set step size Δ
2. Exploratory moves along each coordinate direction:
      – Try y + Δ·dj  →  Success (S) if f improves, else
      – Try y − Δ·dj  →  Success (S) if f improves, else Failure (F)
3. If any success: perform a pattern move
      X_{k+1} = y_new
      y1       = X_{k+1} + α·(X_{k+1} − X_k)
4. If no success: halve Δ  →  Δ = Δ/2
5. Stop when Δ ≤ ε
```

---

## References

- Hooke, R., & Jeeves, T. A. (1961). *Direct search solution of numerical and statistical problems.* Journal of the ACM, 8(2), 212–229.
- Rosenbrock, H. H. (1960). *An automatic method for finding the greatest or least value of a function.* The Computer Journal, 3(3), 175–184.
