"""
LAB PROGRAM 4
Curve Fitting by Method of Least Squares

Fits linear, quadratic, exponential and power models, evaluates R-squared,
and completes all seven lab exercise modifications from the supplied notebook.

Requirements:
    pip install numpy matplotlib

Run:
    python curve_fitting.py
"""

import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

OUTPUT_DIR = Path(__file__).resolve().parent / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)
np.random.seed(42)


def r_squared(y, y_hat):
    """Calculate coefficient of determination (R-squared)."""
    y = np.asarray(y, dtype=float)
    y_hat = np.asarray(y_hat, dtype=float)
    ss_res = np.sum((y - y_hat) ** 2)
    ss_tot = np.sum((y - np.mean(y)) ** 2)
    if np.isclose(ss_tot, 0):
        return 1.0 if np.isclose(ss_res, 0) else 0.0
    return 1 - (ss_res / ss_tot)


def fit_linear(x, y):
    """Fit y = ax + b using the least-squares normal-equation formulas."""
    n = len(x)
    denominator = n * np.sum(x ** 2) - np.sum(x) ** 2
    if np.isclose(denominator, 0):
        raise ValueError("Linear fitting requires at least two distinct x values.")
    a = (n * np.sum(x * y) - np.sum(x) * np.sum(y)) / denominator
    b = (np.sum(y) - a * np.sum(x)) / n
    return a, b


def fit_exponential(x, y):
    """Fit y = A*e^(Bx) by linearizing ln(y) = ln(A) + Bx."""
    if np.any(y <= 0):
        raise ValueError("Exponential log-linear fitting requires positive y values.")
    coefficients = np.polyfit(x, np.log(y), 1)
    return np.exp(coefficients[1]), coefficients[0]


def fit_power(x, y):
    """Fit y = A*x^B by linearizing ln(y) = ln(A) + B ln(x)."""
    if np.any(x <= 0) or np.any(y <= 0):
        raise ValueError("Power log-linear fitting requires positive x and y values.")
    coefficients = np.polyfit(np.log(x), np.log(y), 1)
    return np.exp(coefficients[1]), coefficients[0]


def save_plot(filename):
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / filename, dpi=160, bbox_inches="tight")
    plt.close()


def heading(title):
    print("\n" + "=" * 76)
    print(title)
    print("=" * 76)


def original_experiments():
    heading("MAIN PROGRAM: FOUR CURVE-FITTING METHODS")

    # 1. Linear fitting — same data-generation rule as the supplied notebook.
    x = np.linspace(1, 10, 20)
    y = 2.5 * x + 1.8 + np.random.normal(0, 1.5, 20)
    a, b = fit_linear(x, y)
    y_linear = a * x + b
    linear_r2 = r_squared(y, y_linear)
    print("\n1. LINEAR FIT (Normal Equations)")
    print(f"Fitted equation: y = {a:.4f}x + {b:.4f}")
    print(f"R-squared: {linear_r2:.4f}")
    print("Observed x values:", np.round(x, 3))
    print("Observed y values:", np.round(y, 3))

    # 2. Quadratic fitting.
    x2 = np.linspace(-3, 3, 25)
    y2 = 1.5 * x2**2 - 2 * x2 + 3 + np.random.normal(0, 1, 25)
    c2 = np.polyfit(x2, y2, 2)
    y_quadratic = np.polyval(c2, x2)
    quadratic_r2 = r_squared(y2, y_quadratic)
    print("\n2. QUADRATIC FIT")
    print(f"Fitted equation: y = {c2[0]:.4f}x^2 + {c2[1]:.4f}x + {c2[2]:.4f}")
    print(f"R-squared: {quadratic_r2:.4f}")

    # 3. Exponential fitting.
    x3 = np.linspace(0, 3, 20)
    y3 = 2.0 * np.exp(0.8 * x3) + np.random.normal(0, 0.5, 20)
    A_exp, B_exp = fit_exponential(x3, y3)
    y_exponential = A_exp * np.exp(B_exp * x3)
    exponential_r2 = r_squared(y3, y_exponential)
    print("\n3. EXPONENTIAL FIT")
    print(f"Fitted equation: y = {A_exp:.4f} * e^({B_exp:.4f}x)")
    print(f"R-squared: {exponential_r2:.4f}")

    # 4. Power fitting.
    x4 = np.linspace(0.5, 5, 20)
    y4 = 1.5 * x4**2.3 + np.random.normal(0, 0.5, 20)
    A_power, B_power = fit_power(x4, y4)
    y_power = A_power * x4**B_power
    power_r2 = r_squared(y4, y_power)
    print("\n4. POWER FIT")
    print(f"Fitted equation: y = {A_power:.4f} * x^{B_power:.4f}")
    print(f"R-squared: {power_r2:.4f}")

    # Main 2x2 visualization.
    fig, axes = plt.subplots(2, 2, figsize=(12, 9))
    panels = [
        (axes[0, 0], x, y, a * np.linspace(x.min(), x.max(), 200)
         + b, np.linspace(x.min(), x.max(), 200), "Linear", linear_r2),
        (axes[0, 1], x2, y2, np.polyval(c2, np.linspace(x2.min(), x2.max(), 200)),
         np.linspace(x2.min(), x2.max(), 200), "Quadratic", quadratic_r2),
        (axes[1, 0], x3, y3, A_exp * np.exp(B_exp * np.linspace(x3.min(), x3.max(), 200)),
         np.linspace(x3.min(), x3.max(), 200), "Exponential", exponential_r2),
        (axes[1, 1], x4, y4, A_power * np.linspace(x4.min(), x4.max(), 200)**B_power,
         np.linspace(x4.min(), x4.max(), 200), "Power", power_r2),
    ]
    for ax, xx, yy, fitted, curve_x, name, score in panels:
        ax.scatter(xx, yy, color="royalblue", label="Observed data")
        ax.plot(curve_x, fitted, color="crimson", linewidth=2, label="Fitted curve")
        ax.set_title(f"{name} Fit (R² = {score:.4f})")
        ax.set_xlabel("x")
        ax.set_ylabel("y")
        ax.grid(alpha=0.25)
        ax.legend()
    fig.suptitle("Curve Fitting by Method of Least Squares", fontsize=15)
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "main_four_curve_fits.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    return {
        "linear": (x, y, a, b, linear_r2),
        "quadratic": (x2, y2, c2, quadratic_r2),
        "exponential": (x3, y3, A_exp, B_exp, exponential_r2),
        "power": (x4, y4, A_power, B_power, power_r2),
    }


def exercise_1_and_2():
    heading("EXERCISE 1 AND 2: EFFECT OF LINEAR NOISE")
    x = np.linspace(1, 10, 20)
    rng = np.random.default_rng(2026)
    noise_values = [5, 1.5, 0]
    results = []
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))
    for ax, noise in zip(axes, noise_values):
        # Same underlying linear relationship; only noise level changes.
        y = 2.5 * x + 1.8 + rng.normal(0, noise, len(x))
        a, b = fit_linear(x, y)
        y_hat = a * x + b
        score = r_squared(y, y_hat)
        results.append((noise, a, b, score))
        ax.scatter(x, y, label="Data")
        ax.plot(x, y_hat, color="crimson", label="Fitted line")
        ax.set_title(f"Noise = {noise}\nR² = {score:.4f}")
        ax.set_xlabel("x")
        ax.set_ylabel("y")
        ax.grid(alpha=0.25)
        ax.legend()
        print(f"Noise SD = {noise:>3}: y = {a:.4f}x + {b:.4f}, R² = {score:.4f}")
    fig.suptitle("Exercises 1 and 2: Linear Fit at Different Noise Levels")
    save_plot("exercise_1_2_linear_noise.png")
    print("Observation: higher noise produces more scatter and generally lowers R-squared.")
    print("With zero noise, the generated points lie exactly on a straight line (R² = 1).")
    return results


def exercise_3_and_4():
    heading("EXERCISE 3 AND 4: POLYNOMIAL DEGREE, UNDERFITTING AND OVERFITTING")
    rng = np.random.default_rng(303)
    x = np.linspace(-3, 3, 35)
    y = 1.5 * x**2 - 2 * x + 3 + rng.normal(0, 1, len(x))
    degrees = [1, 2, 15]
    x_curve = np.linspace(x.min(), x.max(), 400)
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.7))
    results = {}
    for ax, degree in zip(axes, degrees):
        coeffs = np.polyfit(x, y, degree)
        fitted = np.polyval(coeffs, x)
        score = r_squared(y, fitted)
        results[degree] = score
        ax.scatter(x, y, s=24, label="Observed data")
        ax.plot(x_curve, np.polyval(coeffs, x_curve), color="crimson",
                label=f"Degree {degree}")
        ax.set_title(f"Degree {degree}\nTraining R² = {score:.4f}")
        ax.set_xlabel("x")
        ax.set_ylabel("y")
        ax.grid(alpha=0.25)
        ax.legend()
        print(f"Polynomial degree {degree}: training R² = {score:.4f}")
    fig.suptitle("Exercises 3 and 4: Comparing Polynomial Degrees")
    save_plot("exercise_3_4_polynomial_degree.png")
    print("Degree 1: underfits the quadratic-shaped data.")
    print("Degree 2: represents the underlying quadratic relationship.")
    print("Degree 15: can fit noise and oscillate strongly; this is a warning sign of overfitting.")
    return results


def exercise_5():
    heading("EXERCISE 5: EXPONENTIAL GROWTH VERSUS DECAY")
    x = np.linspace(0, 3, 30)
    A, growth_rate = 2.0, 0.8
    y_growth = A * np.exp(growth_rate * x)
    y_decay = A * np.exp(-growth_rate * x)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(x, y_growth, linewidth=2, label=r"Growth: $y=2e^{0.8x}$")
    ax.plot(x, y_decay, linewidth=2, label=r"Decay: $y=2e^{-0.8x}$")
    ax.set_title("Exercise 5: Changing Exponential Coefficient from 0.8 to -0.8")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.grid(alpha=0.25)
    ax.legend()
    save_plot("exercise_5_exponential_growth_decay.png")
    print("Growth model: y = 2.0000 * e^(0.8000x)")
    print("Decay model:  y = 2.0000 * e^(-0.8000x)")
    print(f"At x = 3, growth value = {y_growth[-1]:.4f}")
    print(f"At x = 3, decay value = {y_decay[-1]:.4f}")
    print("Observation: a positive exponent coefficient produces growth; a negative one produces decay.")


def exercise_6():
    heading("EXERCISE 6: CHANGE POWER EXPONENT FROM 2.3 TO 1")
    x = np.linspace(0.5, 5, 100)
    A = 1.5
    y_original = A * x**2.3
    y_linear = A * x**1
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(x, y_original, linewidth=2, label=r"Power curve: $y=1.5x^{2.3}$")
    ax.plot(x, y_linear, linewidth=2, label=r"Exponent 1: $y=1.5x$")
    ax.set_title("Exercise 6: Effect of the Power Exponent")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.grid(alpha=0.25)
    ax.legend()
    save_plot("exercise_6_power_exponent.png")
    print("Original power model: y = 1.5 * x^2.3")
    print("Modified power model: y = 1.5 * x^1 = 1.5x")
    print("Observation: when the exponent is 1, the power model becomes a straight-line relationship.")


def exercise_7():
    heading("EXERCISE 7: TRAINING AND TESTING DATASETS")
    rng = np.random.default_rng(707)
    x = np.linspace(-3, 3, 80)
    y = 1.2 * x**2 - 0.7 * x + 2 + rng.normal(0, 1.2, len(x))

    # Reproducible shuffled 70/30 split.
    indices = rng.permutation(len(x))
    split = int(0.7 * len(x))
    train_idx, test_idx = indices[:split], indices[split:]
    x_train, y_train = x[train_idx], y[train_idx]
    x_test, y_test = x[test_idx], y[test_idx]

    # Fit degree-2 model using training data only.
    coefficients = np.polyfit(x_train, y_train, 2)
    train_prediction = np.polyval(coefficients, x_train)
    test_prediction = np.polyval(coefficients, x_test)
    train_score = r_squared(y_train, train_prediction)
    test_score = r_squared(y_test, test_prediction)

    print(f"Total observations: {len(x)}")
    print(f"Training observations: {len(x_train)} (70%)")
    print(f"Testing observations: {len(x_test)} (30%)")
    print(f"Fitted training equation: y = {coefficients[0]:.4f}x² + "
          f"{coefficients[1]:.4f}x + {coefficients[2]:.4f}")
    print(f"Training R-squared: {train_score:.4f}")
    print(f"Testing R-squared:  {test_score:.4f}")
    print("Interpretation: training R-squared measures fit on seen data; testing R-squared")
    print("measures performance on unseen data and helps evaluate generalization.")

    x_curve = np.linspace(x.min(), x.max(), 300)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.scatter(x_train, y_train, alpha=0.75, label="Training data")
    ax.scatter(x_test, y_test, alpha=0.75, marker="s", label="Testing data")
    ax.plot(x_curve, np.polyval(coefficients, x_curve), color="crimson",
            linewidth=2, label="Model fitted on training data")
    ax.set_title(f"Exercise 7: Train/Test Evaluation\nTrain R²={train_score:.3f}, Test R²={test_score:.3f}")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.grid(alpha=0.25)
    ax.legend()
    save_plot("exercise_7_train_test.png")
    return train_score, test_score


def r_squared_visual_guide():
    """Create a simple visual guide for strong, weak and mean-like predictions."""
    rng = np.random.default_rng(808)
    x = np.arange(1, 11)
    trend = 1.5 * x + 2
    datasets = [
        trend + rng.normal(0, 1, len(x)),
        trend + rng.normal(0, 5, len(x)),
        np.full_like(x, np.mean(trend), dtype=float),
    ]
    titles = ["High R²: good fit", "Lower R²: weak fit", "R² near 0: mean-like prediction"]
    fig, axes = plt.subplots(1, 3, figsize=(14, 4))
    for ax, y, title in zip(axes, datasets, titles):
        a, b = fit_linear(x, y)
        y_hat = a * x + b
        score = r_squared(y, y_hat)
        ax.scatter(x, y, color="royalblue")
        ax.plot(x, y_hat, color="crimson", linewidth=2)
        ax.set_title(f"{title}\nR² = {score:.3f}")
        ax.set_xlabel("x")
        ax.set_ylabel("y")
        ax.grid(alpha=0.2)
    fig.suptitle("Understanding R-squared (R²) Visually")
    save_plot("r_squared_visual_guide.png")
    print("\nR-squared visual guide saved. R² closer to 1 indicates a stronger fit;")
    print("R² around 0 indicates performance similar to predicting the mean (for this context).")


def main():
    original_experiments()
    exercise_1_and_2()
    exercise_3_and_4()
    exercise_5()
    exercise_6()
    exercise_7()
    r_squared_visual_guide()
    heading("PROGRAM COMPLETED")
    print(f"All plots have been saved in: {OUTPUT_DIR}")
    print("Open the outputs folder to view the generated visualizations.")


if __name__ == "__main__":
    main()
