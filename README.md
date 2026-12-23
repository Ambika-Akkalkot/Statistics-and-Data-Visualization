# Statistics and Data Visualization

Programs, practical exercises and case studies completed for the Statistics and Data Visualization laboratory using Python, Jupyter Notebook and web-based visualizations.

## Contents

1. [Probability and Bayes' Theorem](#1-probability-and-bayes-theorem)
2. [Discrete Probability Distributions](#2-discrete-probability-distributions)
3. [Continuous Probability Distributions and CLT](#3-continuous-probability-distributions-and-clt)
4. [Curve Fitting by Least Squares](#4-curve-fitting-by-least-squares)
5. [Correlation and Regression](#5-correlation-and-regression)
6. [Sampling Distributions, Confidence Intervals and Z-Tests](#6-sampling-distributions-confidence-intervals-and-z-tests)
7. [t-Tests and Chi-Square Tests](#7-t-tests-and-chi-square-tests)
8. [Time Series Analysis](#8-time-series-analysis)
9. [Open-Ended Case Studies](#9-open-ended-case-studies)

## 1. Probability and Bayes' Theorem

**File:** `01-Probability-and-Bayes/probability_bayes.py`

**Topics covered**
- Classical and empirical probability using coin and dice experiments.
- Addition rule and conditional probability.
- Bayes' theorem using a medical testing example.
- Law of Large Numbers through repeated coin tosses.

**Output**

![Law of Large Numbers](01-Probability-and-Bayes/outputs/law_of_large_numbers.png)

**Observation**

The experimental probability varies during the early trials and tends towards the theoretical probability as the number of coin tosses increases.

[Open Program 1 README](01-Probability-and-Bayes/README.md)

## 2. Discrete Probability Distributions

**File:** `02-Discrete-Probability-Distributions/discrete_distributions.py`

**Topics covered**
- Binomial distribution: PMF, CDF, mean, variance and skewness.
- Poisson distribution and comparison of theoretical and simulated means.
- Geometric distribution and selected probabilities.

**Outputs**

![Binomial PMF](02-Discrete-Probability-Distributions/outputs/binomial_pmf.png)

![Poisson PMF comparison](02-Discrete-Probability-Distributions/outputs/poisson_pmf_comparison.png)

![Geometric PMF](02-Discrete-Probability-Distributions/outputs/geometric_pmf.png)

**Observation**

The simulated Poisson means are close to their theoretical values. The plots show the different probability patterns of the Binomial, Poisson and Geometric distributions.

[Open Program 2 README](02-Discrete-Probability-Distributions/README.md)

## 3. Continuous Probability Distributions and CLT

**Web files:** `03-Continuous-Probability-Distributions/`

Available pages:
- `index.html`
- `normal.html`
- `expo.html`
- `central_limit_theorem.html`

The web pages present interactive or visual learning material for the Normal distribution, Exponential distribution and Central Limit Theorem.

## 4. Curve Fitting by Least Squares

**File:** `04-Curve-Fitting-Least-Squares/curve_fitting.py`

**Topics covered**
- Linear and polynomial curve fitting.
- Exponential and power curve fitting.
- Coefficient of determination (R²).
- Effect of noise and polynomial degree on the fitted curve.
- Training and testing data to discuss overfitting and generalization.

**Outputs**

![Four curve fitting methods](04-Curve-Fitting-Least-Squares/outputs/main_four_curve_fits.png)

![Polynomial degree comparison](04-Curve-Fitting-Least-Squares/outputs/exercise_3_4_polynomial_degree.png)

![R squared guide](04-Curve-Fitting-Least-Squares/outputs/r_squared_visual_guide.png)

**Observation**

The fitted curve depends on the selected model and the quality of the data. Increasing model complexity may fit the training data closely but can also lead to overfitting.

[Open Program 4 README](04-Curve-Fitting-Least-Squares/README.md)

## 5. Correlation and Regression

**Folder:** `05-Correlation-Regression-and-EV-Range/`

This program contains two related practicals:

### Part 1 — EV Range Prediction

**File:** `01-EV-Range-Prediction/ev_range_prediction.py`

- Studies the relationship between battery charge percentage and estimated driving range.
- Calculates Pearson and Spearman correlation.
- Fits a simple linear regression model and predicts range at 75% charge.
- Evaluates the fit using MSE and R².

![EV range regression](05-Correlation-Regression-and-EV-Range/01-EV-Range-Prediction/outputs/ev_range_regression.png)

### Part 2 — Correlation Analysis and Lines of Regression

**File:** `02-Correlation-Analysis-Regression/correlation_regression.py`

- Calculates Pearson and Spearman correlation coefficients.
- Finds the regression lines of Y on X and X on Y.
- Uses the Y-on-X line to predict marks from study hours.
- Includes regression and residual visualizations.

![Correlation and regression visualizations](05-Correlation-Regression-and-EV-Range/02-Correlation-Analysis-Regression/outputs/correlation_regression_visualizations.png)

[Open Program 5 README](05-Correlation-Regression-and-EV-Range/README.md)

## 6. Sampling Distributions, Confidence Intervals and Z-Tests

**File:** `Program_6.ipynb`

**Topics covered**
- Sampling distributions and standard error for different sample sizes.
- Confidence intervals at 90%, 95% and 99% confidence levels.
- One-sample Z-test for a population mean.
- Z-test for a population proportion.

The notebook uses NumPy, Matplotlib and SciPy for numerical calculations and statistical testing.

## 7. t-Tests and Chi-Square Tests

**File:** `Program_7.ipynb`

**Topics covered**
- One-sample t-test.
- Independent two-sample t-test.
- Paired t-test.
- Chi-square goodness-of-fit test.
- Chi-square test of independence.

The tests report test statistics, p-values and decisions using a significance level. Graphical visualizations are also included in the notebook.

## 8. Time Series Analysis

**File:** `Program_8.ipynb`

**Topics covered**
- Time-series components and decomposition.
- Moving averages and exponential smoothing.
- Stationarity testing using the Augmented Dickey-Fuller test.
- ACF and PACF analysis.
- ARIMA model and forecasting.

The notebook uses a reproducible monthly sample time series to demonstrate the analysis workflow.

## 9. Open-Ended Case Studies

The repository also contains six Jupyter Notebook case studies:

| Notebook | Case study | Main focus |
|---|---|---|
| [OE1](OE1_Spam_Detection.ipynb) | Spam Detection | Naive Bayes, Bayes' theorem and text classification |
| [OE2](OE2_Manufacturing.ipynb) | Manufacturing Quality Control | Poisson and Normal distributions, quality analysis |
| [OE3](OE3_House_Price.ipynb) | House Price Prediction | Correlation and regression analysis |
| [OE4](OE4_Student_Performance.ipynb) | Student Performance Analysis | Hypothesis testing and regression |
| [OE5](OE5_Stock_Market.ipynb) | Stock Market Analysis | Returns, time-series analysis and forecasting |
| [OE6](OE6_COVID_Analysis.ipynb) | COVID-19 Data Analysis | Time-series and statistical modelling |

## Tools and Libraries

- Python 3
- Jupyter Notebook
- NumPy and Pandas
- Matplotlib and Seaborn
- SciPy and Statsmodels
- Scikit-learn (where required by the case study)
- HTML for browser-based visualizations

## Repository Structure

```text
Statistics-and-Data-Visualization/
├── 01-Probability-and-Bayes/
├── 02-Discrete-Probability-Distributions/
├── 03-Continuous-Probability-Distributions/
├── 04-Curve-Fitting-Least-Squares/
├── 05-Correlation-Regression-and-EV-Range/
├── Program_6.ipynb
├── Program_7.ipynb
├── Program_8.ipynb
├── OE1_Spam_Detection.ipynb
├── OE2_Manufacturing.ipynb
├── OE3_House_Price.ipynb
├── OE4_Student_Performance.ipynb
├── OE5_Stock_Market.ipynb
├── OE6_COVID_Analysis.ipynb
└── README.md
```

## Conclusion

These laboratory programs and case studies apply statistical concepts to simulations, datasets and practical examples. They cover probability distributions, estimation, hypothesis testing, regression, curve fitting and time-series analysis, supported by Python notebooks, scripts, graphs and web pages.
