# 🔮 FORESIGHT
### AI-Powered Demand Forecasting & Inventory Intelligence Platform

FORESIGHT is a data-driven retail analytics and inventory intelligence platform designed to help businesses understand sales patterns, forecast product demand, monitor inventory levels, and make smarter replenishment decisions.

The platform combines machine learning, data analytics, and interactive visualizations to transform retail data into actionable business insights.

## 🚀 Project Objectives

- Analyze historical retail sales data.
- Forecast future product demand using Machine Learning.
- Identify low-stock and potential stockout situations.
- Generate inventory replenishment recommendations.
- Perform ABC–XYZ product classification.
- Provide interactive business intelligence dashboards.

## ✨ Key Features

### 1. Sales Analytics
- Daily sales trend analysis.
- Top-selling product identification.
- Category-wise revenue analysis.

### 2. Demand Forecasting
- Machine Learning-based demand prediction.
- Random Forest regression model.
- Historical versus predicted demand visualization.
- Model evaluation using MAE and RMSE.

### 3. Inventory Intelligence
- Inventory health monitoring.
- Low-stock identification.
- Stockout risk detection.
- Inventory status classification.

### 4. Recommendation Engine
- Automated inventory recommendations.
- Reorder suggestions for products at risk.
- Safety stock improvement recommendations.

### 5. ABC–XYZ Analysis
- ABC classification based on product value.
- XYZ classification based on demand variability.
- Product prioritization for inventory management.

### 6. Business Intelligence
- Revenue and sales KPIs.
- Store-wise and category-wise performance.
- Monthly revenue trends.
- Customer segmentation.
- Promotion performance analysis.

## 🛠️ Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Analysis | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Visualization | Plotly, Streamlit |
| Application Framework | Streamlit |
| Model Storage | Pickle |
| Development Tools | VS Code, Jupyter Notebook |
| Version Control | Git, GitHub |

## 📁 Project Structure

```text
FORESIGHT/
│
├── app/
│   ├── app.py
│   ├── overview.py
│   ├── sales.py
│   ├── inventory.py
│   ├── forecast.py
│   ├── recommendations.py
│   ├── business.py
│   └── utils.py
│
├── data/
│   ├── kaggle/
│   └── processed/
│
├── models/
│   └── demand_forecast_model.pkl
│
├── reports/
│
├── notebooks/
│   └── 01_eda.ipynb
│
├── src/
│   ├── inspect_kaggle.py
│   ├── kaggle_pipeline.py
│   ├── eda.py
│   ├── feature_engineering.py
│   ├── train_model.py
│   ├── inventory_analysis.py
│   ├── recommendation_engine.py
│   ├── abc_xyz_analysis.py
│   └── business_intelligence.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Shashikala-at/Project-FORESIGHT-AI-Powered-Demand-Inventory-Intelligence-Platform.git
```

### 2. Navigate to the Project

```bash
cd Project-FORESIGHT-AI-Powered-Demand-Inventory-Intelligence-Platform
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
streamlit run app/app.py
```

The application will open in your browser at:

`http://localhost:8501`

## 📊 Machine Learning Model

FORESIGHT uses a Random Forest Regressor to predict product demand based on engineered features from historical retail transactions.

**Model Evaluation (development dataset):**

| Metric | Result |
|---|---:|
| Training Samples | 240,000 |
| Testing Samples | 60,000 |
| MAE | 0.95 |
| RMSE | 1.17 |

The model was trained using a 300,000-row development sample of the retail transactions dataset.

## 📈 Application Modules

- **Overview:** Displays business KPIs and an overall inventory summary.
- **Sales Analytics:** Explores sales trends and product performance.
- **Inventory:** Monitors inventory conditions and stockout risks.
- **Forecast:** Predicts product demand.
- **Recommendations:** Provides inventory-related actions.
- **Business Intelligence:** Presents detailed business performance dashboards.

## ☁️ Deployment

The Streamlit application can be deployed using **Streamlit Community Cloud**.

1. Push the project to GitHub.
2. Connect your GitHub account to Streamlit Community Cloud.
3. Select the FORESIGHT repository.
4. Select the `main` branch.
5. Set the main file path to `app/app.py`.
6. Deploy the application.

## 📌 Future Enhancements

- Integrate real-time inventory updates.
- Improve forecasting with additional machine learning models.
- Add automated inventory alerts.
- Integrate cloud-based database storage.
- Enhance multi-store demand forecasting.

## 👩‍💻 Author

**Shashikala A T**
GitHub: [Shashikala-at](https://github.com/Shashikala-at)

---
