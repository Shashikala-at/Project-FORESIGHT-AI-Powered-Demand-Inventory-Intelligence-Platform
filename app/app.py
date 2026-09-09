import streamlit as st

st.set_page_config(
    page_title="FORESIGHT",
    page_icon="📦",
    layout="wide"
)

st.title("📦 FORESIGHT")
st.subheader("AI-Powered Demand & Inventory Intelligence Platform")

st.markdown("---")

st.markdown("""
### Welcome to FORESIGHT

FORESIGHT is an AI-powered retail analytics platform that helps organizations:

- 📈 Forecast product demand
- 📦 Monitor inventory health
- ⚠ Detect stockout risks
- 💡 Generate inventory recommendations
- 📊 Visualize business insights

Use the sidebar to navigate through different modules.
""")

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Module",
    [
        "Overview",
        "Sales Analytics",
        "Inventory",
        "Forecast",
        "Recommendations",
        "Business Intelligence"
    ]
)

if page == "Overview":
    import overview
    overview.show()

elif page == "Sales Analytics":
    import sales
    sales.show()

elif page == "Inventory":
    import inventory
    inventory.show()

elif page == "Forecast":
    import forecast
    forecast.show()

elif page == "Recommendations":
    import recommendations
    recommendations.show()

elif page == "Business Intelligence":
    import business
    business.show()