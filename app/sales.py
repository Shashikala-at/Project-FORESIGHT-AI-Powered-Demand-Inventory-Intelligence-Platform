import streamlit as st
import pandas as pd
import plotly.express as px


def show():

    st.title("📈 Sales Analytics")

    df = pd.read_csv("data/processed/foresight_features.csv")

    st.sidebar.header("Filters")

    category = st.sidebar.selectbox(
        "Category",
        ["All"] + sorted(df["category"].unique().tolist())
    )

    if category != "All":
        df = df[df["category"] == category]

    df["date"] = pd.to_datetime(df["date"])

    daily = (
        df.groupby("date")["quantity"]
        .sum()
        .reset_index()
    )

    fig = px.line(
        daily,
        x="date",
        y="quantity",
        title="Daily Sales"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    top_products = (
        df.groupby("sku_name")["quantity"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig = px.bar(
        top_products,
        x="quantity",
        y="sku_name",
        orientation="h",
        color="quantity",
        title="Top 10 Products"
    )

    st.plotly_chart(fig, use_container_width=True)