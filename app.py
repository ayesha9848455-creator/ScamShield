import streamlit as st
import re
from datetime import datetime

st.set_page_config(
    page_title="ScamShield | Job Safety",
    page_icon="🛡️",
    layout="wide"
)

# ---------------- DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background: #f4f7fc;
}
.block-container {
    padding-top: 2rem;
    max-width: 1100px;
}
.hero {
    background: linear-gradient(120deg,#102448,#1765a5);
    padding: 32px;
    border-radius: 18px;
    color: white;
    margin-bottom: 22px;
}
.hero h1 {
    color: white;
    font-size: 42px;
    margin-bottom: 5px;
}
.hero p {
    color: #dcecff;
    font-size: 17px;
}
.small-note {
    color: #64748b;
    font-size: 13px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------

st.markdown("""
<div class="hero">
    <h1>🛡️ ScamShield</h1>
    <p>Smart Job & Internship Safety Platform</p>
    <p>Identify suspicious recruitment messages
    before sharing money or personal information.</p>
</div>
""", unsafe_allow_html=True)

# ---------------- SCAM DATABASE ----------------

signals = {
    "registration fee": ("Upfront registration payment", 25),
    "processing fee": ("Recruitment processing payment", 25),
    "security deposit": ("Security deposit request", 25),
    "refundable deposit": ("Deposit requested for recruitment", 25),
    "training fee": ("Paid training requirement", 20),
    "pay to apply": ("Payment required to apply", 25),
    "urgent payment": ("Urgent payment pressure", 25),
    "guaranteed job": ("Guaranteed job promise", 20),
    "no interview": ("No interview recruitment claim", 20),
    "without interview": ("Selection without interview", 20),
    "offer letter immediately": ("Immediate offer promise", 15),
    "share your otp": ("OTP sharing request", 25),
    "send otp": ("OTP sharing request", 25),
    "share your password": ("Password sharing request", 25),
    "personal bank account": ("Personal bank account request", 20),
    "limited time offer": ("Artificial time pressure", 10),
    "earn money instantly": ("Unrealistic earning promise", 15),
    "whatsapp only": ("Recruitment through WhatsApp only", 10),
    "pay now": ("Immediate payment pressure", 25),
    "bank details": ("Bank details requested", 15),
    "registration charges": ("Registration payment request", 25),
    "joining fee": ("Joining payment request", 25),
    "act immediately": ("Urgent action pressure", 10)
}

# ---------------- SAMPLE MESSAGES ----------------

samples = {
    "Suspicious internship": (
        "Congratulations! You are selected for an internship. "
        "Pay a registration fee and processing fee immediately. "
        "No interview required."
    ),
    "WhatsApp recruitment": (
        "Urgent! Guaranteed job available. "
        "Pay now to receive your offer letter immediately. "
        "WhatsApp only."
    ),
    "Normal internship invitation": (
        "ABC Technologies invites candidates to apply for a "
        "Software Developer internship. Submit your resume "
        "through the official company careers portal. "
        "Shortlisted candidates will attend an interview. "
        "No application fee is required."
    )
}

# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.title("🛡️ ScamShield")
    st.caption("Job Safety Dashboard")
    st.divider()
    st.markdown("### Navigation")
    st.markdown("""
    - 🔍 Message Analyzer
    - 📊 Risk Assessment
    - 💡 Safety Tips
    - ℹ️ About ScamShield
    """)
    st.divider()
    st.caption("Student Mini Project | Version 3.0")

# ---------------- TABS ----------------

tab1, tab2, tab3 = st.tabs([
    "🔍 Analyze Message",
    "💡 Safety Tips",
    "ℹ️ About"
])

with tab1:

    st.subheader("Job & Internship Checker")
    st.write(
        "Paste a recruitment message below to check "
        "for common scam warning signs."
    )

    sample_choice = st.selectbox(
        "Try a sample message",
        ["Choose a sample"] + list(samples.keys())
    )

    if st.button("Load Sample Message"):
        if sample_choice != "Choose a sample":
            st.session_state["job_message"] = samples[sample_choice]
            st.rerun()
        else:
            st.warning("Please select a sample first.")

    if "job_message" not in st.session_state:
        st.session_state["job_message"] = ""

    message = st.text_area(
        "Paste your job or internship description:",
        height=190,
        key="job_message",
        placeholder="Paste the complete recruitment message here..."
    )

    analyze = st.button(
        "🔎 Analyze Job Message",
        use_container_width=True
    )

    if analyze:

        if not message.strip():
            st.warning("Please enter a job description.")
            st.session_state.pop("analysis", None)

        else:
            text = re.sub(r"\s+", " ", message.lower())

            found = {
                phrase: details
                for phrase, details in signals.items()
                if phrase in text
            }

            score = min(
                100,
                sum(details[1] for details in found.values())
            )

            if score >= 50:
                level = "HIGH RISK"
                color = "🔴"
                explanation = (
                    "Multiple serious warning signs detected. "
                    "Avoid making payments or sharing sensitive information."
                )

            elif score >= 25:
                level = "MEDIUM RISK"
                color = "🟠"
                explanation = (
                    "Some warning signs were detected. "
                    "Investigate the employer carefully before proceeding."
                )

            else:
                level = "LOW RISK"
                color = "🟢"
                explanation = (
                    "No major listed warning signs were detected. "
                    "This does not prove that the opportunity is genuine."
                )

            st.session_state["analysis"] = {
                "score": score,
                "level": level,
                "color": color,
                "found": found,
                "explanation": explanation
            }

    # ---------------- DISPLAY RESULTS ----------------

    result = st.session_state.get("analysis")

    if result:

        st.divider()
        st.subheader("📊 Detection Results")

        c1, c2, c3 = st.columns(3)

        c1.metric("Risk Score", f"{result['score']}/100")
        c2.metric("Risk Level", result["level"])
        c3.metric(
            "Warning Signs",
            len(result["found"])
        )

        st.progress(result["score"])

        if result["level"] == "HIGH RISK":
            st.error("🔴 HIGH RISK DETECTED")

        elif result["level"] == "MEDIUM RISK":
            st.warning("🟠 MEDIUM RISK DETECTED")

        else:
            st.success("🟢 LOW RISK - No major listed warning signs")

        st.write(result["explanation"])

        st.markdown("### 🔍 Warning Sign Analysis")

        if result["found"]:

            for phrase, details in result["found"].items():
                with st.container(border=True):
                    st.markdown(f"**⚠️ {details[0]}**")
                    st.write(f"Matched phrase: `{phrase}`")
                    st.caption(f"Risk weight: {details[1]} points")

        else:
            st.info(
                "No warning signs from our current keyword "
                "database were found."
            )

        st.markdown("### 🛡️ Recommended Action")

        if result["score"] >= 50:
            st.write("""
            - Do not pay any recruitment fees.
            - Verify the employer independently.
            - Do not share OTPs, passwords or banking credentials.
            - Report suspicious recruitment activity.
            """)

        elif result["score"] >= 25:
            st.write("""
            - Research the company before applying.
            - Verify the official recruitment website.
            - Ask for clarification about suspicious requests.
            """)

        else:
            st.write("""
            - Check the company's official website.
            - Verify recruiter contact information.
            - Review the recruitment process carefully.
            """)

        # ---------------- DOWNLOAD REPORT ----------------

        report = f"""
SCAMSHIELD - JOB SAFETY REPORT

Date: {datetime.now().strftime("%d-%m-%Y %H:%M")}

Risk Score: {result['score']}/100
Risk Level: {result['level']}

Detected Warning Signs:
"""

        if result["found"]:
            for phrase, details in result["found"].items():
                report += f"\n- {details[0]} ({phrase})"
        else:
            report += "\nNo listed warning signs detected."

        report += f"""

Recommendation:
{result['explanation']}

DISCLAIMER:
This report is generated by a rule-based keyword
screening prototype. It does not establish whether
a job is genuine or fraudulent.
Always verify the employer independently.
"""

        st.download_button(
            "📥 Download Analysis Report",
            data=report,
            file_name="ScamShield_Report.txt",
            mime="text/plain",
            use_container_width=True
        )

with tab2:

    st.subheader("💡 Stay Safe While Applying")

    tips = [
        ("Never pay for a job",
         "Be cautious of registration, processing and joining fees."),
        ("Verify the company",
         "Use its official website and independently verified contact details."),
        ("Protect personal information",
         "Never share OTPs, passwords or banking credentials."),
        ("Check the offer letter",
         "Review the employer, role, salary and terms carefully."),
        ("Avoid unrealistic promises",
         "Guaranteed jobs and unusually high salaries deserve scrutiny.")
    ]

    for title, description in tips:
        with st.container(border=True):
            st.markdown(f"### 🛡️ {title}")
            st.write(description)

with tab3:

    st.subheader("About ScamShield")

    st.write("""
    ScamShield is a student mini project designed to help
    job seekers and students identify common warning signs
    in suspicious job and internship messages.

    **Main objectives:**
    - Identify suspicious recruitment phrases.
    - Calculate a simple risk score.
    - Explain detected warning signs.
    - Encourage safe job application practices.

    **Technology Stack:**
    - Python
    - Streamlit
    - Regular Expressions
    - Rule-Based Text Analysis

    **Future Scope:**
    - Machine Learning-based classification.
    - Natural Language Processing.
    - Verified company information.
    - Multilingual scam detection.
    """)

    st.info(
        "ScamShield is an educational screening prototype. "
        "Its results are not a guarantee of authenticity or fraud."
    )

# ---------------- FOOTER ----------------

st.divider()

st.markdown(
    "<center>🛡️ <b>ScamShield 3.0</b> | "
    "Building Safer Job Opportunities</center>",
    unsafe_allow_html=True
)
