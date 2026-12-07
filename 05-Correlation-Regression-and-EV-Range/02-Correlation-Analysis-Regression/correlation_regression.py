import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

OUT = Path(__file__).parent / "outputs"
OUT.mkdir(exist_ok=True)

# Dataset copied from the uploaded Lab_Pgm_5.ipynb
x = np.array([2, 3, 5, 6, 7, 8, 9, 10, 11, 12], dtype=float)
y = np.array([45, 50, 60, 65, 70, 75, 78, 82, 88, 92], dtype=float)

# Pearson correlation: manual calculation
x_bar, y_bar = np.mean(x), np.mean(y)
num = np.sum((x - x_bar) * (y - y_bar))
den_x = np.sqrt(np.sum((x - x_bar) ** 2))
den_y = np.sqrt(np.sum((y - y_bar) ** 2))
r = num / (den_x * den_y)

# Pearson verification using SciPy
try:
    from scipy import stats
    r_scipy, p_value = stats.pearsonr(x, y)
except ImportError:
    r_scipy, p_value = float("nan"), float("nan")

# Regression coefficients and equations
b_yx = r * (den_y / den_x)
b_xy = r * (den_x / den_y)
c_yx = y_bar - b_yx * x_bar
c_xy = x_bar - b_xy * y_bar

# Prediction from the Y on X regression line
x_pred = 7.5
y_pred = b_yx * x_pred + c_yx

# Spearman rank correlation: manual calculation
judge_A = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], dtype=float)
judge_B = np.array([3, 4, 2, 1, 5, 8, 7, 6, 9, 10], dtype=float)
d = judge_A - judge_B
n_r = len(judge_A)
rho = 1 - 6 * np.sum(d ** 2) / (n_r * (n_r ** 2 - 1))

try:
    rho_scipy, spearman_p = stats.spearmanr(judge_A, judge_B)
except (NameError, AttributeError):
    rho_scipy, spearman_p = float("nan"), float("nan")

# Model fit measures for the Y on X regression line
y_fit = b_yx * x + c_yx
residuals = y - y_fit
mse = np.mean(residuals ** 2)
r_squared = 1 - np.sum(residuals ** 2) / np.sum((y - y_bar) ** 2)

print("LAB PROGRAM 5: CORRELATION ANALYSIS & LINES OF REGRESSION")
print("-" * 64)
print(f"Pearson r (manual) = {r:.6f}")
if np.isfinite(r_scipy):
    print(f"Pearson r (SciPy)  = {r_scipy:.6f}, p={p_value:.6f}")
print(f"Y on X slope       = {b_yx:.4f}")
print(f"X on Y slope       = {b_xy:.4f}")
print(f"r^2                = {b_yx * b_xy:.4f} (Pearson r squared = {r**2:.4f})")
print(f"Line Y on X        = y = {b_yx:.4f}x + {c_yx:.4f}")
print(f"Line X on Y        = x = {b_xy:.4f}y + {c_xy:.4f}")
print(f"Predicted marks for {x_pred} study hours = {y_pred:.2f}")
print(f"Spearman rho (manual) = {rho:.6f}")
if np.isfinite(rho_scipy):
    print(f"Spearman rho (SciPy)  = {rho_scipy:.6f}")
print(f"Training-data MSE = {mse:.4f}")
print(f"R-squared = {r_squared:.6f}")
print("\nInterpretation: The study-hours and exam-marks data show a strong positive linear association.")
print("The two regression lines intersect at the mean point ({:.2f}, {:.2f}).".format(x_bar, y_bar))

# Three-panel visualization following the source notebook
fig, axes = plt.subplots(1, 3, figsize=(15, 5))
xf = np.linspace(x.min() - 0.5, x.max() + 0.5, 200)
yf = np.linspace(y.min() - 2, y.max() + 2, 200)
axes[0].scatter(x, y, s=60, label="Observed data")
axes[0].plot(xf, b_yx * xf + c_yx, label="Y on X regression")
axes[0].plot(b_xy * yf + c_xy, yf, label="X on Y regression")
axes[0].plot(x_bar, y_bar, "k*", ms=13, label="Mean point")
axes[0].set_title(f"Regression Lines (r={r:.3f})")
axes[0].set_xlabel("Study hours")
axes[0].set_ylabel("Exam marks")
axes[0].legend(fontsize=7)

axes[1].scatter(y_fit, residuals, s=55)
axes[1].axhline(0, linestyle="--")
axes[1].set_xlabel("Fitted marks")
axes[1].set_ylabel("Residuals")
axes[1].set_title("Residual Plot")

axes[2].scatter(judge_A, judge_B, s=60)
axes[2].plot([1, 10], [1, 10], "r--", label="Perfect rank agreement")
axes[2].set_xlabel("Judge A rank")
axes[2].set_ylabel("Judge B rank")
axes[2].set_title(f"Spearman Rank Plot (rho={rho:.3f})")
axes[2].legend(fontsize=7)
plt.tight_layout()
plt.savefig(OUT / "correlation_regression_visualizations.png", dpi=160)
plt.close()
print("\nGraph saved in outputs/")
