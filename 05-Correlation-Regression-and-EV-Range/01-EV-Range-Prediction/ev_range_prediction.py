import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

OUT = Path(__file__).parent / "outputs"
OUT.mkdir(exist_ok=True)

# Dataset from the Lab Program 5 exercise sheet
charge = np.array([10, 20, 30, 40, 50, 60, 70, 80, 90, 100], dtype=float)
driving_range = np.array([28, 62, 87, 123, 148, 182, 208, 245, 268, 302], dtype=float)

# 1. Pearson correlation coefficient
pearson = np.corrcoef(charge, driving_range)[0, 1]

# 2. Spearman rank correlation (all observations have distinct ranks)
rank_x = np.argsort(np.argsort(charge)) + 1
rank_y = np.argsort(np.argsort(driving_range)) + 1
d = rank_x - rank_y
n = len(charge)
spearman = 1 - (6 * np.sum(d**2)) / (n * (n**2 - 1))

# 4–5. Simple linear regression: y = slope*x + intercept
slope, intercept = np.polyfit(charge, driving_range, 1)
predicted = slope * charge + intercept

# 6. Prediction for 75% battery charge
charge_new = 75
range_75 = slope * charge_new + intercept

# 8. Model evaluation
mse = np.mean((driving_range - predicted) ** 2)
ss_res = np.sum((driving_range - predicted) ** 2)
ss_tot = np.sum((driving_range - np.mean(driving_range)) ** 2)
r2 = 1 - ss_res / ss_tot

print("LAB PROGRAM 5: EV RANGE PREDICTION USING LINEAR REGRESSION")
print("-" * 62)
print("1. Pearson correlation coefficient:", f"{pearson:.6f}")
print("2. Spearman rank correlation coefficient:", f"{spearman:.6f}")
print("3. Interpretation: Battery charge and driving range have a very strong positive relationship.")
print("4. Model: Simple Linear Regression")
print("5. Regression equation: Range = {:.4f} * Charge + {:.4f}".format(slope, intercept))
print("6. Predicted driving range at 75% charge: {:.2f} km".format(range_75))
print("8. Mean Squared Error (MSE): {:.4f}".format(mse))
print("   R-squared (R^2): {:.6f}".format(r2))
print("\nObserved data and fitted values:")
for x, y, yh in zip(charge, driving_range, predicted):
    print(f"Charge={x:5.1f}% | Actual={y:6.1f} km | Predicted={yh:8.2f} km")

# 7. Plot actual observations and regression line
x_line = np.linspace(0, 105, 200)
y_line = slope * x_line + intercept
plt.figure(figsize=(8, 5))
plt.scatter(charge, driving_range, label="Actual observations", s=60)
plt.plot(x_line, y_line, label="Linear regression line")
plt.scatter([charge_new], [range_75], marker="X", s=110, label="Prediction at 75%")
plt.xlabel("Battery charge (%)")
plt.ylabel("Driving range (km)")
plt.title("EV Driving Range Prediction using Linear Regression")
plt.grid(alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(OUT / "ev_range_regression.png", dpi=160)
plt.close()

# Residual plot for model diagnostics
residuals = driving_range - predicted
plt.figure(figsize=(8, 4.5))
plt.scatter(charge, residuals, s=60)
plt.axhline(0, linestyle="--")
plt.xlabel("Battery charge (%)")
plt.ylabel("Residual (actual - predicted) km")
plt.title("Residual Plot for EV Range Regression")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig(OUT / "ev_range_residuals.png", dpi=160)
plt.close()
print("\nGraphs saved in outputs/")
