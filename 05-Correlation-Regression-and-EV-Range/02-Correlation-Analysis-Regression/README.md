# Part 2 — Correlation Analysis & Lines of Regression

## Source
This part follows the uploaded `Lab_Pgm_5.ipynb` and preserves its Study Hours vs Exam Marks dataset and Judge A vs Judge B ranking dataset.

## Aim
Compute Pearson correlation, Spearman rank correlation, the two regression lines, and a prediction using the Y-on-X regression line.

## Source datasets
Study hours: 2, 3, 5, 6, 7, 8, 9, 10, 11, 12  
Exam marks: 45, 50, 60, 65, 70, 75, 78, 82, 88, 92

Judge A ranks: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10  
Judge B ranks: 3, 4, 2, 1, 5, 8, 7, 6, 9, 10

## Analysis included
- Pearson correlation coefficient calculated manually and checked with SciPy.
- Regression coefficient and equation for Y on X.
- Regression coefficient and equation for X on Y.
- Verification that the product of regression coefficients equals r-squared.
- Prediction of marks for 7.5 study hours.
- Spearman rank correlation calculated manually and checked with SciPy.
- Residual plot, regression-line plot, and rank-correlation plot.
- MSE and R-squared for the Y-on-X fitted values as supplementary model-fit measures.

## Run
```bash
pip install -r requirements.txt
python correlation_regression.py
```

## Outputs
- `outputs/correlation_regression_visualizations.png`
- `run_results.txt`

## Important
The uploaded notebook contains the analysis cells and datasets above, but no separately written exercise-question list. The extra MSE/R-squared calculation is clearly supplementary analysis and is not presented as a task copied from the notebook.
