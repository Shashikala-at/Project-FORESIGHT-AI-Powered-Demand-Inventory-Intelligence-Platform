import streamlit as st
import pandas as pd
import plotly.express as px
import os


def show():

    st.title("📊 Business Intelligence Dashboard")

    # --------------------------------------------------
    # Check report files
    # --------------------------------------------------

    report_files = {
        "KPI": "reports/kpi_summary.csv",
        "Category": "reports/revenue_by_category.csv",
        "Store": "reports/revenue_by_store.csv",
        "Monthly": "reports/monthly_revenue.csv",
        "Products": "reports/top_20_products.csv",
        "Customers": "reports/customer_segments.csv",
        "Promotions": "reports/promotion_performance.csv"
    }

    for name, path in report_files.items():

        if not os.path.exists(path):

            st.error(
                f"{name} report not found: {path}"
            )

            st.info(
                "Run: python src/business_intelligence.py"
            )

            return

    # --------------------------------------------------
    # Load Reports
    # --------------------------------------------------

    kpi = pd.read_csv(
        report_files["KPI"]
    )

    category = pd.read_csv(
        report_files["Category"]
    )

    store = pd.read_csv(
        report_files["Store"]
    )

    monthly = pd.read_csv(
        report_files["Monthly"]
    )

    products = pd.read_csv(
        report_files["Products"]
    )

    customers = pd.read_csv(
        report_files["Customers"]
    )

    promotions = pd.read_csv(
        report_files["Promotions"]
    )

    # --------------------------------------------------
    # Business KPIs
    # --------------------------------------------------

    st.header("📌 Business KPIs")

    c1, c2, c3, c4, c5 = st.columns(5)

    c1.metric(
        "💰 Revenue",
        f"${kpi.iloc[0, 1]:,.2f}"
    )

    c2.metric(
        "🛒 Transactions",
        f"{int(kpi.iloc[1, 1]):,}"
    )

    c3.metric(
        "📦 Products",
        f"{int(kpi.iloc[2, 1]):,}"
    )

    c4.metric(
        "🏪 Stores",
        f"{int(kpi.iloc[3, 1]):,}"
    )

    c5.metric(
        "💵 Avg Order",
        f"${kpi.iloc[4, 1]:,.2f}"
    )

    st.divider()

    # --------------------------------------------------
    # Revenue by Category
    # --------------------------------------------------

    st.subheader("💰 Revenue by Category")

    fig_category = px.bar(
        category,
        x="category",
        y="total_value",
        title="Revenue by Product Category",
        text_auto=".2s"
    )

    st.plotly_chart(
        fig_category,
        use_container_width=True
    )

    st.divider()

    # --------------------------------------------------
    # Revenue by Store
    # --------------------------------------------------

    st.subheader("🏪 Revenue by Store")

    fig_store = px.bar(
        store.sort_values(
            "total_value",
            ascending=False
        ),
        x="store_name",
        y="total_value",
        title="Revenue by Store",
        text_auto=".2s"
    )

    fig_store.update_layout(
        xaxis_tickangle=-45
    )

    st.plotly_chart(
        fig_store,
        use_container_width=True
    )

    st.divider()

    # --------------------------------------------------
    # Monthly Revenue
    # --------------------------------------------------

    st.subheader("📈 Monthly Revenue")

    monthly["date"] = pd.to_datetime(
        monthly["date"]
    )

    monthly = monthly.sort_values(
        "date"
    )

    fig_monthly = px.line(
        monthly,
        x="date",
        y="total_value",
        markers=True,
        title="Monthly Revenue Trend"
    )

    st.plotly_chart(
        fig_monthly,
        use_container_width=True
    )

    st.divider()

    # --------------------------------------------------
    # Top 20 Products
    # --------------------------------------------------

    st.subheader("🏆 Top 20 Products")

    st.dataframe(
        products,
        use_container_width=True,
        height=400
    )

    st.divider()

    # --------------------------------------------------
    # Customer Segments
    # --------------------------------------------------

    st.subheader("👥 Customer Segments")

    fig_customers = px.bar(
        customers,
        x="loyalty_segment",
        y="total_value",
        title="Revenue by Customer Loyalty Segment",
        text_auto=".2s"
    )

    st.plotly_chart(
        fig_customers,
        use_container_width=True
    )

    st.divider()

    # --------------------------------------------------
    # Promotion Performance
    # --------------------------------------------------

    st.subheader("🎯 Promotion Performance")

    fig_promotions = px.bar(
        promotions,
        x="promotion_active",
        y="total_value",
        title="Revenue by Promotion Status",
        text_auto=".2s"
    )

    st.plotly_chart(
        fig_promotions,
        use_container_width=True
    )

    st.divider()

    # --------------------------------------------------
    # Download Reports
    # --------------------------------------------------

    st.subheader("📥 Download Reports")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.download_button(
            "Download KPI Report",
            kpi.to_csv(index=False),
            "kpi_summary.csv",
            "text/csv"
        )

    with col2:

        st.download_button(
            "Download Category Report",
            category.to_csv(index=False),
            "revenue_by_category.csv",
            "text/csv"
        )

    with col3:

        st.download_button(
            "Download Product Report",
            products.to_csv(index=False),
            "top_20_products.csv",
            "text/csv"
        )