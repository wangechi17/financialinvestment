import streamlit as st

st.set_page_config(page_title="Step 1: Personal Info", layout="wide")

# =========================
# Custom Styling
# =========================
st.markdown("""
    <style>
        .card {
            background-color: #262730;
            padding: 25px;
            border-radius: 15px;
            box-shadow: 0px 4px 10px rgba(0,0,0,0.35);
            margin-bottom: 25px;
        }
        .section-title {
            font-size: 22px;
            font-weight: bold;
            color: #4CAF50;
            margin-bottom: 15px;
        }
    </style>
""", unsafe_allow_html=True)

# =========================
# Page Title
# =========================
st.title("👤 Step 1: Personal Information")
st.markdown("Please provide your personal and financial details below to generate your investment plan.")

# =========================
# Form Section
# =========================
with st.form("personal_form"):
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown("<div class='section-title'>📝 Personal Details</div>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        name = st.text_input("👤 Your Name")
        age = st.number_input("🎂 Age", min_value=18, max_value=100, step=1)

    with col2:
        risk_profile = st.radio("📊 Risk Profile", ["Low", "Medium", "High"], horizontal=True)

    st.markdown("</div>", unsafe_allow_html=True)

    # ---- Financial Info inside same step ----
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown("<div class='section-title'>💰 Financial Details</div>", unsafe_allow_html=True)

    col3, col4 = st.columns(2)

    with col3:
        income = st.number_input("💵 Monthly Income (KES)", min_value=0.0)
        expenses = st.number_input("📉 Monthly Expenses (KES)", min_value=0.0)

    with col4:
        savings = st.number_input("🏦 Current Savings (KES)", min_value=0.0)

    st.markdown("</div>", unsafe_allow_html=True)

    # Submit button
    submitted = st.form_submit_button("✅ Save & Continue")

# =========================
# Save Data
# =========================
if submitted:
    st.session_state.user_data = {
        "name": name,
        "age": age,
        "income": income,
        "expenses": expenses,
        "savings": savings,
        "risk_profile": risk_profile
    }
    st.success("✅ Data saved successfully! Now go to the *Results* page.")
