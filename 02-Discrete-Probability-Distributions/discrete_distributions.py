
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# Create output folder
OUTPUT_DIR = Path(__file__).resolve().parent / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

np.random.seed(42)

# ==========================================
# 1. BINOMIAL DISTRIBUTION
# ==========================================

print("\n========== BINOMIAL DISTRIBUTION ==========")

n, p = 20, 0.35
binom = stats.binom(n, p)
x = np.arange(0, n + 1)

print(f"Mean: {binom.mean():.4f}")
print(f"Variance: {binom.var():.4f}")
print(f"Second Moment: {binom.moment(2):.4f}")
print(f"Skewness: {binom.stats(moments='s'):.4f}")
print(f"P(X <= 10): {binom.cdf(10):.4f}")
print(f"P(X = 7): {binom.pmf(7):.4f}")

plt.figure(figsize=(7, 5))
plt.bar(x, binom.pmf(x), color="steelblue", edgecolor="black")
plt.axvline(binom.mean(), color="red", linestyle="--",
            label=f"Mean = {binom.mean():.1f}")
plt.title("Binomial PMF (n=20, p=0.35)")
plt.xlabel("Number of Successes (x)")
plt.ylabel("Probability")
plt.legend()
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "binomial_pmf.png", dpi=300)


# ==========================================
# 2. POISSON DISTRIBUTION
# ==========================================

print("\n========== POISSON DISTRIBUTION ==========")

poisson_lambdas = [1, 3, 5, 10]

for lam in poisson_lambdas:
    d = stats.poisson(lam)
    sim = np.random.poisson(lam, 5000)

    print(f"Lambda = {lam}")
    print(f"Theoretical Mean: {d.mean():.4f}")
    print(f"Simulation Mean: {sim.mean():.4f}")

plt.figure(figsize=(7, 5))
x_p = np.arange(0, 20)

for lam in poisson_lambdas:
    plt.plot(x_p, stats.poisson.pmf(x_p, lam),
             marker="o", label=f"λ = {lam}")

plt.title("Poisson PMF — Effect of λ")
plt.xlabel("Number of Events (x)")
plt.ylabel("Probability")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "poisson_pmf_comparison.png", dpi=300)


# ==========================================
# 3. GEOMETRIC DISTRIBUTION
# ==========================================

print("\n========== GEOMETRIC DISTRIBUTION ==========")

p_geo = 0.3
geo = stats.geom(p_geo)

print(f"Mean: {geo.mean():.4f}")
print(f"P(X = 1): {geo.pmf(1):.4f}")
print(f"P(X > 5): {1 - geo.cdf(5):.4f}")

x_g = np.arange(1, 20)

plt.figure(figsize=(7, 5))
plt.bar(x_g, geo.pmf(x_g), color="green", edgecolor="black")
plt.title("Geometric PMF (p=0.3)")
plt.xlabel("Trial Number (x)")
plt.ylabel("Probability")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "geometric_pmf.png", dpi=300)


# ==========================================
# DISPLAY ALL GRAPHS TOGETHER
# ==========================================

print("\nAll calculations completed successfully!")
print("All three graphs saved in the outputs folder.")

plt.show()
