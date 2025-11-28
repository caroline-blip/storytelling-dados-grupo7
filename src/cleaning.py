import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.fetch_data import load_raw_data
import pandas as pd

def clean_data(df):
    df = df.drop_duplicates()
    if "duration" in df.columns:
        df["duration"] = df["duration"].str.replace(" min", "").astype(float)
    if "rating" in df.columns:
        df["rating"] = pd.to_numeric(df["rating"], errors="coerce")
    df = df.dropna()
    return df

if __name__ == "__main__":
    df_raw = load_raw_data()
    df_clean = clean_data(df_raw)

    output_path = os.path.join("data", "processed", "cleaned_data.csv")
    df_clean.to_csv(output_path, index=False)

    print(f"Dados limpos salvos em {output_path}")
    print(df_clean.head())

