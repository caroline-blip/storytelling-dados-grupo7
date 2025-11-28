import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import dash
from dash import html, dcc
from dash.dependencies import Input, Output
import pandas as pd
import plotly.express as px

def create_dashboard(app):
    path = os.path.join("data", "processed", "cleaned_data.csv")
    df = pd.read_csv(path)

    layout = html.Div([
        html.H1("Netflix Popular Movies Dashboard", style={"textAlign": "center"}),

        dcc.Dropdown(
            id="genre-filter",
            options=[{"label": g, "value": g} for g in sorted(df["genre"].unique())],
            value=None,
            clearable=True,
            placeholder="Selecione um gênero"
        ),

        dcc.Graph(id="rating-graph"),

        html.Div(id="insights", style={"marginTop": "20px", "fontWeight": "bold"})
    ])

    @app.callback(
        Output("rating-graph", "figure"),
        Output("insights", "children"),
        Input("genre-filter", "value")
    )
    def update_graph(selected_genre):
        dff = df.copy()
        if selected_genre:
            dff = dff[dff["genre"] == selected_genre]

        fig = px.histogram(
            dff,
            x="rating",
            nbins=20,
            title=f"Distribuição de Ratings ({selected_genre if selected_genre else 'Todos'})"
        )

        insight_text = f"Rating médio: {dff['rating'].mean():.2f}" if not dff.empty else "Nenhum dado disponível"

        return fig, insight_text

    return layout
