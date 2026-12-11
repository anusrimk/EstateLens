# EstateLens — House Price Estimator
Final-year FDS + MLB case study 4. Run from the project root.

## Setup (macOS)
```bash
cd EstateLens
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m jupyter notebook
```
Open `01_EDA.ipynb`, select Run All Cells, then do the same for `02_Model_Building.ipynb`. Keep both notebooks in the root. The second notebook generates model metrics, Lasso reports, residual plots, learning curves and a saved model. It also updates Learning_Curve_Report.md.

Optional UI (new terminal, same folder):
```bash
source .venv/bin/activate
python -m streamlit run app.py
```

## Design decisions
70/15/15 train/calibration/test split; five-fold CV on training only. Ten configurations (five models on original and log targets), scored on both scales. Best/worst chosen by CV dollar RMSE. Polynomial degree 2 only on numerical features. Luxury threshold is the training 90th percentile. No luxury observations removed. Price range uses split conformal calibration. Review actual Lasso reasons and learning curves; heuristic explanations are not causal proof. Dataset is the uploaded Kaggle archive; test.csv has no labels and is not needed for evaluation.

## Pitch (3 minutes)
30s problem and skew; 30s features and preprocessing; 40s model comparison; 40s residuals and luxury limitations; 40s prediction interval and business value. Use actual results from outputs, not invented numbers.
