import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd
import plotly.express as px

# Função para carregar os dados limpos
def load_clean_data():
    path = os.path.join("data", "processed", "cleaned_data.csv")
    if not os.path.exists(path):
        raise FileNotFoundError(f"Arquivo limpo não encontrado: {path}")
    df = pd.read_csv(path)
    return df

# Gráfico 1: Top 10 gêneros mais comuns
def plot_top_genres(df):
    genre_counts = df["genre"].value_counts().head(10)
    fig = px.bar(
        x=genre_counts.index,
        y=genre_counts.values,
        title="Top 10 Gêneros mais comuns",
        labels={"x": "Gênero", "y": "Quantidade"}
    )
    return fig

# Gráfico 2: Distribuição de ratings por gênero
def plot_rating_by_genre(df):
    fig = px.box(
        df, x="genre", y="rating",
        title="Distribuição de Ratings por Gênero",
        labels={"genre": "Gênero", "rating": "Rating"}
    )
    return fig

if __name__ == "__main__":
    df = load_clean_data()
    fig1 = plot_top_genres(df)
    fig1.show()

    fig2 = plot_rating_by_genre(df)
    fig2.show()
