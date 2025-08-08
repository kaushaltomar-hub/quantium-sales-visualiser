import pandas as pd
import dash
from dash import dcc, html, Input, Output
import plotly.express as px

# Load cleaned CSV (replace with your actual file name)
df = pd.read_csv("data/cleaned_sales_data.csv", parse_dates=['date'])

# Create Dash app
app = dash.Dash(__name__)

# Layout
app.layout = html.Div([
    html.H1("Pink Morsel Sales", style={'textAlign': 'center'}),

    # Radio Buttons
    dcc.RadioItems(
        id='region-radio',
        options=[
            {'label': 'All', 'value': 'all'},
            {'label': 'North', 'value': 'north'},
            {'label': 'East', 'value': 'east'},
            {'label': 'South', 'value': 'south'},
            {'label': 'West', 'value': 'west'}
        ],
        value='all',
        labelStyle={'display': 'inline-block', 'margin-right': '10px'}
    ),

    dcc.Graph(id='sales-graph')
])

# Callback to update chart
@app.callback(
    Output('sales-graph', 'figure'),
    Input('region-radio', 'value')
)
def update_graph(selected_region):
    if selected_region == 'all':
        filtered_df = df
    else:
        filtered_df = df[df['region'] == selected_region]

    # Aggregate sales by date
    daily_sales = filtered_df.groupby('date')['sales'].sum().reset_index()
    fig = px.line(daily_sales, x='date', y='sales', title=f"Sales in {selected_region.title()}")
    return fig

# Run app
if __name__ == '__main__':
    app.run(debug=True)

