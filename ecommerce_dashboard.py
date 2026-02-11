import pandas as pd
import random
import dash
from dash import dcc, html
import plotly.express as px

# -------------------------------
# Sample Dataset
# -------------------------------
categories_type = ['Product', 'Food', 'Service']

data = {
    "CustomerID": range(1, 101),
    "Gender": [random.choice(["Male", "Female"]) for _ in range(100)],
    "Age": [random.randint(18, 60) for _ in range(100)],
    "CategoryType": [random.choice(categories_type) for _ in range(100)],
    "Category": [random.choice(
        ["Electronics", "Clothing", "Books", "FoodDelivery", "Ride"]
    ) for _ in range(100)],
    "PurchaseAmount": [random.randint(200, 5000) for _ in range(100)],
    "PurchaseFrequency": [random.randint(1, 15) for _ in range(100)]
}

df = pd.DataFrame(data)

# -------------------------------
# Preprocessing
# -------------------------------
gender_spend = df.groupby("Gender")["PurchaseAmount"].sum().reset_index()

category_counts = df["Category"].value_counts().reset_index()
category_counts.columns = ["Category", "Count"]

top_customers = (
    df.groupby("CustomerID")["PurchaseAmount"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
    .head(10)
)

category_type_spend = (
    df.groupby("CategoryType")["PurchaseAmount"]
    .sum()
    .reset_index()
)

sunburst_data = (
    df.groupby(["CategoryType", "Category"])["PurchaseAmount"]
    .sum()
    .reset_index()
)

# -------------------------------
# Dash App
# -------------------------------
app = dash.Dash(__name__)
app.title = "E-Commerce Customer Analysis Dashboard"

app.layout = html.Div([

    html.H1(
        "📊 E-Commerce Customer Analysis Dashboard",
        style={"textAlign": "center"}
    ),

    # Row 1
    html.Div([
        dcc.Graph(
            figure=px.bar(
                gender_spend,
                x="Gender",
                y="PurchaseAmount",
                color="Gender",
                title="Gender-wise Total Spending",
                text_auto=True
            )
        ),
        dcc.Graph(
            figure=px.pie(
                df,
                names="Gender",
                title="Gender-wise Customer Share"
            )
        )
    ], style={"display": "flex"}),

    # Row 2
    html.Div([
        dcc.Graph(
            figure=px.line(
                df,
                x=df.index,
                y="PurchaseFrequency",
                markers=True,
                title="Purchase Frequency Trend"
            )
        ),
        dcc.Graph(
            figure=px.scatter(
                df,
                x="Age",
                y="PurchaseAmount",
                color="Gender",
                title="Age vs Purchase Amount",
                hover_data=["CustomerID", "Category"]
            )
        )
    ], style={"display": "flex"}),

    # Row 3
    html.Div([
        dcc.Graph(
            figure=px.bar(
                category_counts,
                x="Count",
                y="Category",
                orientation="h",
                color="Category",
                title="Product Category Popularity",
                text_auto=True
            )
        ),
        dcc.Graph(
            figure=px.bar(
                top_customers,
                x="PurchaseAmount",
                y="CustomerID",
                orientation="h",
                title="Top 10 Customers by Revenue",
                text_auto=True
            )
        )
    ], style={"display": "flex"}),

    # Row 4
    dcc.Graph(
        figure=px.sunburst(
            sunburst_data,
            path=["CategoryType", "Category"],
            values="PurchaseAmount",
            title="Spending by E-Commerce Category"
        )
    )

])

# -------------------------------
# Run (Dash 3+)
# -------------------------------
if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=8050)
