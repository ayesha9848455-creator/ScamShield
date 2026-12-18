import streamlit as st
import re
import ipaddress
from urllib.parse import urlparse
from datetime import datetime
from collections import Counter

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="ScamShield 5.0",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 2. CUSTOM CSS
# ==========================================

st.markdown("""
<style>
.stApp {
    background-color: #f3f6fb;
}
.block-container {
    max-width: 1250px;
    padding-top: 1.5rem;
}
.hero {
    background: linear-gradient(120deg, #101f3c, #1765a5);
    padding: 30px;
    border-radius: 18px;
    color: white;
    margin-bottom: 22px;
}
.hero h1 {
    color: white;
    font-size: 42px;
    font-weight: 800;
}
.hero p {
    color: #dcecff;
}
div[data-testid="stMetric"] {
    background: white;
    padding: 17px;
    border-radius: 12px;
    border: 1px solid #e2e8f0;
}
div.stButton > button {
    border-radius: 9px;
    font-weight: 600;
    min-height: 42px;
}
.footer {
    text-align: center;
    color: #64748b;
    padding: 20px;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. LANGUAGE SUPPORT
# ==========================================

translations = {
    "English": {
        "dashboard": "Dashboard",
        "analyzer": "Message Analyzer",
        "url": "Website Safety Checker",
        "assistant": "Scam Awareness Assistant",
        "tips": "Safety Tips",
        "history": "Analysis History",
        "about": "About ScamShield",
        "welcome": "Smart Job & Internship Safety Platform",
        "description": "Identify suspicious recruitment messages before sharing money or personal information.",
        "analyze": "Analyze Job Message",
        "paste": "Paste your job or internship description:",
        "results": "Detection Results",
        "score": "Risk Score",
        "level": "Risk Level",
        "warnings": "Warning Signs",
        "high": "HIGH RISK",
        "medium": "MEDIUM RISK",
        "low": "LOW RISK"
    },
    "Hindi": {
        "dashboard": "डैशबोर्ड",
        "analyzer": "संदेश विश्लेषक",
        "url": "वेबसाइट सुरक्षा जांच",
        "assistant": "घोटाला जागरूकता सहायक",
        "tips": "सुरक्षा सुझाव",
        "history": "विश्लेषण इतिहास",
        "about": "ScamShield के बारे में",
        "welcome": "स्मार्ट नौकरी और इंटर्नशिप सुरक्षा प्लेटफॉर्म",
        "description": "पैसे या व्यक्तिगत जानकारी साझा करने से पहले संदिग्ध भर्ती संदेशों की जांच करें।",
        "analyze": "नौकरी संदेश जांचें",
        "paste": "नौकरी या इंटर्नशिप का विवरण पेस्ट करें:",
        "results": "जांच के परिणाम",
        "score": "जोखिम स्कोर",
        "level": "जोखिम स्तर",
        "warnings": "चेतावनी संकेत",
        "high": "उच्च जोखिम",
        "medium": "मध्यम जोखिम",
        "low": "कम जोखिम"
    },
    "Telugu": {
        "dashboard": "డాష్‌బోర్డ్",
        "analyzer": "సందేశ విశ్లేషణ",
        "url": "వెబ్‌సైట్ భద్రత తనిఖీ",
        "assistant": "స్కామ్ అవగాహన సహాయకుడు",
        "tips": "భద్రతా సూచనలు",
        "history": "విశ్లేషణ చరిత్ర",
        "about": "ScamShield గురించి",
        "welcome": "ఉద్యోగ మరియు ఇంటర్న్‌షిప్ భద్రతా వేదిక",
        "description": "డబ్బు లేదా వ్యక్తిగత సమాచారాన్ని పంచుకునే ముందు అనుమానాస్పద ఉద్యోగ సందేశాలను తనిఖీ చేయండి.",
        "analyze": "ఉద్యోగ సందేశాన్ని విశ్లేషించండి",
        "paste": "మీ ఉద్యోగ లేదా ఇంటర్న్‌షిప్ వివరాలను ఇక్కడ పేస్ట్ చేయండి:",
        "results": "విశ్లేషణ ఫలితాలు",
        "score": "రిస్క్ స్కోర్",
        "level": "రిస్క్ స్థాయి",
        "warnings": "హెచ్చరిక సంకేతాలు",
        "high": "అధిక ప్రమాదం",
        "medium": "మధ్యస్థ ప్రమాదం",
        "low": "తక్కువ ప్రమాదం"
    }
}

# ==========================================
# 4. SESSION STATE
# ==========================================

if "history" not in st.session_state:
    st.session_state.history = []

if "analysis" not in st.session_state:
    st.session_state.analysis = None

if "job_message" not in st.session_state:
    st.session_state.job_message = ""

if "url_result" not in st.session_state:
    st.session_state.url_result = None

# ==========================================
# 5. DETECTION DATABASE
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
    "instant selection": ("Instant Selection Promise", 15),
    "telegram only": ("Telegram-Only Recruitment", 10),
    "crypto payment": ("Cryptocurrency Payment Request", 25),
    "gift card": ("Gift Card Payment Request", 25),
    "pay for training": ("Paid Training Requirement", 20),
    "guaranteed selection": ("Guaranteed Selection Promise", 20)
}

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
# 6. MESSAGE ANALYSIS FUNCTION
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

    score = min(100, sum(x["weight"] for x in found.values()))

    if score >= 50:
        level = "HIGH RISK"
        explanation = (
            "Multiple suspicious warning signs were detected. "
            "Avoid payments and protect your personal information."
        )
    elif score >= 25:
        level = "MEDIUM RISK"
        explanation = (
            "Some suspicious warning signs were detected. "
            "Verify the employer carefully."
        )
    else:
        level = "LOW RISK"
        explanation = (
            "No major warning signs from the current keyword "
            "database were detected. This does not prove the "
            "opportunity is genuine."
        )

    return {
        "score": score,
        "level": level,
        "found": found,
        "explanation": explanation,
        "date": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    }

# ==========================================
# 7. WEBSITE URL CHECKER
# ==========================================

shorteners = [
    "bit.ly", "tinyurl.com", "t.co",
    "shorturl.at", "is.gd", "cutt.ly"
]

suspicious_terms = [
    "free-money", "instant-job", "job-guarantee",
    "claim-prize", "login-verify", "account-update"
]

def check_url(address):
    address = address.strip()

    if not address:
        return None

    if not re.match(r"^https?://", address, re.I):
        address = "https://" + address

    try:
        parsed = urlparse(address)
        host = parsed.hostname

        if not host:
            return {
                "score": 100,
                "findings": ["Invalid website address"],
                "status": "HIGH RISK"
            }

        findings = []
        score = 0

        if parsed.scheme != "https":
            findings.append("Website does not use HTTPS")
            score += 20

        if host.lower() in shorteners:
            findings.append("URL uses a shortened link")
            score += 25

        try:
            ipaddress.ip_address(host)
            findings.append("Website uses a direct IP address")
            score += 35
        except ValueError:
            pass

        if "xn--" in host.lower():
            findings.append("Website uses an internationalized domain")
            score += 20

        if host.count("-") >= 3:
            findings.append("Domain contains several hyphens")
            score += 15

        if len(host) > 45:
            findings.append("Unusually long domain name")
            score += 10

        for term in suspicious_terms:
            if term in address.lower():
                findings.append("Suspicious URL keyword: " + term)
                score += 15

        score = min(score, 100)

        if score >= 50:
            status = "HIGH RISK"
        elif score >= 20:
            status = "MEDIUM RISK"
        else:
            status = "LOW RISK"

        if not findings:
            findings.append("No listed suspicious URL patterns detected")

        return {
            "score": score,
            "findings": findings,
            "status": status,
            "url": address
        }

    except Exception:
        return {
            "score": 100,
            "findings": ["Unable to parse this URL"],
            "status": "HIGH RISK"
        }

# ==========================================
# 8. CHATBOT KNOWLEDGE BASE
# ==========================================

def chatbot_reply(question):
    q = question.lower()

    if any(word in q for word in ["fee", "payment", "money", "pay"]):
        return (
            "Be very careful if a recruiter asks for registration, "
            "processing, security deposit or joining fees. Verify "
            "the company independently before paying anything."
        )

    if any(word in q for word in ["otp", "password", "bank", "account"]):
        return (
            "Never share OTPs, passwords, PINs or banking credentials "
            "with a recruiter. Genuine recruitment should not require "
            "your account password or OTP."
        )

    if any(word in q for word in ["internship", "job", "offer"]):
        return (
            "Check the official company careers page, recruiter email "
            "domain, job description and selection process. Be cautious "
            "of guaranteed offers without proper screening."
        )

    if any(word in q for word in ["whatsapp", "telegram", "message"]):
        return (
            "Do not trust a job offer only because it arrives through "
            "WhatsApp or Telegram. Independently verify the employer "
            "using its official website and contact details."
        )

    if any(word in q for word in ["report", "complaint", "cybercrime"]):
        return (
            "In India, you can report suspected cyber financial fraud "
            "through the official National Cyber Crime Reporting Portal "
            "at cybercrime.gov.in. For financial cyber fraud, the "
            "1930 helpline may also be used."
        )

    if any(word in q for word in ["genuine", "real", "safe", "verify"]):
        return (
            "Check the company's official website, recruiter email "
            "address, business details and job listing. A low ScamShield "
            "score does not confirm that an opportunity is genuine."
        )

    return (
        "I can help with job scams, internship fees, suspicious links, "
        "OTP safety, fake offer letters and reporting fraud. "
        "Please ask me about one of these topics."
    )

# ==========================================
# 9. HEADER
# ==========================================

st.markdown("""
<div class="hero">
    <h1>🛡️ ScamShield 5.0</h1>
    <p><b>Smart Job & Internship Safety Platform</b></p>
    <p>Identify suspicious recruitment messages before sharing
    money or personal information.</p>
</div>
""", unsafe_allow_html=True)

# ==========================================
# 10. SIDEBAR
# ==========================================

with st.sidebar:
    st.markdown("# 🛡️ ScamShield")
    st.caption("JOB SAFETY DASHBOARD")
    st.divider()

    language = st.selectbox(
        "🌐 Select Language",
        ["English", "Hindi", "Telugu"]
    )

    tr = translations[language]

    page_options = [
        ("📊", "Dashboard", tr["dashboard"]),
        ("🔍", "Message Analyzer", tr["analyzer"]),
        ("🔗", "Website Safety Checker", tr["url"]),
        ("🤖", "Scam Awareness Assistant", tr["assistant"]),
        ("💡", "Safety Tips", tr["tips"]),
        ("📜", "Analysis History", tr["history"]),
        ("ℹ️", "About ScamShield", tr["about"])
    ]

    selected = st.radio(
        "Navigation",
        [x[2] for x in page_options],
        label_visibility="collapsed"
    )

    page = next(x[1] for x in page_options if x[2] == selected)

    st.divider()
    st.markdown("### Project Information")
    st.write("🎓 Student Mini Project")
    st.write("🐍 Python")
    st.write("⚡ Streamlit")
    st.write("🔎 Rule-Based Detection")
    st.divider()
    st.caption("ScamShield Version 5.0")

# ==========================================
# 11. DASHBOARD
# ==========================================

if page == "Dashboard":

    st.subheader("📊 ScamShield Dashboard")
    st.write("Overview of your recruitment message analysis.")

    history = st.session_state.history

    total = len(history)
    high = sum(x["level"] == "HIGH RISK" for x in history)
    medium = sum(x["level"] == "MEDIUM RISK" for x in history)
    low = sum(x["level"] == "LOW RISK" for x in history)

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Analyzed", total)
    c2.metric("🔴 High Risk", high)
    c3.metric("🟠 Medium Risk", medium)
    c4.metric("🟢 Low Risk", low)

    st.divider()
    st.subheader("📈 Risk Distribution")

    if total > 0:
        st.bar_chart({
            "Number of Messages": {
                "High Risk": high,
                "Medium Risk": medium,
                "Low Risk": low
            }
        })

        average = sum(x["score"] for x in history) / total
        st.metric("Average Risk Score", f"{average:.1f}/100")
    else:
        st.info("No messages analyzed yet. Visit Message Analyzer to begin.")

    st.divider()
    st.subheader("🕒 Recent Analysis")

    if history:
        for item in reversed(history[-5:]):
            with st.container(border=True):
                st.write("**" + item["level"] + "**")
                st.write("Risk Score:", str(item["score"]) + "/100")
                st.caption(item["date"])
    else:
        st.info("Your analysis history will appear here.")

# ==========================================
# 12. MESSAGE ANALYZER
# ==========================================

elif page == "Message Analyzer":

    st.subheader("🔍 " + tr["analyzer"])
    st.write(tr["description"])

    st.divider()
    st.markdown("### Try a Sample Message")

    sample_choice = st.selectbox(
        "Choose a sample",
        ["Select a sample"] + list(samples.keys())
    )

    col1, col2 = st.columns(2)

    with col1:
        if st.button("📋 Load Sample", use_container_width=True):
            if sample_choice != "Select a sample":
                st.session_state.job_message = samples[sample_choice]
                st.session_state.analysis = None
                st.rerun()
            else:
                st.warning("Please select a sample first.")

    with col2:
        if st.button("🗑️ Clear Message", use_container_width=True):
            st.session_state.job_message = ""
            st.session_state.analysis = None
            st.rerun()

    message = st.text_area(
        tr["paste"],
        key="job_message",
        height=180,
        placeholder="Paste the complete recruitment message here..."
    )

    if st.button(
        "🔎 " + tr["analyze"],
        type="primary",
        use_container_width=True
    ):
        if not message.strip():
            st.warning("Please enter a job description.")
            st.session_state.analysis = None
        else:
            result = analyze_message(message)
            st.session_state.analysis = result

            st.session_state.history.append({
                "score": result["score"],
                "level": result["level"],
                "date": result["date"],
                "warnings": len(result["found"])
            })

    result = st.session_state.analysis

    if result:
        st.divider()
        st.subheader("📊 " + tr["results"])

        c1, c2, c3 = st.columns(3)

        c1.metric(tr["score"], f"{result['score']}/100")
        c2.metric(tr["level"], result["level"])
        c3.metric(tr["warnings"], len(result["found"]))

        st.markdown("### Risk Assessment")
        st.progress(result["score"] / 100)

        if result["level"] == "HIGH RISK":
            st.error("🔴 HIGH RISK DETECTED")
        elif result["level"] == "MEDIUM RISK":
            st.warning("🟠 MEDIUM RISK DETECTED")
        else:
            st.success("🟢 LOW RISK DETECTED")

        st.write(result["explanation"])

        st.markdown("### 🔍 Detected Warning Signs")

        if result["found"]:
            for phrase, details in result["found"].items():
                with st.container(border=True):
                    st.markdown("⚠️ **" + details["description"] + "**")
                    st.write("Matched phrase:", phrase)
                    st.caption("Risk Weight: " + str(details["weight"]) + " points")
        else:
            st.info("No suspicious keywords from the current database were found.")

        st.markdown("### 🛡️ Recommended Actions")

        if result["score"] >= 50:
            st.error("""
            - Do not pay recruitment fees.
            - Never share OTPs or passwords.
            - Verify the employer independently.
            - Avoid suspicious links and payment requests.
            - Report suspected fraud.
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

        report = f"""
SCAMSHIELD 5.0 - ANALYSIS REPORT
================================

Date: {result['date']}
Risk Score: {result['score']}/100
Risk Level: {result['level']}
Warning Signs: {len(result['found'])}

DETECTED WARNING SIGNS
----------------------
"""

        for phrase, details in result["found"].items():
            report += (
                f"\n{details['description']} | "
                f"Phrase: {phrase} | "
                f"Weight: {details['weight']}"
            )

        if not result["found"]:
            report += "\nNo listed warning signs detected."

        report += f"""

RECOMMENDATION
--------------
{result['explanation']}

DISCLAIMER
----------
ScamShield uses rule-based keyword analysis.
It cannot guarantee whether a job is genuine or fraudulent.
Always verify employers independently.
"""

        st.download_button(
            "📥 Download ScamShield Report",
            report,
            file_name="ScamShield_Report.txt",
            mime="text/plain",
            use_container_width=True
        )

# ==========================================
# 13. WEBSITE SAFETY CHECKER
# ==========================================

elif page == "Website Safety Checker":

    st.subheader("🔗 Website & Job Link Safety Checker")

    st.write(
        "Enter a recruitment website URL to check for "
        "common suspicious URL patterns."
    )

    address = st.text_input(
        "Paste Website URL",
        placeholder="https://example.com/job-application"
    )

    if st.button("🔎 Check Website", type="primary", use_container_width=True):
        if not address.strip():
            st.warning("Please enter a website address.")
            st.session_state.url_result = None
        else:
            st.session_state.url_result = check_url(address)

    result = st.session_state.url_result

    if result:
        st.divider()

        c1, c2 = st.columns(2)
        c1.metric("URL Risk Score", str(result["score"]) + "/100")
        c2.metric("Risk Level", result["status"])

        st.progress(result["score"] / 100)

        if result["status"] == "HIGH RISK":
            st.error("High-risk URL patterns detected.")
        elif result["status"] == "MEDIUM RISK":
            st.warning("Some URL warning signs were detected.")
        else:
            st.success("No listed suspicious URL patterns detected.")

        st.markdown("### Detected URL Warning Signs")

        for finding in result["findings"]:
            st.write("⚠️ " + finding)

        st.info(
            "This is a basic URL-pattern screening tool. "
            "It does not visit the website, check domain age, "
            "or consult a live malware or fraud database. "
            "A low score does not mean a website is safe."
        )

# ==========================================
# 14. SCAM AWARENESS ASSISTANT
# ==========================================

elif page == "Scam Awareness Assistant":

    st.subheader("🤖 Scam Awareness Assistant")

    st.write(
        "Ask questions about fake jobs, internships, "
        "suspicious links and online recruitment safety."
    )

    question = st.text_input(
        "Ask your question",
        placeholder="Example: Is it safe to pay an internship fee?"
    )

    if st.button("💬 Get Answer", type="primary", use_container_width=True):
        if question.strip():
            st.markdown("### 🛡️ ScamShield Answer")
            st.info(chatbot_reply(question))
        else:
            st.warning("Please enter your question.")

    st.divider()
    st.markdown("### Suggested Questions")

    suggestions = [
        "Should I pay an internship registration fee?",
        "Is it safe to share my OTP?",
        "How can I verify a job offer?",
        "How do I report online job fraud?"
    ]

    for question_text in suggestions:
        st.write("• " + question_text)

    st.caption(
        "This assistant uses predefined safety guidance. "
        "It is not a live AI chatbot."
    )

# ==========================================
# 15. SAFETY TIPS
# ==========================================

elif page == "Safety Tips":

    st.subheader("💡 Job Application Safety Tips")

    tips = [
        (
            "💰 Never Pay for a Job",
            "Be careful of registration fees, processing fees and joining fees."
        ),
        (
            "🏢 Verify the Company",
            "Check the company's official website and independently verified contact details."
        ),
        (
            "🔐 Protect Personal Information",
            "Never share OTPs, passwords, PINs or banking credentials."
        ),
        (
            "📄 Check the Offer Letter",
            "Review the employer, job role, salary and employment conditions."
        ),
        (
            "⚠️ Avoid Unrealistic Promises",
            "Guaranteed jobs and unusually high salaries without proper selection deserve scrutiny."
        ),
        (
            "🌐 Use Official Websites",
            "Apply through trusted company career portals whenever possible."
        ),
        (
            "📧 Verify Recruiter Emails",
            "Check whether the recruiter's email domain matches the official company domain."
        ),
        (
            "🔗 Avoid Unknown Links",
            "Do not enter personal or banking information on unverified websites."
        )
    ]

    for title, description in tips:
        with st.container(border=True):
            st.markdown("### " + title)
            st.write(description)

# ==========================================
# 16. ANALYSIS HISTORY
# ==========================================

elif page == "Analysis History":

    st.subheader("📜 Analysis History")

    history = st.session_state.history

    if history:
        st.write("Your analyzed messages during this session.")

        for index, item in enumerate(reversed(history), 1):
            with st.container(border=True):
                st.markdown(f"**Analysis {index}**")
                st.write("Risk Level:", item["level"])
                st.write("Risk Score:", str(item["score"]) + "/100")
                st.write("Warning Signs:", item["warnings"])
                st.caption(item["date"])

        history_text = "SCAMSHIELD ANALYSIS HISTORY\n\n"

        for item in history:
            history_text += (
                f"Date: {item['date']}\n"
                f"Risk: {item['level']}\n"
                f"Score: {item['score']}/100\n"
                f"Warnings: {item['warnings']}\n\n"
            )

        st.download_button(
            "📥 Download Analysis History",
            history_text,
            file_name="ScamShield_History.txt",
            mime="text/plain"
        )

        if st.button("🗑️ Clear Analysis History"):
            st.session_state.history = []
            st.session_state.analysis = None
            st.rerun()

    else:
        st.info("No analysis history available. Analyze a message first.")

    st.caption(
        "History is stored in the current Streamlit session. "
        "It is not a permanent database."
    )

# ==========================================
# 17. ABOUT SCAMSHIELD
# ==========================================

elif page == "About ScamShield":

    st.subheader("ℹ️ About ScamShield")

    st.markdown("""
    ### 🛡️ ScamShield 5.0

    **Smart Job & Internship Safety Platform**

    ScamShield is a student mini project designed to help
    students and job seekers identify suspicious recruitment
    messages and learn safer job application practices.

    ### 🎯 Project Objectives

    - Identify suspicious recruitment keywords.
    - Detect common job and internship scam warning signs.
    - Calculate a risk score.
    - Screen common suspicious URL patterns.
    - Provide recruitment safety guidance.
    - Maintain session-based analysis history.

    ### ⚙️ Technology Stack

    | Technology | Purpose |
    |---|---|
    | Python | Programming Language |
    | Streamlit | Web Application |
    | Regular Expressions | Text Matching |
    | URL Parsing | Website Pattern Screening |
    | Session State | Temporary History |
    | Rule-Based Analysis | Risk Assessment |

    ### 🚀 Future Enhancements

    - Machine Learning-based scam classification.
    - Natural Language Processing.
    - Live website reputation API integration.
    - Verified company database.
    - Permanent user accounts and analysis storage.
    """)

    st.info(
        "ScamShield is an educational screening prototype. "
        "It cannot guarantee that a job or website is genuine or fraudulent."
    )

# ==========================================
# 18. FOOTER
# ==========================================

st.divider()

st.markdown("""
<div class="footer">
    🛡️ <b>ScamShield 5.0</b>
    <br><br>
    Smart Job & Internship Safety Platform
    <br><br>
    Building Safer Job Opportunities
    <br>
    <small>Educational prototype | Rule-based screening</small>
</div>
""", unsafe_allow_html=True)
