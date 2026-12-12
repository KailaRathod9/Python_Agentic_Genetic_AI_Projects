import streamlit as st
import pandas as pd
import pickle
import os


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="House Price Predictor",
    page_icon="🏠",
    layout="wide"
)


# ============================================================
# LOAD PKL MODEL
# ============================================================

MODEL_FILE = "house_price_model.pkl"

if not os.path.exists(MODEL_FILE):

    st.error("❌ house_price_model.pkl file not found.")

    st.info(
        "Please run main.py first so that "
        "house_price_model.pkl is created."
    )

    st.stop()


try:

    with open(MODEL_FILE, "rb") as file:
        model = pickle.load(file)

except Exception as e:

    st.error(
        f"❌ Error loading house_price_model.pkl: {e}"
    )

    st.stop()


# ============================================================
# APPLICATION TITLE
# ============================================================

st.title("🏠 House Price Predictor")

st.subheader(
    "Machine Learning Based House Price Prediction"
)

st.write(
    "Enter the property details below and click "
    "**Predict House Price**."
)


st.divider()


# ============================================================
# MODEL INFORMATION
# ============================================================

st.header("🤖 Model Information")

col1, col2, col3 = st.columns(3)

with col1:

    st.info(
        """
        **Algorithm**

        Linear Regression
        """
    )


with col2:

    st.success(
        """
        **Model File**

        house_price_model.pkl
        """
    )


with col3:

    st.warning(
        """
        **Prediction**

        Real-Time
        """
    )


st.divider()


# ============================================================
# HOUSE DETAILS
# ============================================================

st.header("🏡 Enter House Details")


# ============================================================
# AREA
# ============================================================

area = st.number_input(
    "📐 Area (Square Feet)",
    min_value=100,
    max_value=100000,
    value=7000,
    step=100
)


# ============================================================
# BEDROOMS
# ============================================================

bedrooms = st.number_input(
    "🛏️ Number of Bedrooms",
    min_value=1,
    max_value=50,
    value=8,
    step=1
)


# ============================================================
# BATHROOMS
# ============================================================

bathrooms = st.number_input(
    "🛁 Number of Bathrooms",
    min_value=1,
    max_value=50,
    value=8,
    step=1
)


# ============================================================
# PROPERTY AGE
# ============================================================

age = st.number_input(
    "📅 Property Age (Years)",
    min_value=0,
    max_value=200,
    value=1,
    step=1
)


st.divider()


# ============================================================
# PREDICTION BUTTON
# ============================================================

predict = st.button(
    "🔮 Predict House Price",
    use_container_width=True
)


# ============================================================
# PREDICTION
# ============================================================

if predict:

    try:

        # ----------------------------------------------------
        # CREATE INPUT DATAFRAME
        # ----------------------------------------------------

        new_house = pd.DataFrame(
            {
                "area": [area],
                "bedrooms": [bedrooms],
                "bathrooms": [bathrooms],
                "age": [age]
            }
        )


        # ----------------------------------------------------
        # PREDICT PRICE
        # ----------------------------------------------------

        predicted_price = model.predict(
            new_house
        )[0]


        # ----------------------------------------------------
        # DISPLAY RESULT
        # ----------------------------------------------------

        st.divider()

        st.header("💰 Prediction Result")


        st.success(
            "House price prediction completed successfully!"
        )


        # Large native Streamlit metric
        st.metric(
            label="🏠 Estimated House Price",
            value=f"₹ {predicted_price:,.2f}"
        )


        # ----------------------------------------------------
        # PROPERTY SUMMARY
        # ----------------------------------------------------

        st.subheader("📋 Property Summary")


        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "📐 Area",
                f"{area:,} sq ft"
            )

            st.metric(
                "🛏️ Bedrooms",
                bedrooms
            )


        with col2:

            st.metric(
                "🛁 Bathrooms",
                bathrooms
            )

            st.metric(
                "📅 Property Age",
                f"{age} years"
            )


        # ----------------------------------------------------
        # MODEL INPUT
        # ----------------------------------------------------

        st.subheader(
            "🔍 Data Sent to Machine Learning Model"
        )


        st.dataframe(
            new_house,
            use_container_width=True,
            hide_index=True
        )


    except Exception as e:

        st.error(
            f"❌ Prediction failed: {e}"
        )


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.title("🏠 House Price ML")

    st.write(
        "This application uses your trained "
        "Linear Regression model."
    )

    st.divider()

    st.subheader("📊 Input Features")

    st.write("📐 Area")

    st.write("🛏️ Bedrooms")

    st.write("🛁 Bathrooms")

    st.write("📅 Property Age")

    st.divider()

    st.subheader("🤖 Model")

    st.write(
        "Linear Regression"
    )

    st.write(
        "house_price_model.pkl"
    )

    st.success(
        "✅ Model Loaded"
    )


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "🏠 House Price Prediction System | "
    "Python + Pandas + Scikit-learn + Streamlit"
)