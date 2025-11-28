import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from dash import Dash
from src.dashboard import create_dashboard

app = Dash(__name__)

app.layout = create_dashboard(app)

if __name__ == "__main__":
    app.run(debug=True)  

