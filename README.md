# EstateLens — House Price Estimator

EstateLens is a machine learning-based property valuation system that predicts house prices and provides calibrated price ranges using the Ames Housing dataset.

Developed for the final-year Foundation of AI, ML and Data Science & Machine Learning and Model Building case study.

## Features

- Exploratory data analysis and statistical visualization
- Data preprocessing and feature engineering
- Comparison of five regression algorithms
- Hyperparameter tuning and five-fold cross-validation
- Residual analysis and bias-variance evaluation
- Luxury property error analysis
- Prediction intervals using split conformal prediction
- Interactive Streamlit web application

## Tech Stack

Python, Pandas, NumPy, Scikit-learn, SciPy, Matplotlib, Seaborn, Joblib, Jupyter Notebook and Streamlit.

## Dataset

[Ames Housing — Kaggle](https://www.kaggle.com/competitions/house-prices-advanced-regression-techniques/data)

- Records: 1,460
- Original predictors: 79
- Selected features: 15
- Target variable: SalePrice (USD)
- Dataset split: 70% training, 15% calibration, 15% testing

## Machine Learning Models

- Linear Regression
- Polynomial Regression (Degree 2)
- Ridge Regression
- Lasso Regression
- Elastic Net

Each model is trained on original and log-transformed targets, resulting in 10 model configurations.

## Model Performance

Best Model: Polynomial Regression (Log-transformed target)

| Metric | Result |
|---|---:|
| R² Score | 0.9144 |
| RMSE | $25,528 |
| MAE | $15,031 |
| RMSE Improvement | 28.2% |
| Prediction Interval Coverage | 89.95% |

## Project Structure

EstateLens/
├── 01_EDA.ipynb
├── 02_Model_Building.ipynb
├── features.py
├── app.py
├── requirements.txt
├── Feature_Log.md
├── Learning_Curve_Report.md
├── README.md
└── outputs/

## Installation and Setup

Run the following commands from the terminal:

    cd EstateLens
    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt

## Run the Notebooks

    python -m jupyter notebook

1. Open 01_EDA.ipynb and run all cells.
2. Open 02_Model_Building.ipynb and run all cells.

The second notebook generates the trained model, evaluation metrics, Lasso reports, residual plots and learning curves.

## Run the Application

Open a new terminal in the project directory:

    source .venv/bin/activate
    python -m streamlit run app.py

Access the application at http://localhost:8501.

## Methodology

- Median and mode imputation for missing values.
- One-hot encoding and numerical feature scaling.
- Four engineered property features.
- Five-fold cross-validation on training data.
- Model selection based on cross-validation RMSE.
- Luxury properties retained for residual analysis.
- Independent calibration data for prediction intervals.

## Limitations

The model is trained on historical housing data from Ames, Iowa. Luxury properties have higher prediction errors, and predictions may not generalize to other geographical locations or current market conditions.

## Author

Anusri Karmokar

B.Tech Computer Science and Engineering (2023–27)

Steve Jobs Cohort | ITM Skills University

Roll No. 150096723003