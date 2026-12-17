import streamlit as st

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="AI Blood Bank",
    page_icon="🩸",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =====================================================
# WEBSITE THEME
# =====================================================

st.markdown("""
<style>

#MainMenu {
    visibility: hidden;
}

header {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

/* Hide sidebar */
[data-testid="stSidebar"] {
    display: none;
}

/* Main background */
.stApp {
    background-color: #fff7f7;
}

/* Main container */
.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Main headings */
h1 {
    color: #991b1b !important;
    font-weight: 800 !important;
}

h2 {
    color: #991b1b !important;
}

h3 {
    color: #7f1d1d !important;
}

/* Buttons */
.stButton > button {
    background-color: #dc2626;
    color: white;
    border: none;
    border-radius: 12px;
    padding: 12px 20px;
    font-weight: 700;
    font-size: 16px;
}

.stButton > button:hover {
    background-color: #991b1b;
    color: white;
}

/* Horizontal divider */
hr {
    border-color: #fecaca;
}

/* Metrics/cards */
[data-testid="stMetric"] {
    background-color: white;
    border: 1px solid #fecaca;
    border-radius: 15px;
    padding: 20px;
}

/* Info boxes */
[data-testid="stAlert"] {
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# TOP BRAND
# =====================================================

# =====================================================
# TOP NAVIGATION
# =====================================================

col1, col2 = st.columns([5, 1])

with col1:
    st.markdown(
        "### 🩸 **AI Blood Bank**"
    )

with col2:

    with st.expander("ℹ️ About"):

        st.markdown("### About the System")

        st.write(
            """
            The **AI-Enhanced Blood Bank Management System** is a
            smart healthcare solution designed to improve blood
            availability and emergency response.

            The system helps blood banks manage donors, monitor
            blood inventory, process blood requests, intelligently
            match suitable donors and predict future blood demand.
            """
        )

        st.markdown("#### 🤖 Key AI Features")

        st.write(
            """
            • Intelligent donor matching  
            • Donor prioritization  
            • Blood demand prediction  
            • Shortage identification  
            • Emergency request support
            """
        )

        st.markdown("#### 🎯 Main Objective")

        st.write(
            "To make blood management faster, smarter and more efficient."
        )

# =====================================================
# HERO SECTION
# =====================================================

st.write("")

st.markdown(
    "### 🤖 AI-POWERED HEALTHCARE SOLUTION"
)

st.title(
    "Smarter Blood Management."
)

st.markdown(
    "## Faster Emergency Response."
)

st.write("")

st.write(
    """
    An AI-enhanced blood bank management system that intelligently
    connects blood donors, inventory, emergency requests and
    predictive analytics to support faster and more efficient
    blood management.
    """
)

st.write("")

# =====================================================
# GET STARTED BUTTON
# =====================================================

col1, col2, col3 = st.columns([2, 1, 2])

with col2:

    if st.button(
        "🚀 Get Started",
        use_container_width=True
    ):

        st.switch_page(
            "pages/2_👤_Donors.py"
        )


# =====================================================
# FEATURES
# =====================================================

st.divider()

st.subheader(
    "Everything You Need in One System"
)

st.caption(
    "Smart tools designed for efficient blood-bank management."
)

st.write("")

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "👤 Donor Management",
        "Register"
    )

    st.caption(
        "Register donors and maintain donor information."
    )

with col2:

    st.metric(
        "🩸 Smart Inventory",
        "Monitor"
    )

    st.caption(
        "Track blood stock and individual blood units."
    )

with col3:

    st.metric(
        "🤖 AI Matching",
        "Prioritize"
    )

    st.caption(
        "Find and rank suitable donors intelligently."
    )

with col4:

    st.metric(
        "📈 Demand Prediction",
        "Predict"
    )

    st.caption(
        "Identify future demand and possible shortages."
    )


# =====================================================
# HOW IT WORKS
# =====================================================

st.divider()

st.subheader(
    "How It Works"
)

st.caption(
    "A simple workflow from registration to intelligent decision support."
)

st.write("")

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.info(
        "### ① Register\n\n"
        "Add donors and maintain blood-bank information."
    )

with col2:

    st.info(
        "### ② Manage\n\n"
        "Monitor inventory and handle blood requests."
    )

with col3:

    st.info(
        "### ③ Match\n\n"
        "AI ranks suitable donors for each request."
    )

with col4:

    st.info(
        "### ④ Predict\n\n"
        "Forecast demand and identify shortages."
    )


# =====================================================
# FOOTER
# =====================================================

st.divider()

st.caption(
    "🩸 AI-Enhanced Blood Bank Management System | College Project Prototype"
)