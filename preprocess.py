import pandas as pd

def preprocess(df):
    # Drop ID columns
    df = df.drop(columns=["RowNumber", "CustomerId", "Surname"])
    
    # Encode categorical variables
    df = pd.get_dummies(df, columns=["Geography", "Gender", "AccountType"], drop_first=True)
    
    return df
