import streamlit as st
import pandas as pd

# --------------------------------------------------
# Page Config
# --------------------------------------------------

st.set_page_config(
    page_title="Risk Assessment",
    layout="wide"
)

# --------------------------------------------------
# Styling
# --------------------------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #1F2937;
}

.block-container {
    padding-top: 2rem;
    max-width: 1200px;
}

/* Typography */
h1, h2, h3 {
    color: #F9F8F6 !important;
}

p, label {
    color: #D1D5DB !important;
}

/* Cards */
.card {
    background-color: #374151;
    border: 1px solid #4B5563;
    border-radius: 16px;
    padding: 24px;
    margin-bottom: 20px;
}

/* Metrics */
div[data-testid="stMetric"] {
    background-color: #374151;
    border: 1px solid #4B5563;
    border-radius: 14px;
    padding: 15px;
}

div[data-testid="stMetricValue"] {
    color: #F9F8F6 !important;
}

div[data-testid="stMetricLabel"] {
    color: #D1D5DB !important;
}

/* Tables */
[data-testid="stTable"] {
    background-color: #374151;
    border-radius: 12px;
}

/* Progress Bar */
.stProgress > div > div > div > div {
    background-color: #C9B59C;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# Header
# --------------------------------------------------

st.title("Risk Assessment")

st.markdown("""
Mortality and persistency risk evaluation based on customer demographics,
health profile and insurance requirements.
""")

# --------------------------------------------------
# Check Customer Data
# --------------------------------------------------

if "customer_data" not in st.session_state:
    st.warning("Please complete the Customer Profile page first.")
    st.stop()

customer = st.session_state["customer_data"]

# --------------------------------------------------
# Extract Data
# --------------------------------------------------

age = customer["age"]
bmi = customer["bmi"]
annual_income = customer["annual_income"]
desired_coverage = customer["desired_coverage"]
policy_term = customer["policy_term"]
health_status = customer["health_status"]
occupation = customer["occupation"]
medical_condition = customer["medical_condition"]
smoker = customer["smoker"]

# --------------------------------------------------
# Mortality Risk
# --------------------------------------------------

mortality_score = 0

if age < 30:
    mortality_score += 10
elif age < 45:
    mortality_score += 25
elif age < 60:
    mortality_score += 45
else:
    mortality_score += 65

if bmi < 18.5:
    mortality_score += 10
elif bmi < 25:
    mortality_score += 0
elif bmi < 30:
    mortality_score += 10
else:
    mortality_score += 20

health_loading = {
    "Excellent": 0,
    "Good": 10,
    "Average": 20,
    "Poor": 35
}

mortality_score += health_loading.get(health_status, 0)

condition_loading = {
    "None": 0,
    "Diabetes": 10,
    "Hypertension": 10,
    "Asthma": 5,
    "Heart Disease": 25,
    "Cancer History": 30
}

mortality_score += condition_loading.get(
    medical_condition, 0
)

if smoker == "Yes":
    mortality_score += 20

mortality_score = min(100, mortality_score)

if mortality_score <= 25:
    mortality_category = "Low"
elif mortality_score <= 50:
    mortality_category = "Medium"
elif mortality_score <= 75:
    mortality_category = "High"
else:
    mortality_category = "Severe"

# --------------------------------------------------
# Persistency Risk
# --------------------------------------------------

persistency_score = 0

coverage_ratio = desired_coverage / annual_income

if coverage_ratio < 5:
    persistency_score += 10
elif coverage_ratio < 10:
    persistency_score += 20
elif coverage_ratio < 15:
    persistency_score += 35
else:
    persistency_score += 50

if policy_term < 15:
    persistency_score += 5
elif policy_term <= 25:
    persistency_score += 15
else:
    persistency_score += 25

persistency_score = min(100, persistency_score)

if persistency_score <= 25:
    persistency_category = "Low"
elif persistency_score <= 50:
    persistency_category = "Medium"
elif persistency_score <= 75:
    persistency_category = "High"
else:
    persistency_category = "Severe"

# --------------------------------------------------
# Save Results
# --------------------------------------------------

st.session_state["risk_results"] = {
    "mortality_score": mortality_score,
    "mortality_category": mortality_category,
    "persistency_score": persistency_score,
    "persistency_category": persistency_category
}

# --------------------------------------------------
# Risk Overview
# --------------------------------------------------

st.subheader("Risk Overview")

col1, col2 = st.columns(2)

with col1:

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.metric(
        "Mortality Risk Score",
        f"{mortality_score}/100"
    )

    st.metric(
        "Risk Category",
        mortality_category
    )

    st.progress(mortality_score / 100)

    st.markdown('</div>', unsafe_allow_html=True)

with col2:

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.metric(
        "Persistency Risk Score",
        f"{persistency_score}/100"
    )

    st.metric(
        "Risk Category",
        persistency_category
    )

    st.progress(persistency_score / 100)

    st.markdown('</div>', unsafe_allow_html=True)

# --------------------------------------------------
# Key Risk Drivers
# --------------------------------------------------

st.divider()

st.subheader("Key Risk Drivers")

risk_df = pd.DataFrame({
    "Factor": [
        "Age",
        "BMI",
        "Occupation",
        "Health Status",
        "Medical Condition",
        "Smoking Status",
        "Policy Term"
    ],
    "Value": [
        age,
        bmi,
        occupation,
        health_status,
        medical_condition,
        smoker,
        f"{policy_term} Years"
    ]
})

st.table(risk_df)

# --------------------------------------------------
# Assessment Summary
# --------------------------------------------------

st.divider()

st.subheader("Assessment Summary")

st.markdown(f"""
**Mortality Risk: {mortality_category}**

The customer's mortality score is **{mortality_score}/100** based on age,
BMI, health status, lifestyle and medical history.

**Persistency Risk: {persistency_category}**

The customer's persistency score is **{persistency_score}/100** based on
coverage affordability, policy duration and income profile.
""")

# --------------------------------------------------
# Recommendation
# --------------------------------------------------

st.divider()

st.info(
    "Continue to Insurance Recommendation to review suitable products, coverage recommendations and premium estimates."
)