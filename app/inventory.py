import streamlit as st
import pandas as pd
import plotly.express as px
import os


def show():

    st.title("📦 Inventory Intelligence")

    # ==================================================
    # LOAD INVENTORY DATA
    # ==================================================

    inventory_path = "data/processed/inventory_analysis.csv"

    if not os.path.exists(inventory_path):
        st.error("Inventory analysis file not found.")
        return

    df = pd.read_csv(inventory_path)

    # ==================================================
    # INVENTORY KPIs
    # ==================================================

    st.subheader("📊 Inventory Overview")

    total_items = len(df)

    stockout = len(
        df[df["inventory_status"] == "Stockout Risk"]
    )

    low_stock = len(
        df[df["inventory_status"] == "Low Stock"]
    )

    healthy = len(
        df[df["inventory_status"] == "Healthy"]
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "📦 Total Items",
        f"{total_items:,}"
    )

    c2.metric(
        "🔴 Stockout Risk",
        f"{stockout:,}"
    )

    c3.metric(
        "🟡 Low Stock",
        f"{low_stock:,}"
    )

    c4.metric(
        "🟢 Healthy",
        f"{healthy:,}"
    )

    st.divider()

    # ==================================================
    # INVENTORY STATUS CHART
    # ==================================================

    st.subheader("📊 Inventory Health")

    status = (
        df["inventory_status"]
        .value_counts()
        .reset_index()
    )

    status.columns = [
        "inventory_status",
        "count"
    ]

    fig = px.pie(
        status,
        names="inventory_status",
        values="count",
        hole=0.45,
        title="Inventory Health Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # ==================================================
    # STOCKOUT RISK TABLE
    # ==================================================

    st.subheader("🔴 Stockout Risk Products")

    risk_df = df[
        df["inventory_status"] == "Stockout Risk"
    ]

    if risk_df.empty:

        st.success(
            "No stockout-risk products found."
        )

    else:

        st.dataframe(
            risk_df,
            use_container_width=True,
            height=400
        )

        csv = risk_df.to_csv(
            index=False
        )

        st.download_button(
            label="📥 Download Stockout Risk Report",
            data=csv,
            file_name="stockout_risk_report.csv",
            mime="text/csv"
        )

    st.divider()

    # ==================================================
    # ABC XYZ ANALYSIS
    # ==================================================

    st.header("📊 ABC–XYZ Inventory Analysis")

    abc_xyz_path = (
        "data/processed/abc_xyz_analysis.csv"
    )

    if not os.path.exists(abc_xyz_path):

        st.warning(
            "ABC–XYZ analysis file not found."
        )

        st.info(
            "Run: python src/abc_xyz_analysis.py"
        )

        return

    abc = pd.read_csv(
        abc_xyz_path
    )

    # ==================================================
    # ABC SUMMARY
    # ==================================================

    st.subheader("🏷️ ABC Classification")

    abc_counts = (
        abc["ABC_Class"]
        .value_counts()
        .sort_index()
        .reset_index()
    )

    abc_counts.columns = [
        "ABC Class",
        "Count"
    ]

    col1, col2 = st.columns(2)

    with col1:

        fig = px.bar(
            abc_counts,
            x="ABC Class",
            y="Count",
            title="ABC Product Distribution",
            text="Count"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        st.markdown(
            """
            **A – High Value**

            Products contributing the largest share
            of revenue.

            **B – Medium Value**

            Products with moderate revenue
            contribution.

            **C – Low Value**

            Products with relatively lower revenue
            contribution.
            """
        )

    st.divider()

    # ==================================================
    # XYZ SUMMARY
    # ==================================================

    st.subheader("📈 XYZ Demand Variability")

    xyz_counts = (
        abc["XYZ_Class"]
        .value_counts()
        .sort_index()
        .reset_index()
    )

    xyz_counts.columns = [
        "XYZ Class",
        "Count"
    ]

    fig = px.bar(
        xyz_counts,
        x="XYZ Class",
        y="Count",
        color="XYZ Class",
        text="Count",
        title="Demand Variability Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.markdown(
        """
        **X** → Stable demand

        **Y** → Moderate demand variability

        **Z** → Highly variable demand
        """
    )

    st.divider()

    # ==================================================
    # ABC XYZ MATRIX
    # ==================================================

    st.subheader("🔥 ABC–XYZ Matrix")

    matrix = pd.crosstab(
        abc["ABC_Class"],
        abc["XYZ_Class"]
    )

    fig = px.imshow(
        matrix,
        text_auto=True,
        title="ABC–XYZ Product Matrix",
        labels=dict(
            x="XYZ Classification",
            y="ABC Classification",
            color="Product Count"
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # ==================================================
    # COMBINED CLASSIFICATION
    # ==================================================

    st.subheader(
        "📋 Combined ABC–XYZ Classification"
    )

    combined_counts = (
        abc["ABC_XYZ_Class"]
        .value_counts()
        .sort_index()
        .reset_index()
    )

    combined_counts.columns = [
        "Classification",
        "Product Count"
    ]

    fig = px.bar(
        combined_counts,
        x="Classification",
        y="Product Count",
        color="Classification",
        text="Product Count",
        title="ABC–XYZ Classification"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # ==================================================
    # FILTER
    # ==================================================

    st.subheader(
        "🔍 Explore Product Classification"
    )

    classifications = sorted(
        abc["ABC_XYZ_Class"]
        .dropna()
        .unique()
        .tolist()
    )

    selected_class = st.selectbox(
        "Select ABC–XYZ Class",
        ["All"] + classifications
    )

    if selected_class != "All":

        filtered_abc = abc[
            abc["ABC_XYZ_Class"]
            == selected_class
        ]

    else:

        filtered_abc = abc

    st.dataframe(
        filtered_abc,
        use_container_width=True,
        height=400
    )

    # ==================================================
    # DOWNLOAD ABC XYZ DATA
    # ==================================================

    csv = filtered_abc.to_csv(
        index=False
    )

    st.download_button(
        label="📥 Download ABC–XYZ Analysis",
        data=csv,
        file_name="abc_xyz_inventory_analysis.csv",
        mime="text/csv"
    )