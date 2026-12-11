import pandas as pd
FEATURES = ['OverallQual','OverallCond','GrLivArea','GarageCars','LotArea','Neighborhood','HouseStyle','ExterQual','KitchenQual','CentralAir','HouseAge','TotalSF','TotalBathrooms','RemodAge','Fireplaces']
def engineer(df):
    df = df.copy()
    df['HouseAge'] = df.YrSold - df.YearBuilt
    df['TotalSF'] = df[['TotalBsmtSF','1stFlrSF','2ndFlrSF']].sum(axis=1, min_count=3)
    df['TotalBathrooms'] = df.FullBath + .5*df.HalfBath + df.BsmtFullBath.fillna(0) + .5*df.BsmtHalfBath.fillna(0)
    df['RemodAge'] = df.YrSold - df.YearRemodAdd
    return df
