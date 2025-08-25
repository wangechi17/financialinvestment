import streamlit as st

st.set_page_config(page_title="Documentation", layout="wide")

# =========================
# Custom Styling
# =========================
st.markdown("""
    <style>
        .card {
            background-color: #1E1E2F;
            padding: 25px;
            border-radius: 12px;
            box-shadow: 0px 4px 10px rgba(0,0,0,0.3);
            margin-bottom: 20px;
        }
        .section-title {
            color: #4CAF50;
            font-size: 22px;
            font-weight: bold;
        }
        .highlight {
            color: #FFD700;
            font-weight: bold;
        }
    </style>
""", unsafe_allow_html=True)

# =========================
# Title
# =========================
st.markdown("<h1 style='color:#00C4FF;'>📘 Documentation: Financial Investment Advice Expert System</h1>", unsafe_allow_html=True)

# =========================
# Introduction
# =========================
with st.container():
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown("<div class='section-title'>🌟 Introduction</div>", unsafe_allow_html=True)
    st.write(
        """
        The **Financial Investment Advice Expert System** is an intelligent decision-support tool designed 
        to help individuals make smarter financial choices.  

        🔑 By combining **forward chaining** (to generate personalized investment plans) and **backward chaining** 
        (to check eligibility for specific investments), the system acts as a 
        **virtual financial advisor** that is both interactive and insightful.
        """
    )
    st.markdown("</div>", unsafe_allow_html=True)

# =========================
# Problem Statement
# =========================
with st.container():
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown("<div class='section-title'>🎯 Problem Statement</div>", unsafe_allow_html=True)
    st.write(
        """
        Managing money wisely is not easy. Many people struggle with:  

        - ⚖️ Balancing **income vs expenses** 💵  
        - 🚑 Knowing how much to **save for emergencies**  
        - 📈 Choosing the right **investment options**  

        This system provides structured guidance to overcome these challenges.
        """
    )
    st.markdown("</div>", unsafe_allow_html=True)

# =========================
# Features
# =========================
with st.container():
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown("<div class='section-title'>✨ Key Features</div>", unsafe_allow_html=True)
    st.write(
        """
        - 🤖 **Expert System Engine**: Rule-based forward & backward chaining.  
        - 📊 **Investment Planning**: Personalized recommendations for stocks, bonds, mutual funds & crypto.  
        - 🏦 **Savings Guidance**: Advice on emergency funds and monthly savings.  
        - 💬 **Interactive Chatbot**: Ask financial questions and get instant responses.  
        - 🎨 **Beautiful Dashboard**: Clean, modern UI for a professional experience.  
        """
    )
    st.markdown("</div>", unsafe_allow_html=True)

# =========================
# Workflow / Diagram
# =========================
with st.container():
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown("<div class='section-title'>🔄 System Workflow</div>", unsafe_allow_html=True)
    st.write("Here’s how the expert system works step-by-step:")

    st.markdown("""
    1. 📝 **User Inputs Data** → Personal and financial details.  
    2. 🧠 **Forward Chaining** → Generates tailored investment advice.  
    3. ✅ **Backward Chaining** → Checks eligibility for different investments.  
    4. 📊 **Results Dashboard** → Displays investment plan & savings advice.  
    5. 💬 **Chatbot Interaction** → Users ask follow-up questions.  
    """)
    st.markdown("</div>", unsafe_allow_html=True)

# =========================
# Closing Note
# =========================
with st.container():
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown("<div class='section-title'>🚀 Conclusion</div>", unsafe_allow_html=True)
    st.write(
        """
        The **Financial Investment Expert System** empowers individuals with clear, data-driven 
        investment advice.  
        By combining **AI-driven reasoning** with an **intuitive interface**, it brings financial 
        literacy and decision-making to everyone.  
        """
    )
    st.markdown("</div>", unsafe_allow_html=True)
