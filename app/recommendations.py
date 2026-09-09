import streamlit as st
import pandas as pd
import os


def show():

    st.title("💡 Inventory Recommendations")

    # --------------------------------------------------
    # Load recommendation data
    # --------------------------------------------------

    file_path = "data/processed/inventory_recommendations.csv"

    if not os.path.exists(file_path):

        st.error(
            "Recommendation file not found."
        )

        st.info(
            "Run the recommendation pipeline first."
        )

        return

    df = pd.read_csv(file_path)

    if df.empty:

        st.warning(
            "No recommendation data available."
        )

        return

    # --------------------------------------------------
    # KPI Summary
    # --------------------------------------------------

    st.subheader("📊 Recommendation Summary")

    if "recommendation" in df.columns:

        recommendation_counts = (
            df["recommendation"]
            .value_counts()
        )

        reorder = recommendation_counts.get(
            "Reorder Immediately",
            0
        )

        increase_safety = recommendation_counts.get(
            "Increase Safety Stock",
            0
        )

        maintain = recommendation_counts.get(
            "Maintain Current Stock",
            0
        )

        review = recommendation_counts.get(
            "Review Inventory Data",
            0
        )

    else:

        reorder = 0
        increase_safety = 0
        maintain = 0
        review = 0

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "🔴 Reorder Immediately",
        reorder
    )

    c2.metric(
        "🟠 Increase Safety Stock",
        increase_safety
    )

    c3.metric(
        "🟢 Maintain Stock",
        maintain
    )

    c4.metric(
        "⚠️ Review Data",
        review
    )

    st.divider()

    # --------------------------------------------------
    # Priority Filter
    # --------------------------------------------------

    st.subheader("🎯 Filter Recommendations")

    if "priority" in df.columns:

        priorities = [
            "All",
            "High",
            "Medium",
            "Low",
            "Unknown"
        ]

        selected_priority = st.selectbox(
            "Priority",
            priorities
        )

        if selected_priority != "All":

            filtered = df[
                df["priority"] == selected_priority
            ].copy()

        else:

            filtered = df.copy()

    else:

        filtered = df.copy()

    # --------------------------------------------------
    # Recommendation Filter
    # --------------------------------------------------

    if "recommendation" in filtered.columns:

        recommendations = [
            "All"
        ] + sorted(
            filtered["recommendation"]
            .dropna()
            .unique()
            .tolist()
        )

        selected_recommendation = st.selectbox(
            "Recommendation",
            recommendations
        )

        if selected_recommendation != "All":

            filtered = filtered[
                filtered["recommendation"]
                == selected_recommendation
            ]

    # --------------------------------------------------
    # Recommendation Table
    # --------------------------------------------------

    st.subheader("📋 Recommended Actions")

    st.dataframe(
        filtered,
        use_container_width=True,
        height=450
    )

    st.divider()

    # --------------------------------------------------
    # High Priority Section
    # --------------------------------------------------

    st.subheader("🔴 High Priority Actions")

    if "priority" in df.columns:

        high_priority = df[
            df["priority"] == "High"
        ].copy()

        if high_priority.empty:

            st.success(
                "No high-priority actions currently."
            )

        else:

            st.dataframe(
                high_priority,
                use_container_width=True
            )

    else:

        st.info(
            "Priority information is not available."
        )

    st.divider()

    # --------------------------------------------------
    # Download
    # --------------------------------------------------

    csv = filtered.to_csv(
        index=False
    )

    st.download_button(
        label="📥 Download Recommendations",
        data=csv,
        file_name="foresight_recommendations.csv",
        mime="text/csv"
    )