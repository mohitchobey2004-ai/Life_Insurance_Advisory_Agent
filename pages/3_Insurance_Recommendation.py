import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Insurance Recommendation",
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

h1,h2,h3,h4{
    color:#F9F8F6 !important;
}

p,label{
    color:#D1D5DB !important;
}

.card{
    background:#374151;
    border:1px solid #4B5563;
    border-radius:16px;
    padding:24px;
    margin-bottom:20px;
}

.metric-title{
    color:#9CA3AF;
    font-size:14px;
}

.metric-value{
    color:#F9F8F6;
    font-size:28px;
    font-weight:700;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# Validation
# --------------------------------------------------

if "customer_data" not in st.session_state:
    st.warning("Please complete Customer Profile first.")
    st.stop()

if "risk_results" not in st.session_state:
    st.warning("Please complete Risk Assessment first.")
    st.stop()

customer = st.session_state["customer_data"]
risk = st.session_state["risk_results"]

# --------------------------------------------------
# Inputs
# --------------------------------------------------

income = customer["annual_income"]
coverage_requested = customer["desired_coverage"]
dependents = customer["dependents"]

mortality_score = risk["mortality_score"]
persistency_score = risk["persistency_score"]

# --------------------------------------------------
# Coverage Recommendation
# --------------------------------------------------

recommended_coverage = income * 10

if dependents >= 3:
    recommended_coverage *= 1.2

recommended_coverage = round(recommended_coverage)

# --------------------------------------------------
# Product Logic
# --------------------------------------------------

if mortality_score <= 40 and persistency_score <= 40:
    product = "Premium Protect"
    product_type = "Premium Term Insurance"

elif mortality_score <= 60 and persistency_score <= 60:
    product = "Secure Term Plus"
    product_type = "Balanced Protection Plan"

else:
    product = "Essential Term"
    product_type = "Budget Protection Plan"

# --------------------------------------------------
# Premium
# --------------------------------------------------

base_rate = 0.01

if mortality_score > 50:
    base_rate += 0.005

if mortality_score > 75:
    base_rate += 0.005

annual_premium = round(recommended_coverage * base_rate)

# --------------------------------------------------
# Save
# --------------------------------------------------

st.session_state["recommendation"] = {
    "product": product,
    "product_type": product_type,
    "recommended_coverage": recommended_coverage,
    "annual_premium": annual_premium
}

# --------------------------------------------------
# Header
# --------------------------------------------------

st.title("Insurance Recommendation")

st.markdown("""
Product, coverage and premium recommendations based on the customer's risk profile and insurance requirements.
""")

# --------------------------------------------------
# Recommendation Card
# --------------------------------------------------

st.markdown(f"""
<div class="card">

<div class="metric-title">Recommended Product</div>
<div class="metric-value">{product}</div>

<br>

<div class="metric-title">Product Type</div>
<div class="metric-value">{product_type}</div>

<br>

<div class="metric-title">Recommended Coverage</div>
<div class="metric-value">₹ {recommended_coverage:,.0f}</div>

<br>

<div class="metric-title">Estimated Annual Premium</div>
<div class="metric-value">₹ {annual_premium:,.0f}</div>

</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# Coverage Analysis
# --------------------------------------------------

st.subheader("Coverage Analysis")

coverage_df = pd.DataFrame({
    "Metric":[
        "Requested Coverage",
        "Recommended Coverage",
        "Annual Income",
        "Dependents"
    ],
    "Value":[
        f"₹{coverage_requested:,.0f}",
        f"₹{recommended_coverage:,.0f}",
        f"₹{income:,.0f}",
        dependents
    ]
})

st.table(coverage_df)

# --------------------------------------------------
# Recommendation Drivers
# --------------------------------------------------

st.subheader("Recommendation Drivers")

drivers = []

if mortality_score > 40:
    drivers.append(
        "Mortality risk requires moderate underwriting consideration."
    )

if dependents > 0:
    drivers.append(
        "Coverage increased to support dependent obligations."
    )

drivers.append(
    "Coverage recommendation follows income replacement methodology."
)

drivers.append(
    "Product selected to balance affordability and protection."
)

for d in drivers:
    st.markdown(f"- {d}")

# --------------------------------------------------
# Product Features
# --------------------------------------------------

st.subheader("Product Features")

feature_df = pd.DataFrame({
    "Feature":[
        "Product Type",
        "Coverage",
        "Premium",
        "Risk Level"
    ],
    "Details":[
        product_type,
        f"₹{recommended_coverage:,.0f}",
        f"₹{annual_premium:,.0f}",
        risk["mortality_category"]
    ]
})

st.table(feature_df)

# --------------------------------------------------
# Next Step
# --------------------------------------------------

st.info(
    "Continue to Advisory Report to generate the final customer recommendation report."
)