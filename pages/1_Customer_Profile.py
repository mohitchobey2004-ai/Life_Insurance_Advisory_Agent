import streamlit as st

# --------------------------------------------------
# Page Config
# --------------------------------------------------

st.set_page_config(
    page_title="Customer Profile",
    layout="wide"
)

# --------------------------------------------------
# Custom Styling
# --------------------------------------------------

st.markdown("""
<style>

/* Background */
.stApp {
    background-color: #1F2937;
}

/* Main Container */
.block-container {
    padding-top: 2rem;
    max-width: 1200px;
}

/* Typography */
h1, h2, h3, h4 {
    color: #F9F8F6 !important;
}

p {
    color: #D1D5DB !important;
}

/* Section Card */
.section-card {
    background-color: #374151;
    border: 1px solid #4B5563;
    border-radius: 16px;
    padding: 20px;
    margin-bottom: 25px;
}

/* Number Input */
.stNumberInput input {
    border-radius: 10px;
}

/* Button */
.stButton > button {
    background-color: #C9B59C;
    color: #111827;
    border-radius: 10px;
    border: none;
    font-weight: 600;
    height: 3rem;
}

.stButton > button:hover {
    background-color: #D9CFC7;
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

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #111827;
}

section[data-testid="stSidebar"] * {
    color: #F9F8F6 !important;
}

</style>
""", unsafe_allow_html=True)
# --------------------------------------------------
# Header
# --------------------------------------------------

st.title("Customer Profile")

st.markdown("""
<div class="section-card">
<h4>Customer Information</h4>
<p>
Enter customer details to perform mortality assessment,
persistency analysis and insurance recommendation.
</p>
</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# Form
# --------------------------------------------------

with st.form("customer_form"):

    # --------------------------
    # Personal Information
    # --------------------------

    st.subheader("Personal Information")

    col1, col2 = st.columns(2)

    with col1:
        age = st.number_input(
            "Age",
            min_value=18,
            max_value=80,
            value=35
        )

        gender = st.selectbox(
            "Gender",
            ["Male", "Female"]
        )

    with col2:
        height_cm = st.number_input(
            "Height (cm)",
            min_value=100,
            max_value=250,
            value=175
        )

        weight_kg = st.number_input(
            "Weight (kg)",
            min_value=30,
            max_value=200,
            value=78
        )

    st.divider()

    # --------------------------
    # Financial Information
    # --------------------------

    st.subheader("Financial Information")

    col3, col4 = st.columns(2)

    with col3:
        annual_income = st.number_input(
            "Annual Income (₹)",
            min_value=100000,
            value=1200000,
            step=50000
        )

    with col4:
        dependents = st.number_input(
            "Number of Dependents",
            min_value=0,
            max_value=10,
            value=2
        )

    st.divider()

    # --------------------------
    # Health Information
    # --------------------------

    st.subheader("Health Information")

    col5, col6 = st.columns(2)

    with col5:
        occupation = st.selectbox(
            "Occupation",
            [
                "Software Engineer",
                "Teacher",
                "Accountant",
                "Doctor",
                "Nurse",
                "Driver",
                "Police Officer",
                "Construction Worker",
                "Pilot",
                "Miner"
            ]
        )

        smoker = st.selectbox(
            "Smoking Status",
            ["No", "Yes"]
        )

    with col6:
        health_status = st.selectbox(
            "Health Status",
            [
                "Excellent",
                "Good",
                "Average",
                "Poor"
            ]
        )

        medical_condition = st.selectbox(
            "Medical Condition",
            [
                "None",
                "Diabetes",
                "Hypertension",
                "Asthma",
                "Heart Disease",
                "Cancer History"
            ]
        )

    st.divider()

    # --------------------------
    # Coverage Requirements
    # --------------------------

    st.subheader("Coverage Requirements")

    col7, col8 = st.columns(2)

    with col7:
        desired_coverage = st.number_input(
            "Desired Coverage (₹)",
            min_value=100000,
            value=10000000,
            step=100000
        )

    with col8:
        policy_term = st.slider(
            "Policy Term (Years)",
            5,
            40,
            20
        )

    payment_frequency = st.selectbox(
        "Payment Frequency",
        [
            "Monthly",
            "Quarterly",
            "Half-Yearly",
            "Annual"
        ]
    )

    st.markdown("<br>", unsafe_allow_html=True)

    submitted = st.form_submit_button(
        "Generate Risk Assessment",
        use_container_width=True
    )

# --------------------------------------------------
# After Submission
# --------------------------------------------------

if submitted:

    bmi = round(weight_kg / ((height_cm / 100) ** 2), 2)

    st.session_state["customer_data"] = {
        "age": age,
        "gender": gender,
        "annual_income": annual_income,
        "height_cm": height_cm,
        "weight_kg": weight_kg,
        "bmi": bmi,
        "occupation": occupation,
        "health_status": health_status,
        "medical_condition": medical_condition,
        "smoker": smoker,
        "dependents": dependents,
        "desired_coverage": desired_coverage,
        "policy_term": policy_term,
        "payment_frequency": payment_frequency
    }

    st.success(
        "Customer profile captured successfully. Continue to Risk Assessment."
    )

    st.subheader("Customer Summary")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Age", age)

    with col2:
        st.metric("BMI", bmi)

    with col3:
        st.metric(
            "Annual Income",
            f"₹{annual_income/100000:.1f} L"
        )

    with col4:
        st.metric(
            "Coverage Requested",
            f"₹{desired_coverage/10000000:.1f} Cr"
        )

    st.info(
        "Proceed to the Risk Assessment page using the sidebar."
    )