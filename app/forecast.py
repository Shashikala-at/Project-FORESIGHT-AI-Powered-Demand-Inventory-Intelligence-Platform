import streamlit as st
import pandas as pd
import joblib
import os


def show():

    st.title("🤖 Demand Forecast & Inventory Decision")

    # --------------------------------------------------
    # Load Model
    # --------------------------------------------------

    model_path = "models/demand_forecast_model.pkl"

    if not os.path.exists(model_path):
        st.error("Demand forecast model not found.")
        return

    model = joblib.load(model_path)

    # --------------------------------------------------
    # Load Feature Dataset
    # --------------------------------------------------

    data_path = "data/processed/foresight_features.csv"

    if not os.path.exists(data_path):
        st.error("Feature dataset not found.")
        return

    df = pd.read_csv(data_path)

    # --------------------------------------------------
    # Load Inventory Analysis
    # --------------------------------------------------

    inventory_path = "data/processed/inventory_analysis.csv"

    inventory_df = None

    if os.path.exists(inventory_path):
        inventory_df = pd.read_csv(inventory_path)

    # --------------------------------------------------
    # Model Performance
    # --------------------------------------------------

    st.subheader("📊 Model Performance")

    col1, col2 = st.columns(2)

    col1.metric("MAE", "0.95")
    col2.metric("RMSE", "1.17")

    st.divider()

    # --------------------------------------------------
    # SKU Selection
    # --------------------------------------------------

    st.subheader("🔍 Select Product")

    sku_list = sorted(
        df["sku_id"].dropna().unique()
    )

    selected_sku = st.selectbox(
        "Select SKU",
        sku_list
    )

    sku_data = df[
        df["sku_id"] == selected_sku
    ].copy()

    if sku_data.empty:
        st.warning("No data available for this SKU.")
        return

    # --------------------------------------------------
    # Store Selection
    # --------------------------------------------------

    store_list = sorted(
        sku_data["store_id"].dropna().unique()
    )

    selected_store = st.selectbox(
        "Select Store",
        store_list
    )

    filtered = sku_data[
        sku_data["store_id"] == selected_store
    ].copy()

    if filtered.empty:
        st.warning(
            "No data available for this SKU and Store."
        )
        return

    # --------------------------------------------------
    # Latest Record
    # --------------------------------------------------

    filtered["date"] = pd.to_datetime(
        filtered["date"]
    )

    latest = filtered.sort_values(
        "date"
    ).iloc[-1]

    # --------------------------------------------------
    # Latest Information
    # --------------------------------------------------

    st.subheader("📦 Current Product Information")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Last Demand",
        f"{latest['quantity']:.0f} units"
    )

    c2.metric(
        "Revenue",
        f"{latest['total_value']:,.2f}"
    )

    c3.metric(
        "Profit",
        f"{latest['profit']:,.2f}"
    )

    st.divider()

    # --------------------------------------------------
    # Historical Demand
    # --------------------------------------------------

    st.subheader("📈 Historical Demand")

    history = (
        filtered
        .groupby("date")["quantity"]
        .sum()
        .reset_index()
        .sort_values("date")
    )

    st.line_chart(
        history.set_index("date")
    )

    st.divider()

    # --------------------------------------------------
    # Demand Prediction
    # --------------------------------------------------

    st.subheader("🔮 Demand Prediction")

    prediction = None

    if hasattr(model, "feature_names_in_"):

        features = list(
            model.feature_names_in_
        )

        missing_features = [
            feature
            for feature in features
            if feature not in latest.index
        ]

        if not missing_features:

            X = pd.DataFrame(
                [latest[features].values],
                columns=features
            )

            try:

                prediction = model.predict(X)[0]

                prediction = max(
                    0,
                    prediction
                )

            except Exception as e:

                st.error(
                    "Unable to generate prediction."
                )

                st.code(str(e))

        else:

            st.warning(
                "Some model features are missing."
            )

            st.write(missing_features)

    if prediction is not None:

        st.metric(
            "🔮 Predicted Demand",
            f"{prediction:.0f} units"
        )

    else:

        st.warning(
            "Prediction could not be generated."
        )

    st.divider()

    # --------------------------------------------------
    # Inventory Decision
    # --------------------------------------------------

    st.subheader("📦 Inventory Decision")

    current_stock = None
    inventory_status = "No Inventory Data"

    if inventory_df is not None:

        # Identify inventory columns
        stock_column = None

        possible_stock_columns = [
            "stock_on_hand",
            "current_stock",
            "stock"
        ]

        for column in possible_stock_columns:

            if column in inventory_df.columns:
                stock_column = column
                break

        if stock_column is not None:

            inventory_match = inventory_df[
                (inventory_df["sku_id"] == selected_sku)
            ]

            if "store_id" in inventory_df.columns:

                inventory_match = inventory_match[
                    inventory_match["store_id"]
                    == selected_store
                ]

            if not inventory_match.empty:

                current_stock = inventory_match.iloc[0][
                    stock_column
                ]

        if (
            "inventory_status" in inventory_df.columns
        ):

            status_match = inventory_df[
                (inventory_df["sku_id"] == selected_sku)
            ]

            if "store_id" in inventory_df.columns:

                status_match = status_match[
                    status_match["store_id"]
                    == selected_store
                ]

            if not status_match.empty:

                inventory_status = status_match.iloc[0][
                    "inventory_status"
                ]

    # --------------------------------------------------
    # Display Inventory Information
    # --------------------------------------------------

    c1, c2 = st.columns(2)

    if current_stock is not None:

        c1.metric(
            "📦 Current Stock",
            f"{current_stock:.0f} units"
        )

    else:

        c1.metric(
            "📦 Current Stock",
            "Unavailable"
        )

    c2.metric(
        "⚠️ Inventory Status",
        inventory_status
    )

    # --------------------------------------------------
    # Recommendation
    # --------------------------------------------------

    st.subheader("💡 Recommendation")

    if prediction is not None and current_stock is not None:

        if current_stock <= prediction:

            reorder_quantity = max(
                0,
                int(round(prediction - current_stock))
            )

            st.error(
                "🔴 Stockout Risk"
            )

            st.write(
                f"Expected demand is approximately "
                f"**{prediction:.0f} units**, while current "
                f"stock is only **{current_stock:.0f} units**."
            )

            st.warning(
                f"Recommended reorder quantity: "
                f"**{reorder_quantity} units**"
            )

        elif current_stock <= prediction * 1.5:

            st.warning(
                "🟡 Low Stock"
            )

            st.write(
                "Inventory is above predicted demand, "
                "but the available stock buffer is limited."
            )

            st.info(
                "Consider monitoring this SKU closely."
            )

        else:

            st.success(
                "🟢 Healthy Inventory"
            )

            st.write(
                "Current inventory appears sufficient "
                "to cover predicted demand."
            )

    else:

        st.info(
            "Inventory data is unavailable for this "
            "SKU and Store combination."
        )