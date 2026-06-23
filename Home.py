import streamlit as st

# --------------------------------------------------
# Page Config
# --------------------------------------------------

st.set_page_config(
    page_title="Life Insurance Advisory Agent",
    layout="wide"
)

# --------------------------------------------------
# Styling
# --------------------------------------------------

st.markdown("""
<style>

/* Main Background */
.stApp {
    background-color: #1F2937;
}

/* Main Content Area */
.block-container {
    padding-top: 3rem;
    padding-bottom: 2rem;
    max-width: 1200px;
}

/* Headings */
h1, h2, h3 {
    color: #F9F8F6 !important;
}

/* Paragraphs */
p, li {
    color: #D1D5DB !important;
}

/* Metric Cards */
div[data-testid="stMetric"] {
    background-color: #374151;
    border: 1px solid #4B5563;
    border-radius: 14px;
    padding: 18px;
}

/* Metric Values */
div[data-testid="stMetricValue"] {
    color: #F9F8F6 !important;
    font-weight: 700;
}

/* Metric Labels */
div[data-testid="stMetricLabel"] {
    color: #C9B59C !important;
}

/* Custom Cards */
.card {
    background-color: #374151;
    border: 1px solid #4B5563;
    border-radius: 16px;
    padding: 28px;
    min-height: 180px;
}

.card-title {
    color: #F9F8F6;
    font-size: 20px;
    font-weight: 600;
    margin-bottom: 12px;
}

.card-text {
    color: #D1D5DB;
    line-height: 1.8;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #111827;
}

section[data-testid="stSidebar"] * {
    color: #F9F8F6 !important;
}

/* Info Box */
div[data-baseweb="notification"] {
    background-color: #2D3748 !important;
    border: 1px solid #4B5563 !important;
    color: #F9F8F6 !important;
    border-radius: 12px;
}

</style>

""", unsafe_allow_html=True)

# --------------------------------------------------
# Hero Section
# --------------------------------------------------

st.title("Life Insurance Advisory Agent")

st.markdown(
    """
    A decision-support platform for mortality assessment,
    persistency analysis, coverage planning and insurance product recommendation.
    """
)

st.markdown("")

# --------------------------------------------------
# Metrics
# --------------------------------------------------

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Mortality Dataset", "Ready")

with col2:
    st.metric("Persistency Dataset", "Ready")

with col3:
    st.metric("Products", "25+")

with col4:
    st.metric("Models", "2")

st.markdown("<br>", unsafe_allow_html=True)

# --------------------------------------------------
# Core Modules
# --------------------------------------------------

st.subheader("Platform Modules")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="card">
        <div class="card-title">
        Customer Risk Assessment
        </div>
        <div class="card-text">
        Evaluate mortality and persistency risk using customer demographics,
        health indicators and financial information.
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card">
        <div class="card-title">
        Insurance Recommendation
        </div>
        <div class="card-text">
        Recommend suitable products, coverage levels and premium estimates
        using actuarial and business rules.
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

col3, col4 = st.columns(2)

with col3:
    st.markdown("""
    <div class="card">
        <div class="card-title">
        Explainable Decisions
        </div>
        <div class="card-text">
        Every recommendation is supported by transparent risk factors and
        underwriting logic.
        </div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="card">
        <div class="card-title">
        Advisory Report
        </div>
        <div class="card-text">
        Generate a structured insurance advisory report summarizing customer
        risk and recommendations.
        </div>
    </div>
    """, unsafe_allow_html=True)

# --------------------------------------------------
# Call To Action
# --------------------------------------------------

st.markdown("<br><br>", unsafe_allow_html=True)

st.info(
    "Begin by opening Customer Profile from the sidebar to start a new assessment."
)