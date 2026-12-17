import streamlit as st
import re
from datetime import datetime

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="ScamShield | Job Safety",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# CUSTOM DESIGN
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #f3f6fb;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

.hero {
    background: linear-gradient(120deg, #101f3c, #1765a5);
    padding: 35px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 42px;
    font-weight: 800;
}

.hero p {
    color: #dcecff;
    font-size: 16px;
}

div[data-testid="stMetric"] {
    background: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #e2e8f0;
}

div.stButton > button {
    border-radius: 9px;
    font-weight: 600;
    min-height: 42px;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: white;
    border-radius: 12px;
}

.footer {
    text-align: center;
    color: #64748b;
    padding: 20px;
    font-size: 14px;
}

.small-text {
    color: #64748b;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# HEADER
# ==========================================

st.markdown("""
<div class="hero">

<h1>🛡️ ScamShield</h1>

<p><b>Smart Job & Internship Safety Platform</b></p>

<p>
Identify suspicious recruitment messages before
sharing money or personal information.
</p>

</div>
""", unsafe_allow_html=True)


# ==========================================
# SCAM DETECTION DATABASE
# ==========================================

signals = {

    "registration fee": ("Registration Fee Request", 25),
    "registration charges": ("Registration Charges", 25),
    "processing fee": ("Processing Fee Request", 25),
    "security deposit": ("Security Deposit Request", 25),
    "refundable deposit": ("Refundable Deposit Request", 25),
    "training fee": ("Training Fee Request", 20),
    "pay to apply": ("Payment Required to Apply", 25),
    "urgent payment": ("Urgent Payment Pressure", 25),
    "guaranteed job": ("Guaranteed Job Promise", 20),
    "no interview": ("No Interview Recruitment", 20),
    "without interview": ("Selection Without Interview", 20),
    "offer letter immediately": ("Immediate Offer Letter Promise", 15),
    "share your otp": ("OTP Sharing Request", 25),
    "send otp": ("OTP Sharing Request", 25),
    "share your password": ("Password Sharing Request", 25),
    "bank details": ("Bank Details Request", 15),
    "personal bank account": ("Personal Bank Account Request", 20),
    "limited time offer": ("Artificial Time Pressure", 10),
    "earn money instantly": ("Unrealistic Earning Promise", 15),
    "whatsapp only": ("WhatsApp-Only Recruitment", 10),
    "pay now": ("Immediate Payment Pressure", 25),
    "joining fee": ("Joining Fee Request", 25),
    "act immediately": ("Urgent Action Pressure", 10),
    "job guaranteed": ("Guaranteed Job Promise", 20),
    "pay registration": ("Registration Payment Request", 25),
    "account password": ("Password Request", 25),
    "credit card details": ("Card Details Request", 25),
    "selected without interview": ("Suspicious Selection Promise", 20),
    "send money": ("Money Transfer Request", 25),
    "instant selection": ("Instant Selection Promise", 15)

}


# ==========================================
# SAMPLE MESSAGES
# ==========================================

samples = {

    "🔴 Suspicious Internship": """
    Congratulations! You are selected for an internship.
    Pay a registration fee of 2999 immediately.
    No interview required.
    Pay now to guarantee your job.
    """,

    "🔴 Fake Job Offer": """
    Guaranteed job available.
    Pay a processing fee immediately.
    Your offer letter will be provided instantly.
    No interview required.
    """,

    "🟠 WhatsApp Recruitment": """
    Urgent! Limited time offer.
    Contact us through WhatsApp only.
    Pay registration charges to confirm your position.
    """,

    "🟢 Normal Internship": """
    ABC Technologies invites candidates to apply for
    a Software Developer internship.

    Submit your resume through the official company
    careers portal. Shortlisted candidates will attend
    an interview. No application fee is required.
    """
}


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("# 🛡️ ScamShield")

    st.caption("JOB SAFETY DASHBOARD")

    st.divider()

    st.markdown("### Navigation")

    page = st.radio(
        "Choose Section",
        [
            "🔍 Message Analyzer",
            "💡 Safety Tips",
            "ℹ️ About ScamShield"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### Project Information")

    st.write("🎓 Student Mini Project")

    st.write("🐍 Python")

    st.write("⚡ Streamlit")

    st.write("🔎 Rule-Based Detection")

    st.divider()

    st.caption("ScamShield Version 4.0")


# ==========================================
# ANALYSIS FUNCTION
# ==========================================

def analyze_message(message):

    text = re.sub(r"\s+", " ", message.lower())

    found = {}

    for phrase, details in signals.items():

        pattern = r"(?<!\w)" + re.escape(phrase) + r"(?!\w)"

        if re.search(pattern, text):

            found[phrase] = {
                "description": details[0],
                "weight": details[1]
            }

    score = min(
        100,
        sum(item["weight"] for item in found.values())
    )

    if score >= 50:

        level = "HIGH RISK"
        color = "🔴"

        explanation = (
            "Multiple suspicious warning signs detected. "
            "This message may involve recruitment fraud. "
            "Avoid payments and protect your personal information."
        )

    elif score >= 25:

        level = "MEDIUM RISK"
        color = "🟠"

        explanation = (
            "Some suspicious warning signs were detected. "
            "Verify the employer carefully before proceeding."
        )

    else:

        level = "LOW RISK"
        color = "🟢"

        explanation = (
            "No major warning signs from our keyword database "
            "were detected. This does not guarantee that the "
            "job opportunity is genuine."
        )

    return {
        "score": score,
        "level": level,
        "color": color,
        "found": found,
        "explanation": explanation
    }


# ==========================================
# MESSAGE ANALYZER
# ==========================================

if page == "🔍 Message Analyzer":

    st.subheader("🔍 Job & Internship Checker")

    st.write(
        "Analyze recruitment messages and identify "
        "common job and internship scam warning signs."
    )

    st.divider()

    # SAMPLE SELECTION

    st.markdown("### Try a Sample Message")

    sample_choice = st.selectbox(
        "Choose a sample",
        ["Select a sample"] + list(samples.keys())
    )

    col1, col2 = st.columns([1, 1])

    with col1:

        if st.button("📋 Load Sample", use_container_width=True):

            if sample_choice != "Select a sample":

                st.session_state["job_message"] = samples[sample_choice]

                st.rerun()

            else:

                st.warning("Please select a sample first.")

    with col2:

        if st.button("🗑️ Clear Message", use_container_width=True):

            st.session_state["job_message"] = ""

            st.session_state.pop("analysis", None)

            st.rerun()

    st.divider()

    # INPUT MESSAGE

    if "job_message" not in st.session_state:

        st.session_state["job_message"] = ""

    message = st.text_area(
        "Paste your job or internship description:",
        key="job_message",
        height=180,
        placeholder="Paste the complete recruitment message here..."
    )

    # ANALYZE BUTTON

    if st.button(
        "🔎 Analyze Job Message",
        type="primary",
        use_container_width=True
    ):

        if not message.strip():

            st.warning("⚠️ Please enter a job description.")

            st.session_state.pop("analysis", None)

        else:

            st.session_state["analysis"] = analyze_message(message)

    # ======================================
    # DISPLAY DETECTION RESULTS
    # ======================================

    result = st.session_state.get("analysis")

    if result:

        st.divider()

        st.subheader("📊 Detection Results")

        # METRICS

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Risk Score",
            f"{result['score']}/100"
        )

        c2.metric(
            "Risk Level",
            result["level"]
        )

        c3.metric(
            "Warning Signs",
            len(result["found"])
        )

        # PROGRESS BAR

        st.markdown("### Risk Assessment")

        st.progress(result["score"] / 100)

        if result["level"] == "HIGH RISK":

            st.error("🔴 HIGH RISK DETECTED")

        elif result["level"] == "MEDIUM RISK":

            st.warning("🟠 MEDIUM RISK DETECTED")

        else:

            st.success("🟢 LOW RISK DETECTED")

        st.write(result["explanation"])

        # WARNING ANALYSIS

        st.markdown("### 🔍 Detected Warning Signs")

        if result["found"]:

            for phrase, details in result["found"].items():

                with st.container(border=True):

                    st.markdown(
                        f"⚠️ **{details['description']}**"
                    )

                    st.write(
                        f"Matched phrase: `{phrase}`"
                    )

                    st.caption(
                        f"Risk Weight: {details['weight']} points"
                    )

        else:

            st.info(
                "No suspicious keywords from the current "
                "detection database were found."
            )

        # RECOMMENDATIONS

        st.markdown("### 🛡️ Recommended Actions")

        if result["score"] >= 50:

            st.error("""
            - Do not pay any recruitment fees.
            - Do not share OTPs or passwords.
            - Verify the employer independently.
            - Avoid suspicious links and payment requests.
            - Report suspected fraudulent recruitment.
            """)

        elif result["score"] >= 25:

            st.warning("""
            - Research the company before applying.
            - Verify the official recruitment website.
            - Check recruiter contact information.
            - Avoid sharing sensitive financial details.
            """)

        else:

            st.success("""
            - Check the company's official website.
            - Verify recruiter contact information.
            - Review the offer letter carefully.
            - Never share OTPs or passwords.
            """)

        # DOWNLOAD REPORT

        st.divider()

        st.markdown("### 📥 Download Analysis Report")

        report = f"""
========================================
          SCAMSHIELD REPORT
========================================

Date: {datetime.now().strftime("%d-%m-%Y %H:%M:%S")}

Risk Score: {result['score']}/100

Risk Level: {result['level']}

Warning Signs Detected: {len(result['found'])}

----------------------------------------
DETECTED WARNING SIGNS
----------------------------------------

"""

        if result["found"]:

            for phrase, details in result["found"].items():

                report += (
                    f"\n{details['description']}"
                    f" | Phrase: {phrase}"
                    f" | Weight: {details['weight']}"
                )

        else:

            report += "\nNo listed warning signs detected."

        report += f"""

----------------------------------------
RECOMMENDATION
----------------------------------------

{result['explanation']}

----------------------------------------
DISCLAIMER
----------------------------------------

ScamShield uses rule-based keyword analysis.
It is an educational screening prototype.
It cannot guarantee whether a job is genuine
or fraudulent.

Always verify employers independently.

========================================
         END OF REPORT
========================================
"""

        st.download_button(
            label="📥 Download ScamShield Report",
            data=report,
            file_name="ScamShield_Report.txt",
            mime="text/plain",
            use_container_width=True
        )


# ==========================================
# SAFETY TIPS
# ==========================================

elif page == "💡 Safety Tips":

    st.subheader("💡 Job Application Safety Tips")

    st.write(
        "Follow these important safety practices "
        "before applying for jobs and internships."
    )

    tips = [

        (
            "💰 Never Pay for a Job",
            "Be careful of registration fees, processing fees "
            "and joining fees."
        ),

        (
            "🏢 Verify the Company",
            "Always check the company's official website "
            "and independently verified contact details."
        ),

        (
            "🔐 Protect Personal Information",
            "Never share OTPs, passwords or banking credentials."
        ),

        (
            "📄 Check the Offer Letter",
            "Carefully review the employer, job role, salary "
            "and employment conditions."
        ),

        (
            "⚠️ Avoid Unrealistic Promises",
            "Guaranteed jobs and unusually high salaries "
            "without a proper selection process deserve scrutiny."
        ),

        (
            "🌐 Check Official Websites",
            "Apply through trusted company career portals "
            "whenever possible."
        )

    ]

    for title, description in tips:

        with st.container(border=True):

            st.markdown(f"### {title}")

            st.write(description)


# ==========================================
# ABOUT SECTION
# ==========================================

elif page == "ℹ️ About ScamShield":

    st.subheader("ℹ️ About ScamShield")

    st.markdown("""
    ### 🛡️ ScamShield

    **Smart Job & Internship Safety Platform**

    ScamShield is a student mini project designed
    to help students and job seekers identify
    suspicious recruitment messages.

    ### 🎯 Project Objectives

    - Identify suspicious recruitment keywords.
    - Detect common job and internship scam signs.
    - Calculate a risk score.
    - Display detailed detection results.
    - Promote safe online job applications.

    ### ⚙️ Technology Stack

    | Technology | Purpose |
    |---|---|
    | Python | Programming Language |
    | Streamlit | Web Application |
    | Regular Expressions | Text Matching |
    | Rule-Based Analysis | Scam Detection |

    ### 🚀 Future Enhancements

    - Machine Learning-based scam detection.
    - Natural Language Processing.
    - Multilingual message analysis.
    - Verified company database.
    - Advanced fraud detection.

    """)

    st.info(
        "ScamShield is an educational screening prototype. "
        "Its results are not a guarantee of authenticity or fraud."
    )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown("""
<div class="footer">

🛡️ <b>ScamShield 4.0</b>

<br>

Smart Job & Internship Safety Platform

<br><br>

Building Safer Job Opportunities

</div>
""", unsafe_allow_html=True)
