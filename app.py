import streamlit as st

st.set_page_config(
    page_title="ScamShield | Job Safety",
    page_icon="🛡️",
    layout="centered"
)

# Professional styling
st.markdown("""
<style>
.stApp {
    background-color: #f4f7fc;
}
.main-title {
    text-align: center;
    color: #172554;
    font-size: 42px;
    font-weight: bold;
}
.subtitle {
    text-align: center;
    color: #64748b;
    font-size: 17px;
}
</style>
""", unsafe_allow_html=True)

st.markdown(
    '<div class="main-title">🛡️ ScamShield</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="subtitle">Smart Job & Internship Safety Checker</div>',
    unsafe_allow_html=True
)

st.write("")
st.info(
    "Check job and internship messages "
    "for common scam warning signs."
)

# Warning signs and risk weights
signals = {
    "registration fee": 25,
    "processing fee": 25,
    "security deposit": 25,
    "training fee": 20,
    "pay now": 25,
    "urgent payment": 25,
    "guaranteed job": 20,
    "no interview": 20,
    "without interview": 20,
    "offer letter immediately": 15,
    "personal bank account": 20,
    "share your otp": 25,
    "send otp": 25,
    "share your password": 25,
    "limited time offer": 10,
    "earn money instantly": 15,
    "pay to apply": 25,
    "whatsapp only": 10
}

st.subheader("🔍 Analyze a Job Message")

message = st.text_area(
    "Paste your job or internship description:",
    height=180,
    placeholder="Paste the complete job or internship message here..."
)

if st.button("🔎 Analyze Message", use_container_width=True):

    if not message.strip():
        st.warning("Please enter a job description.")

    else:
        text = message.lower()

        found = [
            word for word in signals
            if word in text
        ]

        score = min(
            100,
            sum(signals[word] for word in found)
        )

        st.divider()
        st.subheader("📊 Detection Results")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Risk Score", f"{score}/100")

        with col2:
            if score >= 50:
                st.error("HIGH RISK")
            elif score >= 25:
                st.warning("MEDIUM RISK")
            else:
                st.success("LOW RISK")

        st.progress(score)

        if found:
            st.error("⚠️ Suspicious warning signs detected!")

            st.write("**Detected warning signs:**")

            for word in found:
                st.write(
                    f"• {word.title()} "
                    f"(Risk weight: {signals[word]})"
                )

            st.write(
                "**Recommendation:** Verify the employer "
                "independently. Never pay money or share "
                "OTPs and passwords to obtain a job."
            )

        else:
            st.success("✅ LOW RISK - No listed warning signs detected.")

            st.write("Risk Score: 0/100")

            st.info(
                "No suspicious keywords were found. "
                "However, this does not guarantee the job is genuine. "
                "Always verify the company independently."
            )
            

            st.info(
                "This does not prove the opportunity is genuine. "
                "Check the company's official website, contact "
                "details and recruitment process."
            )

        st.caption(
            "Disclaimer: ScamShield uses rule-based keyword "
            "analysis. It is an educational prototype, not a "
            "trained AI model or a guarantee of scam detection."
        )

st.divider()

st.subheader("💡 Safety Tips")

st.write("""
- Never pay registration fees for a promised job.
- Verify company websites and email addresses.
- Never share OTPs or passwords.
- Be careful with unrealistic salary promises.
- Research the employer before applying.
""")

st.caption("ScamShield 2.0 | Student Mini Project")
