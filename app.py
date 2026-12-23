import streamlit as st
import pandas as pd
import joblib
import json
from pathlib import Path
from datetime import datetime

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Dynamic Pricing Engine",
    page_icon="💰",
    layout="wide"
)

# =====================================
# LOAD MACHINE LEARNING MODEL
# =====================================

@st.cache_resource
def load_model():
    model_path = Path(__file__).with_name("pricing_model.pkl")
    return joblib.load(model_path)

model = load_model()

# =====================================
# PERMANENT HISTORY STORAGE
# =====================================

HISTORY_FILE = Path(__file__).with_name("price_history.json")

def load_history():
    if HISTORY_FILE.exists():
        try:
            with open(HISTORY_FILE, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []
    return []

def save_history(history):
    with open(HISTORY_FILE, "w") as file:
        json.dump(history, file, indent=4)

if "history" not in st.session_state:
    st.session_state.history = load_history()

# =====================================
# CUSTOM CSS
# =====================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #10172a, #243b55);
    color: white;
}

h1, h2, h3, p, label {
    color: white !important;
}

div[data-testid="stMetric"] {
    background: #1e293b;
    padding: 20px;
    border-radius: 12px;
}

div[data-testid="stMetricValue"] {
    color: #38bdf8;
}

.stButton button {
    background-color: #2563eb;
    color: white;
    border-radius: 8px;
}

</style>
""", unsafe_allow_html=True)

# =====================================
# TITLE
# =====================================

st.title("💰 Dynamic Pricing Engine")
st.caption("AI-Based Product Price Recommendation System")

# =====================================
# SIDEBAR NAVIGATION
# =====================================

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Price Prediction",
        "Price History",
        "About"
    ]
)

# =====================================
# DASHBOARD
# =====================================

if page == "Dashboard":

    st.header("📊 Dashboard")

    history = st.session_state.history
    total = len(history)

    if total > 0:

        history_df = pd.DataFrame(history)

        avg_price = history_df["Recommended Price"].mean()
        avg_change = history_df["Price Change (%)"].mean()

    else:
        avg_price = 0
        avg_change = 0

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Predictions", total)

    col2.metric(
        "Average Recommended Price",
        f"₹{avg_price:,.2f}"
    )

    col3.metric(
        "Average Price Change",
        f"{avg_change:.2f}%"
    )

    st.divider()

    st.subheader("📈 Product Price Comparison")

    if total > 0:

        chart_data = pd.DataFrame(history)

        st.bar_chart(
            chart_data.set_index("Product")[
                ["Base Price", "Recommended Price"]
            ]
        )

        st.subheader("Recent Predictions")

        st.dataframe(
            chart_data,
            use_container_width=True
        )

    else:

        st.info(
            "No predictions available. "
            "Go to Price Prediction to get started."
        )

# =====================================
# PRICE PREDICTION
# =====================================

elif page == "Price Prediction":

    st.header("🚀 Product Price Prediction")

    product = st.text_input(
        "Product Name",
        "Laptop"
    )

    col1, col2 = st.columns(2)

    with col1:

        base_price = st.number_input(
            "Base Price (₹)",
            min_value=100,
            max_value=2000,
            value=1000
        )

        demand = st.slider(
            "Product Demand",
            min_value=10,
            max_value=99,
            value=70
        )

    with col2:

        stock = st.number_input(
            "Available Stock",
            min_value=5,
            max_value=200,
            value=50
        )

        competitor = st.number_input(
            "Competitor Price (₹)",
            min_value=100,
            max_value=2000,
            value=1100
        )

    if st.button("🚀 Calculate Recommended Price"):

        if not product.strip():

            st.error("Please enter a product name.")

        else:

            input_data = pd.DataFrame(
                [[demand, stock, competitor, base_price]],
                columns=[
                    "Demand",
                    "Stock",
                    "Competitor_Price",
                    "Base_Price"
                ]
            )

            recommended_price = float(
                model.predict(input_data)[0]
            )

            difference = recommended_price - base_price

            percentage = (
                difference / base_price
            ) * 100

            st.success(
                "Price Recommendation Generated Successfully!"
            )

            st.subheader(f"Product: {product}")

            c1, c2, c3 = st.columns(3)

            c1.metric(
                "Base Price",
                f"₹{base_price:,.2f}"
            )

            c2.metric(
                "Recommended Price",
                f"₹{recommended_price:,.2f}",
                f"{percentage:.2f}%"
            )

            c3.metric(
                "Price Difference",
                f"₹{difference:,.2f}"
            )

            if difference > 0:
                st.info("📈 Recommended price is higher than base price.")

            elif difference < 0:
                st.warning("📉 Recommended price is lower than base price.")

            else:
                st.info("Recommended price is equal to base price.")

            # SAVE PREDICTION PERMANENTLY

            new_record = {
                "Date": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
                "Product": product,
                "Base Price": base_price,
                "Demand": demand,
                "Stock": stock,
                "Competitor Price": competitor,
                "Recommended Price": round(recommended_price, 2),
                "Price Change (%)": round(percentage, 2)
            }

            st.session_state.history.append(new_record)

            save_history(st.session_state.history)

            st.success("Prediction saved permanently in Price History!")

# =====================================
# PRICE HISTORY
# =====================================

elif page == "Price History":

    st.header("📋 Price Prediction History")

    history = st.session_state.history

    if history:

        history_df = pd.DataFrame(history)

        st.dataframe(
            history_df,
            use_container_width=True
        )

        csv = history_df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="📥 Download CSV Report",
            data=csv,
            file_name="pricing_history.csv",
            mime="text/csv"
        )

        if st.button("🗑️ Clear History"):

            st.session_state.history = []

            save_history([])

            st.success("Price history cleared successfully!")

            st.rerun()

    else:

        st.info("No price history available yet.")

# =====================================
# ABOUT PROJECT
# =====================================

elif page == "About":

    st.header("ℹ️ About Dynamic Pricing Engine")

    st.write("""
    Dynamic Pricing Engine is a Machine Learning based
    product price recommendation project.

    The system recommends product prices based on:

    - Product Demand
    - Available Stock
    - Competitor Price
    - Base Price

    Technologies Used:

    - Python
    - Streamlit
    - Pandas
    - Scikit-learn
    - Random Forest Regression
    - Joblib
    - JSON
    """)

    st.info(
        "This academic project uses synthetic training data "
        "for demonstration purposes."
    )

# =====================================
# FOOTER
# =====================================

st.divider()

st.caption(
    "Dynamic Pricing Engine | Machine Learning Project"
)