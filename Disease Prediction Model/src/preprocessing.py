import pandas as pd

def load_data(path):
    df = pd.read_csv(path)

    # Fill missing values
    for col in df.columns:
        df[col] = df[col].fillna(df[col].median())

    return df