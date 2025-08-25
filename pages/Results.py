import streamlit as st
from financial_expert_system.rules import ExpertSystem

st.set_page_config(page_title="Financial Results", layout="wide")

# =========================
# Title
# =========================
st.title("📊 Step 2: Results & 💬 Chatbot")

if "user_data" not in st.session_state:
    st.warning("⚠️ Please enter your details in the Personal Info page first.")
else:
    user = st.session_state.user_data

    # Run Expert System
    system = ExpertSystem(
        age=user["age"],
        income=user["income"],
        expenses=user["expenses"],
        savings=user["savings"],
        risk_profile=user["risk_profile"]
    )

    advice = system.recommend_investment()
    eligibility = {
        "Crypto": system.check_goal("CanInvestInCrypto"),
        "Stocks": system.check_goal("CanInvestInStocks"),
        "Bonds": system.check_goal("CanInvestInBonds"),
    }

    # =========================
    # Two-column Layout
    # =========================
    col1, col2 = st.columns([2, 1])

    # ---------------- LEFT SIDE (Results) ----------------
    with col1:
        st.subheader(f"👋 Hello {user['name']}, here’s your financial analysis:")

        # Investment Plan
        st.markdown("### 📈 Investment Plan")
        for k, v in advice.items():
            if "%" in str(v):  # show allocations with progress bar
                st.write(f"**{k}:** {v}")
                try:
                    percent = int(str(v).replace("%", ""))
                    st.progress(percent / 100)
                except:
                    pass
            else:
                st.info(f"**{k}:** {v}")

        # Eligibility Checks
        st.markdown("### 💡 Eligibility Checks")
        cols = st.columns(len(eligibility))
        for i, (k, v) in enumerate(eligibility.items()):
            with cols[i]:
                if v:
                    st.success(f"✅ {k}")
                else:
                    st.error(f"❌ {k}")

        # Quick Summary Card
        st.markdown("### 📊 Summary")
        st.info(
            f"""
            - 🎂 Age: **{user['age']}**  
            - 📊 Risk Profile: **{user['risk_profile']}**  
            - 💵 Monthly Income: **KES {user['income']:,}**  
            - 📉 Expenses: **KES {user['expenses']:,}**  
            - 🏦 Savings: **KES {user['savings']:,}**  
            """
        )

    # ---------------- RIGHT SIDE (Chatbot) ----------------
    with col2:
        st.subheader("💬 Financial Chatbot")

        if "chat_history" not in st.session_state:
            st.session_state.chat_history = []

        query = st.text_input("Ask me something about your plan:")

        if st.button("Send"):
            # Very simple placeholder responses
            response = "🤖 I received your question!"
            if "stock" in query.lower():
                response = f"📈 Your stock allocation is {advice.get('Stocks', 'N/A')}."
            elif "bond" in query.lower():
                response = f"💵 Your bond allocation is {advice.get('Bonds', 'N/A')}."
            elif "crypto" in query.lower():
                response = "✅ You are eligible for crypto." if eligibility[
                    "Crypto"] else "❌ You are not eligible for crypto."
            elif "save" in query.lower() or "savings" in query.lower():
                response = f"🏦 {advice.get('Savings Advice', 'No savings advice available')}."

            st.session_state.chat_history.append(("👤 You", query))
            st.session_state.chat_history.append(("🤖 Bot", response))

        # Show chat history (styled bubbles)
        for speaker, msg in st.session_state.chat_history:
            if "You" in speaker:
                st.markdown(
                    f"<div style='background:#2E86C1; padding:10px; border-radius:10px; margin:5px; color:white;'><b>{speaker}:</b> {msg}</div>",
                    unsafe_allow_html=True)
            else:
                st.markdown(
                    f"<div style='background:#27AE60; padding:10px; border-radius:10px; margin:5px; color:white;'><b>{speaker}:</b> {msg}</div>",
                    unsafe_allow_html=True)
