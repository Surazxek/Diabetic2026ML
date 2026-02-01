import streamlit as st
import requests

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="Diabetes Readmission Prediction",
    page_icon="🩺",
    layout="centered"
)

st.title("Diabetes Readmission Prediction")
st.write("Predict the risk of hospital readmission for diabetic patients.")

# -----------------------------
# INPUT FIELDS
# -----------------------------

# IMPORTANT: age labels MUST match training data exactly
age = st.selectbox(
    "Age Group",
    [
        "[0-10]", "[10-20]", "[20-30]", "[30-40]",
        "[40-50]", "[50-60]", "[60-70]", "[70-80]", "[80-90]"
    ]
)

time_in_hospital = st.slider(
    "Time in Hospital (days)",
    min_value=1,
    max_value=14,
    value=5
)

num_medications = st.slider(
    "Number of Medications",
    min_value=1,
    max_value=50,
    value=10
)

# (Optional but recommended extra features)
num_lab_procedures = st.slider(
    "Number of Lab Procedures",
    min_value=1,
    max_value=100,
    value=40
)

num_procedures = st.slider(
    "Number of Procedures",
    min_value=0,
    max_value=10,
    value=1
)

num_emergency = st.slider(
    "Number of Emergency Visits",
    min_value=0,
    max_value=10,
    value=0
)

num_inpatient = st.slider(
    "Number of Inpatient Visits",
    min_value=0,
    max_value=10,
    value=0
)

number_diagnoses = st.slider(
    "Number of Diagnoses",
    min_value=1,
    max_value=20,
    value=5
)

# -----------------------------
# PREDICT BUTTON
# -----------------------------

if st.button("Predict Readmission Risk"):
    payload = {
        "age": age,
        "time_in_hospital": time_in_hospital,
        "num_medications": num_medications,
        "num_lab_procedures": num_lab_procedures,
        "num_procedures": num_procedures,
        "num_emergency": num_emergency,
        "num_inpatient": num_inpatient,
        "number_diagnoses": number_diagnoses
    }

    try:
        response = requests.post(
            "http://127.0.0.1:8000/predict",
            json=payload,
            timeout=10
        )

        if response.status_code == 200:
            result = response.json()

            prediction = result["prediction"]
            confidence = result["confidence"]

            # -----------------------------
            # DISPLAY RESULT
            # -----------------------------
            if prediction == "<30":
                st.error(f"🔴 High Risk: Readmitted within 30 days")
            elif prediction == ">30":
                st.warning(f"🟠 Medium Risk: Readmitted after 30 days")
            else:
                st.success(f"🟢 Low Risk: No Readmission")

            st.info(f"Model Confidence: {confidence}")

        else:
            st.error("❌ API Error: Unable to get prediction")

    except Exception as e:
        st.error(f"❌ Connection Error: {e}")

# -----------------------------
# FOOTER
# -----------------------------
st.markdown("---")
st.caption("⚠️ This tool is for educational purposes only and not for clinical use.")



##  Run command =>  streamlit run app.py