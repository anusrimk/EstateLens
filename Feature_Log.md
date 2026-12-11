# Feature log
| Feature | Formula | Purpose |
|---|---|---|
| HouseAge | YrSold - YearBuilt | Age at sale |
| TotalSF | TotalBsmtSF + 1stFlrSF + 2ndFlrSF | Combined floor area |
| TotalBathrooms | FullBath + 0.5 HalfBath + BsmtFullBath + 0.5 BsmtHalfBath | Bathroom equivalents |
| RemodAge | YrSold - YearRemodAdd | Time since renovation |

GarageArea, individual floor areas and YearBuilt are excluded from the selected inputs to reduce redundancy. GarageCars, TotalSF and HouseAge represent their information. GrLivArea is retained to distinguish above-ground space. The model uses a deliberately limited, interpretable feature set; it does not claim to optimize all 79 predictors. Numerical missing values are median-imputed and categorical missing values mode-imputed within training folds. Basement bathroom missing values are treated as zero (absence assumption).
