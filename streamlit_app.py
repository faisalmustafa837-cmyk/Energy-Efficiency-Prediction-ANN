
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path
from tensorflow.keras.models import load_model

st.set_page_config(
    page_title="Energy Efficiency Predictor",
    page_icon="🏠"
)

st.title("🏠 Energy Efficiency Prediction System")
st.subheader("ANN-Based Heating Load Prediction")

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "artifacts" / "best_heating_load_model.keras"
PREPROCESSOR_PATH = BASE_DIR / "artifacts" / "preprocessor.joblib"

@st.cache_resource
def load_assets():
    model = load_model(MODEL_PATH, compile=False)
    preprocessor = joblib.load(PREPROCESSOR_PATH)
    return model, preprocessor

try:
    model, preprocessor = load_assets()
    st.success("Model Loaded Successfully!")

except Exception as e:
    st.error(f"Model loading error: {e}")
    st.stop()

st.header("Enter Building Information")

with st.form("prediction_form"):

    x1 = st.number_input("X1 - Relative Compactness", value=0.98)
    x2 = st.number_input("X2 - Surface Area", value=514.5)
    x3 = st.number_input("X3 - Wall Area", value=294.0)
    x4 = st.number_input("X4 - Roof Area", value=110.25)
    x5 = st.number_input("X5 - Overall Height", value=7.0)
    x6 = st.selectbox("X6 - Orientation", [2, 3, 4, 5])
    x7 = st.number_input("X7 - Glazing Area", value=0.0)
    x8 = st.selectbox("X8 - Glazing Area Distribution", [0, 1, 2, 3, 4, 5])

    submitted = st.form_submit_button("Predict Heating Load")

if submitted:

    input_data = pd.DataFrame([{
        "X1": x1, "X2": x2, "X3": x3, "X4": x4,
        "X5": x5, "X6": x6, "X7": x7, "X8": x8
    }])

    try:
        processed_data = preprocessor.transform(input_data)
        prediction = model.predict(processed_data, verbose=0)

        st.success("Prediction Successful!")

        st.metric(
            "Predicted Heating Load",
            f"{float(prediction[0][0]):.2f}"
        )

    except Exception as e:
        st.error(f"Prediction error: {e}")

st.divider()
st.caption("Developed using Artificial Neural Networks, TensorFlow and Streamlit.")
