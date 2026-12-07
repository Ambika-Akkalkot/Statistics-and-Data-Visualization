# Part 1 — Predicting EV Range Using Linear Regression

## Aim
To study the relationship between battery charge percentage and electric vehicle driving range, fit a simple linear regression model, predict range at 75% charge, and evaluate model performance.

## Dataset
Battery charge (%): 10, 20, 30, 40, 50, 60, 70, 80, 90, 100  
Driving range (km): 28, 62, 87, 123, 148, 182, 208, 245, 268, 302

## Tasks completed
1. Pearson correlation coefficient.
2. Spearman rank correlation coefficient.
3. Interpretation of the relationship.
4. Simple Linear Regression model.
5. Slope, intercept, and regression equation.
6. Prediction at 75% battery charge.
7. Scatter plot with fitted regression line and prediction.
8. MSE and R-squared evaluation.

## Run
```bash
pip install -r requirements.txt
python ev_range_prediction.py
```

## Outputs
- `outputs/ev_range_regression.png` — actual observations, regression line, and 75% prediction.
- `outputs/ev_range_residuals.png` — residual diagnostic plot.
- `run_results.txt` — captured program output.

## Note
This is a simple model fitted to the supplied ten experimental observations. Predictions are estimates based on the observed linear trend, not a guarantee of real-world vehicle range.
