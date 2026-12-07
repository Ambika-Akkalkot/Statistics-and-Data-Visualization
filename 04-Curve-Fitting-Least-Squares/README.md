# Program 4 — Curve Fitting by Method of Least Squares

## Aim

To fit linear, quadratic, exponential and power curves to datasets using the **Principle of Least Squares**, calculate the coefficient of determination (**R²**) and study how changes in data and model settings affect curve fitting.

## Tools and libraries

- Python 3
- NumPy — numerical calculations and polynomial fitting
- Matplotlib — graphs and visualizations

No additional framework is required.

## Folder structure

```text
04-Curve-Fitting-Least-Squares/
│
├── curve_fitting.py
├── README.md
└── outputs/
    ├── main_four_curve_fits.png
    ├── exercise_1_2_linear_noise.png
    ├── exercise_3_4_polynomial_degree.png
    ├── exercise_5_exponential_growth_decay.png
    ├── exercise_6_power_exponent.png
    ├── exercise_7_train_test.png
    └── r_squared_visual_guide.png
```

## How to run

1. Open this folder in VS Code.
2. Open the terminal.
3. Install the required libraries if they are not already installed:

   ```bash
   pip install numpy matplotlib
   ```

4. Run the program:

   ```bash
   python curve_fitting.py
   ```

The terminal displays the fitted equations, R² values, experiment observations and training/testing scores. All graphs are saved automatically in the `outputs` folder.

## Mathematical methods

### 1. Linear curve

The model is:

\[
y = ax+b
\]

The least-squares estimates are:

\[
a = \frac{n\sum xy-(\sum x)(\sum y)}
{n\sum x^2-(\sum x)^2}
\]

\[
b = \frac{\sum y-a\sum x}{n}
\]

### 2. Quadratic curve

The model is:

\[
y=ax^2+bx+c
\]

The coefficients are estimated using polynomial least squares (`numpy.polyfit`).

### 3. Exponential curve

The model is:

\[
y=Ae^{Bx}
\]

Taking natural logarithms:

\[
\ln y = \ln A + Bx
\]

A straight-line fit is applied to `x` and `ln(y)`.

### 4. Power curve

The model is:

\[
y=Ax^B
\]

Taking natural logarithms:

\[
\ln y=\ln A+B\ln x
\]

A straight-line fit is applied to `ln(x)` and `ln(y)`.

**Note:** Log-linear exponential and power fitting require positive values for the variables being logged.

## Goodness of fit: R²

\[
R^2=1-\frac{\sum (y_i-\hat y_i)^2}
{\sum (y_i-\bar y)^2}
\]

- R² close to 1: the fitted model explains much of the variation in the observed data.
- Lower R²: the model does not explain the data as well.
- R² around 0: performance can be similar to predicting the mean.
- A high training R² alone does not guarantee good predictions on unseen data.

## Main experiment

The program fits and plots four models:

| Model | Dataset relationship | Method |
|---|---|---|
| Linear | Approximately straight-line data | Least-squares normal equations |
| Quadratic | Second-degree polynomial data | `numpy.polyfit` |
| Exponential | Exponential growth data | Log transformation + linear fit |
| Power | Power-law data | Log-log transformation + linear fit |

The fitted equation and R² are printed for each model. The four plots are combined in `main_four_curve_fits.png`.

## Lab exercise questions and observations

### Exercise 1 — Increase linear noise from 1.5 to 5

**What is changed?** The standard deviation of random noise is increased.

**Expected observation:** The points become more scattered around the fitted line. R² generally decreases because the noise makes the linear relationship harder to explain.

### Exercise 2 — Reduce linear noise from 1.5 to 0

**What is changed?** Random noise is removed.

**Expected observation:** The generated points lie exactly on the underlying straight line. The fitted line matches the data and R² is 1.

### Exercise 3 — Change polynomial degree from 2 to 1

**What is changed?** A quadratic model is replaced with a straight-line model.

**Expected observation:** The linear model cannot represent the curvature in the quadratic data. This is called **underfitting**.

### Exercise 4 — Change polynomial degree from 2 to 15

**What is changed?** A much higher-degree polynomial is fitted to the same data.

**Expected observation:** The high-degree curve can follow random fluctuations in the training data and may oscillate strongly. This is a warning sign of **overfitting**; a high training R² does not necessarily mean better predictions.

### Exercise 5 — Change exponential coefficient from 0.8 to -0.8

**What is changed?** The sign of the exponent coefficient is reversed.

**Expected observation:**

- \(y=2e^{0.8x}\) represents exponential growth.
- \(y=2e^{-0.8x}\) represents exponential decay.

### Exercise 6 — Change power exponent from 2.3 to 1

**What is changed?** The exponent in the power model is changed to 1.

**Expected observation:** The model \(y=1.5x^{2.3}\) is curved, whereas \(y=1.5x^1=1.5x\) is a straight line.

### Exercise 7 — Introduce training and testing datasets

**What is changed?** The generated observations are split into 70% training data and 30% testing data. The quadratic model is fitted only on the training data.

**Expected observation:** Training R² measures how well the model fits the data used to build it. Testing R² measures performance on unseen data and helps evaluate **generalization**.

## Output files

| Output image | What it shows |
|---|---|
| `main_four_curve_fits.png` | All four original curve-fitting methods |
| `exercise_1_2_linear_noise.png` | Linear fits at noise levels 5, 1.5 and 0 |
| `exercise_3_4_polynomial_degree.png` | Polynomial degrees 1, 2 and 15 |
| `exercise_5_exponential_growth_decay.png` | Exponential growth versus decay |
| `exercise_6_power_exponent.png` | Power exponent 2.3 versus 1 |
| `exercise_7_train_test.png` | Training/testing split and fitted curve |
| `r_squared_visual_guide.png` | Visual interpretation of R² |

## Conclusion

The experiment demonstrates how least-squares methods fit different mathematical relationships. R² helps evaluate the fit, while the exercises show the effects of noise, model complexity, exponential growth/decay, power exponents and testing on unseen data. The training/testing exercise highlights why a model should be evaluated beyond its training data.
