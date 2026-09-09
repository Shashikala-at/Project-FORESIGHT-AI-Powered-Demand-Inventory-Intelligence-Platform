import streamlit as st
import pandas as pd
import os


def show():

    st.title("🔮 FORESIGHT")
    st.subheader("AI-Powered Demand Forecasting & Inventory Intelligence")

    st.markdown(
        """
        **FORESIGHT** is an intelligent retail analytics platform that
        combines sales analytics, machine learning demand forecasting,
        inventory intelligence, and automated recommendations.
        """
    )

    st.divider()

    # ==================================================
    # LOAD DATA
    # ==================================================

    features_path = "data/processed/foresight_features.csv"
    inventory_path = "data/processed/inventory_analysis.csv"
    recommendations_path = (
        "data/processed/inventory_recommendations.csv"
    )
    abc_xyz_path = (
        "data/processed/abc_xyz_analysis.csv"
    )

    if not os.path.exists(features_path):

        st.error("FORESIGHT feature dataset not found.")
        return

    df = pd.read_csv(features_path)

    # ==================================================
    # KPI CALCULATIONS
    # ==================================================

    total_revenue = df["total_value"].sum()

    total_units = df["quantity"].sum()

    total_transactions = df["receipt_id"].nunique()

    total_products = df["sku_id"].nunique()

    total_stores = df["store_id"].nunique()

    # ==================================================
    # MAIN KPIs
    # ==================================================

    st.header("📊 Business Overview")

    c1, c2, c3, c4, c5 = st.columns(5)

    c1.metric(
        "💰 Revenue",
        f"${total_revenue:,.0f}"
    )

    c2.metric(
        "📦 Units Sold",
        f"{total_units:,}"
    )

    c3.metric(
        "🛒 Transactions",
        f"{total_transactions:,}"
    )

    c4.metric(
        "🏷️ Products",
        f"{total_products:,}"
    )

    c5.metric(
        "🏪 Stores",
        f"{total_stores:,}"
    )

    st.divider()

    # ==================================================
    # INVENTORY SUMMARY
    # ==================================================

    if os.path.exists(inventory_path):

        inventory = pd.read_csv(
            inventory_path
        )

        st.header("📦 Inventory Health")

        status_counts = (
            inventory["inventory_status"]
            .value_counts()
        )

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "🔴 Stockout Risk",
            f"{status_counts.get('Stockout Risk', 0):,}"
        )

        c2.metric(
            "🟡 Low Stock",
            f"{status_counts.get('Low Stock', 0):,}"
        )

        c3.metric(
            "🟢 Healthy",
            f"{status_counts.get('Healthy', 0):,}"
        )

    st.divider()

    # ==================================================
    # RECOMMENDATION SUMMARY
    # ==================================================

    if os.path.exists(recommendations_path):

        recommendations = pd.read_csv(
            recommendations_path
        )

        st.header("💡 Inventory Recommendations")

        recommendation_counts = (
            recommendations["recommendation"]
            .value_counts()
        )

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "🔴 Reorder",
            f"{recommendation_counts.get('Reorder Immediately', 0):,}"
        )

        c2.metric(
            "🟠 Increase Safety Stock",
            f"{recommendation_counts.get('Increase Safety Stock', 0):,}"
        )

        c3.metric(
            "🟢 Maintain Stock",
            f"{recommendation_counts.get('Maintain Current Stock', 0):,}"
        )

        c4.metric(
            "⚠️ Review Data",
            f"{recommendation_counts.get('Review Inventory Data', 0):,}"
        )

    st.divider()

    # ==================================================
    # ABC XYZ SUMMARY
    # ==================================================

    if os.path.exists(abc_xyz_path):

        abc = pd.read_csv(
            abc_xyz_path
        )

        st.header("📊 ABC–XYZ Inventory Classification")

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "A - High Value",
            f"{(abc['ABC_Class'] == 'A').sum():,}"
        )

        c2.metric(
            "B - Medium Value",
            f"{(abc['ABC_Class'] == 'B').sum():,}"
        )

        c3.metric(
            "C - Low Value",
            f"{(abc['ABC_Class'] == 'C').sum():,}"
        )

        st.info(
            "ABC classifies products by business value, while "
            "XYZ classifies them by demand variability."
        )

    st.divider()

    # ==================================================
    # PROJECT WORKFLOW
    # ==================================================

    st.header("⚙️ FORESIGHT Intelligence Workflow")

    st.markdown(
        """
        **1️⃣ Sales Data**

        Historical retail transactions are processed and analyzed.

        **2️⃣ Feature Engineering**

        Calendar, promotion, profitability, and demand features
        are created.

        **3️⃣ Demand Forecasting**

        A Random Forest machine learning model predicts future demand.

        **4️⃣ Inventory Intelligence**

        Current stock, reorder points, and safety stock are evaluated.

        **5️⃣ ABC–XYZ Analysis**

        Products are classified according to value and demand variability.

        **6️⃣ Recommendation Engine**

        FORESIGHT converts analytical results into inventory actions.

        **7️⃣ Business Intelligence**

        Management-ready dashboards provide insights into revenue,
        products, stores, customers, and promotions.
        """
    )

    st.success(
        "FORESIGHT is ready for intelligent retail demand and "
        "inventory decision-making."
    )