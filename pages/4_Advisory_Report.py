import streamlit as st
from datetime import datetime

# --------------------------------------------------
# Page Config
# --------------------------------------------------

st.set_page_config(
    page_title="Advisory Report",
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
    margin-bottom:8px;
}

.metric-value{
    color:#F9F8F6;
    font-size:26px;
    font-weight:700;
}

.summary-label{
    color:#9CA3AF;
    font-size:14px;
}

.summary-value{
    color:#F9F8F6;
    font-size:17px;
    margin-bottom:14px;
}

.stDownloadButton button{
    background:#C9B59C;
    color:#111827;
    border:none;
    border-radius:10px;
    font-weight:600;
}

.stDownloadButton button:hover{
    background:#D9CFC7;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# Validation
# --------------------------------------------------

required_keys = [
    "customer_data",
    "risk_results",
    "recommendation"
]

for key in required_keys:
    if key not in st.session_state:
        st.warning("Please complete all previous steps first.")
        st.stop()

customer = st.session_state["customer_data"]
risk = st.session_state["risk_results"]
recommendation = st.session_state["recommendation"]

# --------------------------------------------------
# Header
# --------------------------------------------------

st.title("Life Insurance Advisory Report")

st.markdown("""
Final customer assessment including risk evaluation,
coverage recommendation and premium estimate.
""")

# --------------------------------------------------
# Executive Summary
# --------------------------------------------------

st.subheader("Executive Summary")

st.markdown(f"""
<div class="card">

<div class="metric-title">Recommended Product</div>
<div class="metric-value">{recommendation['product']}</div>

<br>

<div class="metric-title">Recommended Coverage</div>
<div class="metric-value">₹ {recommendation['recommended_coverage']:,.0f}</div>

<br>

<div class="metric-title">Estimated Annual Premium</div>
<div class="metric-value">₹ {recommendation['annual_premium']:,.0f}</div>

</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# Customer Summary
# --------------------------------------------------

st.subheader("Customer Summary")

col1, col2 = st.columns(2)

with col1:
    st.markdown(f"""
    <div class="card">
        <div class="summary-label">Age</div>
        <div class="summary-value">{customer['age']}</div>

        <div class="summary-label">Gender</div>
        <div class="summary-value">{customer['gender']}</div>

        <div class="summary-label">Occupation</div>
        <div class="summary-value">{customer['occupation']}</div>

        <div class="summary-label">Health Status</div>
        <div class="summary-value">{customer['health_status']}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="card">
        <div class="summary-label">Annual Income</div>
        <div class="summary-value">₹ {customer['annual_income']:,.0f}</div>

        <div class="summary-label">Dependents</div>
        <div class="summary-value">{customer['dependents']}</div>

        <div class="summary-label">Policy Term</div>
        <div class="summary-value">{customer['policy_term']} Years</div>

        <div class="summary-label">BMI</div>
        <div class="summary-value">{customer['bmi']}</div>
    </div>
    """, unsafe_allow_html=True)

# --------------------------------------------------
# Risk Summary
# --------------------------------------------------

st.subheader("Risk Assessment Summary")

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Mortality Risk Score",
        risk["mortality_score"]
    )

    st.metric(
        "Mortality Category",
        risk["mortality_category"]
    )

with col2:
    st.metric(
        "Persistency Risk Score",
        risk["persistency_score"]
    )

    st.metric(
        "Persistency Category",
        risk["persistency_category"]
    )

# --------------------------------------------------
# Product Recommendation
# --------------------------------------------------

st.subheader("Recommended Insurance Solution")

st.markdown(f"""
<div class="card">

<div class="summary-label">Product</div>
<div class="summary-value">{recommendation['product']}</div>

<div class="summary-label">Product Type</div>
<div class="summary-value">{recommendation['product_type']}</div>

<div class="summary-label">Recommended Coverage</div>
<div class="summary-value">₹ {recommendation['recommended_coverage']:,.0f}</div>

<div class="summary-label">Estimated Annual Premium</div>
<div class="summary-value">₹ {recommendation['annual_premium']:,.0f}</div>

</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# Advisory Narrative
# --------------------------------------------------

st.subheader("Advisory Commentary")

st.markdown(f"""
<div class="card">

<p>
The customer was evaluated using mortality and persistency
risk assessment models. Based on the submitted demographic,
financial and health information, the customer falls into the
<b>{risk['mortality_category']}</b> mortality risk category and
<b>{risk['persistency_category']}</b> persistency risk category.
</p>

<p>
The recommended insurance solution is
<b>{recommendation['product']}</b>,
which provides an appropriate balance between protection needs,
affordability and long-term policy sustainability.
</p>

<p>
A recommended coverage amount of
<b>₹ {recommendation['recommended_coverage']:,.0f}</b>
has been identified based on income replacement principles,
financial obligations and dependent responsibilities.
</p>

<p>
The estimated annual premium is
<b>₹ {recommendation['annual_premium']:,.0f}</b>.
Actual premiums may vary depending on underwriting requirements
and insurer-specific pricing assumptions.
</p>

</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# Download Report
# --------------------------------------------------

report_text = f"""
LIFE INSURANCE ADVISORY REPORT
Generated: {datetime.now().strftime('%d-%m-%Y %H:%M')}

--------------------------------------------------
CUSTOMER SUMMARY
--------------------------------------------------

Age: {customer['age']}
Gender: {customer['gender']}
Occupation: {customer['occupation']}
Health Status: {customer['health_status']}

Annual Income: ₹{customer['annual_income']:,.0f}
Dependents: {customer['dependents']}
Policy Term: {customer['policy_term']} Years
BMI: {customer['bmi']}

--------------------------------------------------
RISK ASSESSMENT
--------------------------------------------------

Mortality Score: {risk['mortality_score']}
Mortality Category: {risk['mortality_category']}

Persistency Score: {risk['persistency_score']}
Persistency Category: {risk['persistency_category']}

--------------------------------------------------
RECOMMENDATION
--------------------------------------------------

Product: {recommendation['product']}
Product Type: {recommendation['product_type']}

Coverage: ₹{recommendation['recommended_coverage']:,.0f}

Estimated Annual Premium:
₹{recommendation['annual_premium']:,.0f}

--------------------------------------------------
END OF REPORT
--------------------------------------------------
"""

st.download_button(
    label="Download Advisory Report",
    data=report_text,
    file_name="Life_Insurance_Advisory_Report.txt",
    mime="text/plain"
)