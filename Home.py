import streamlit as st

st.set_page_config(page_title="Investment Advisor Expert System", layout="wide")

# ----------------------------
# Centered Welcome Page
# ----------------------------
st.markdown(
    """
    <h2 style='text-align:center;'>💼 Investment Advisor Expert System</h2>
    <p style='text-align:center; font-size:16px;'>
        Welcome to the <b>Investment Advisor Expert System!</b> <br><br>
        This tool will help you make informed investment decisions based on your 
        <b>financial situation</b>, <b>risk tolerance</b>, and <b>investment goals</b>.  
        <br><br>
        We'll guide you through a series of questions to create a personalized 
        investment plan tailored to your needs.
    </p>
    """,
    unsafe_allow_html=True
)

# ----------------------------
# Centered "Get Started" Button
# ----------------------------
st.markdown("<div style='text-align:center; margin-top:20px;'>", unsafe_allow_html=True)

if st.button("🚀 Get Started"):
    # redirect to personal info page
    st.session_state.page = "personal_info"
    st.switch_page("pages/personal_info.py")  # ✅ requires Streamlit v1.20+

st.markdown("</div>", unsafe_allow_html=True)
