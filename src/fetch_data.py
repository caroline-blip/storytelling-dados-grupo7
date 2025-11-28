import pandas as pd
import os

def load_raw_data():
    path = os.path.join("data", "raw", "n_movies.csv")  # nome correto agora
    if not os.path.exists(path):
        raise FileNotFoundError(f"Arquivo não encontrado: {path}")
    df = pd.read_csv(path)
    return df

if __name__ == "__main__":
    df = load_raw_data()
    print(df.head())





