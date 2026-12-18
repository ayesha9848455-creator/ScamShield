import streamlit as st
import re
import ipaddress
import pandas as pd
from urllib.parse import urlparse
from datetime import datetime

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="ScamShield | Job & Internship Safety",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# GLASSMORPHISM CSS DESIGN
# =====================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(circle at 10% 10%, #263b72 0%, transparent 35%),
        radial-gradient(circle at 90% 80%, #49346e 0%, transparent 35%),
        linear-gradient(135deg, #10182f 0%, #17213d 50%, #111a32 100%);
    color: #f4f6ff;
}

header[data-testid="stHeader"] {
    background: rgba(15, 23, 42, 0.25);
}

section[data-testid="stSidebar"] {
    background: rgba(15, 23, 42, 0.92);
    border-right: 1px solid rgba(255,255,255,0.12);
}

section[data-testid="stSidebar"] * {
    color: #eef2ff;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.glass-card {
    background: rgba(255,255,255,0.075);
    border: 1px solid rgba(255,255,255,0.15);
    border-radius: 18px;
    padding: 22px;
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    box-shadow: 0 8px 32px rgba(0,0,0,0.18);
    margin-bottom: 16px;
}

.hero-card {
    background: linear-gradient(
        120deg,
        rgba(76,110,245,0.28),
        rgba(160,92,255,0.16)
    );
    border: 1px solid rgba(255,255,255,0.18);
    border-radius: 24px;
    padding: 30px;
    margin-bottom: 25px;
    box-shadow: 0 12px 40px rgba(0,0,0,0.22);
}

.hero-title {
    font-size: 34px;
    font-weight: 800;
    color: #ffffff;
    margin-bottom: 8px;
}

.hero-subtitle {
    color: #d5ddf7;
    font-size: 15px;
    line-height: 1.7;
}

.metric-card {
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,255,255,0.15);
    border-radius: 18px;
    padding: 20px;
    min-height: 125px;
    box-shadow: 0 8px 28px rgba(0,0,0,0.16);
}

.metric-icon {
    font-size: 25px;
}

.metric-label {
    color: #c4cce5;
    font-size: 13px;
    margin-top: 10px;
}

.metric-value {
    color: #ffffff;
    font-size: 29px;
    font-weight: 800;
    margin-top: 3px;
}

.section-heading {
    font-size: 22px;
    font-weight: 700;
    color: #ffffff;
    margin: 12px 0 16px 0;
}

.small-muted {
    color: #bdc8e5;
    font-size: 13px;
}

.status-safe {
    color: #75e6b1;
    font-weight: 700;
}

.status-medium {
    color: #ffd479;
    font-weight: 700;
}

.status-high {
    color: #ff8d9b;
    font-weight: 700;
}

/* BUTTONS */

div.stButton > button {
    background: linear-gradient(110deg, #5478ff, #9568ff);
    color: white;
    border: 0;
    border-radius: 10px;
    padding: 0.55rem 1.2rem;
    font-weight: 700;
    transition: 0.2s ease;
}

div.stButton > button:hover {
    background: linear-gradient(110deg, #6b8aff, #a77cff);
    color: white;
    border: 0;
    transform: translateY(-1px);
}

/* INPUTS */

.stTextArea textarea,
.stTextInput input {
    background: rgba(255,255,255,0.08) !important;
    color: white !important;
    border: 1px solid rgba(255,255,255,0.18) !important;
    border-radius: 10px !important;
}

.stTextArea textarea::placeholder,
.stTextInput input::placeholder {
    color: #b9c4df !important;
}

/* LANGUAGE DROPDOWN FIX */

div[data-baseweb="select"] > div {
    background-color: rgba(255,255,255,0.10) !important;
    border: 1px solid rgba(255,255,255,0.25) !important;
}

div[data-baseweb="select"] * {
    color: #ffffff !important;
}

div[data-baseweb="popover"],
div[data-baseweb="menu"],
ul[role="listbox"] {
    background-color: #192542 !important;
}

div[role="option"],
li[role="option"] {
    background-color: #192542 !important;
    color: #ffffff !important;
}

div[role="option"]:hover,
li[role="option"]:hover {
    background-color: #344b78 !important;
    color: #ffffff !important;
}

/* TABS */

.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
}

.stTabs [data-baseweb="tab"] {
    background: rgba(255,255,255,0.06);
    border-radius: 8px;
    color: white;
}

hr {
    border-color: rgba(255,255,255,0.15);
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# =====================================================
# SESSION STATE
# =====================================================

if "history" not in st.session_state:
    st.session_state.history = []

if "url_history" not in st.session_state:
    st.session_state.url_history = []


# =====================================================
# LANGUAGE SETTINGS
# =====================================================

translations = {
    "English": {
        "dashboard": "Dashboard",
        "analyzer": "Message Analyzer",
        "website": "Website Safety Checker",
        "assistant": "Scam Awareness Assistant",
        "tips": "Safety Tips",
        "history": "Analysis History",
        "about": "About ScamShield"
    },
    "Hindi": {
        "dashboard": "डैशबोर्ड",
        "analyzer": "मैसेज विश्लेषक",
        "website": "वेबसाइट सुरक्षा जांच",
        "assistant": "स्कैम जागरूकता सहायक",
        "tips": "सुरक्षा सुझाव",
        "history": "विश्लेषण इतिहास",
        "about": "ScamShield के बारे में"
    },
    "Telugu": {
        "dashboard": "డాష్‌బోర్డ్",
        "analyzer": "మెసేజ్ విశ్లేషణ",
        "website": "వెబ్‌సైట్ భద్రత తనిఖీ",
        "assistant": "స్కామ్ అవగాహన సహాయకుడు",
        "tips": "భద్రతా సూచనలు",
        "history": "విశ్లేషణ చరిత్ర",
        "about": "ScamShield గురించి"
    }
}


# =====================================================
# SCAM DETECTION RULES
# =====================================================

signals = {
    "registration fee": 25,
    "processing fee": 25,
    "security deposit": 25,
    "training fee": 20,
    "pay now": 20,
    "guaranteed job": 20,
    "no interview": 20,
    "limited time": 10,
    "urgent": 10,
    "whatsapp only": 10,
    "whatsapp": 5,
    "otp": 25,
    "password": 25,
    "bank details": 25,
    "upi": 15,
    "click here": 10,
    "offer letter immediately": 20,
    "selected without interview": 20,
    "refundable fee": 20,
    "personal details": 10
}


def analyze_message(message):
    text = message.lower()
    score = 0
    found_signals = []

    for phrase, weight in signals.items():
        if phrase in text:
            score += weight
            found_signals.append((phrase, weight))

    score = min(score, 100)

    if score >= 50:
        risk = "High Risk"
        recommendation = (
            "Do not pay money or share personal information. "
            "Verify the company through its official website."
        )
    elif score >= 25:
        risk = "Medium Risk"
        recommendation = (
            "Be careful. Verify the recruiter, company details, "
            "and job description before proceeding."
        )
    else:
        risk = "Low Risk"
        recommendation = (
            "No major warning keywords were detected. "
            "Still verify the opportunity independently."
        )

    return score, risk, found_signals, recommendation


# =====================================================
# WEBSITE URL CHECKER
# =====================================================

def check_url(url):

    score = 0
    warnings = []

    original_url = url.strip()

    if not original_url:
        return 0, "No URL", ["Please enter a website URL."]

    if not re.match(r"^https?://", original_url, re.IGNORECASE):
        original_url = "https://" + original_url

    try:
        parsed = urlparse(original_url)
        domain = parsed.hostname

        if not domain:
            return 0, "Invalid URL", ["The URL format appears invalid."]

        if parsed.scheme != "https":
            score += 15
            warnings.append("Website does not use HTTPS.")

        if len(original_url) > 100:
            score += 10
            warnings.append("Unusually long URL.")

        if "@" in original_url:
            score += 20
            warnings.append("URL contains an @ symbol.")

        if domain.startswith("xn--") or ".xn--" in domain:
            score += 20
            warnings.append("Domain uses punycode encoding.")

        try:
            ipaddress.ip_address(domain)
            score += 25
            warnings.append(
                "Website uses an IP address instead of a normal domain."
            )
        except ValueError:
            pass

        if domain.count("-") >= 3:
            score += 10
            warnings.append("Domain contains many hyphens.")

        if re.search(r"\d{5,}", domain):
            score += 10
            warnings.append(
                "Domain contains an unusually long number sequence."
            )

        suspicious_words = [
            "login", "verify", "free", "bonus",
            "prize", "secure-update", "claim",
            "urgent", "account-confirm"
        ]

        for word in suspicious_words:
            if word in original_url.lower():
                score += 10
                warnings.append(f"Suspicious keyword found: {word}")
                break

        score = min(score, 100)

        if score >= 50:
            result = "High Risk"
        elif score >= 25:
            result = "Medium Risk"
        else:
            result = "Low Risk"

        if not warnings:
            warnings.append(
                "No common suspicious URL patterns were detected."
            )

        return score, result, warnings

    except Exception:
        return 0, "Invalid URL", ["Unable to analyze this URL format."]


# =====================================================
# SIDEBAR NAVIGATION
# =====================================================

with st.sidebar:

    st.markdown("""
    <div style="text-align:center;padding:15px 5px 22px 5px;">
        <div style="font-size:48px;">🛡️</div>
        <div style="font-size:25px;font-weight:800;color:white;">
            ScamShield
        </div>
        <div style="font-size:12px;color:#aebbe0;">
            Smart Job & Internship Safety
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    language = st.selectbox(
        "🌐 Language",
        ["English", "Hindi", "Telugu"]
    )

    t = translations[language]

    page_options = [
        t["dashboard"],
        t["analyzer"],
        t["website"],
        t["assistant"],
        t["tips"],
        t["history"],
        t["about"]
    ]

    page = st.radio(
        "Navigation",
        page_options,
        label_visibility="collapsed"
    )

    st.markdown("---")

    st.markdown("""
    <div class="small-muted">
        Your digital safety companion.<br><br>
        Version 5.1
    </div>
    """, unsafe_allow_html=True)


# =====================================================
# COMMON DISPLAY FUNCTIONS
# =====================================================

def show_hero(title, subtitle):

    st.markdown(f"""
    <div class="hero-card">
        <div class="hero-title">{title}</div>
        <div class="hero-subtitle">{subtitle}</div>
    </div>
    """, unsafe_allow_html=True)


def metric_card(icon, label, value):

    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-icon">{icon}</div>
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
    </div>
    """, unsafe_allow_html=True)


def risk_color(risk):

    if risk == "High Risk":
        return "status-high"

    elif risk == "Medium Risk":
        return "status-medium"

    return "status-safe"


# =====================================================
# DASHBOARD
# =====================================================

if page == t["dashboard"]:

    show_hero(
        "🛡️ ScamShield Dashboard",
        "Your smart workspace for identifying suspicious job offers, "
        "internship messages, and website patterns."
    )

    message_history = st.session_state.history
    url_history = st.session_state.url_history

    total_messages = len(message_history)
    total_urls = len(url_history)
    total_analyses = total_messages + total_urls

    high_count = sum(
        1 for item in message_history
        if item["risk"] == "High Risk"
    )

    medium_count = sum(
        1 for item in message_history
        if item["risk"] == "Medium Risk"
    )

    low_count = sum(
        1 for item in message_history
        if item["risk"] == "Low Risk"
    )

    st.markdown(
        "<div class='section-heading'>Overview</div>",
        unsafe_allow_html=True
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card("🔍", "Total Analyses", total_analyses)

    with c2:
        metric_card("📩", "Messages Checked", total_messages)

    with c3:
        metric_card("🌐", "URLs Checked", total_urls)

    with c4:
        metric_card("🚨", "High-Risk Messages", high_count)

    st.markdown("<br>", unsafe_allow_html=True)

    # NEW DASHBOARD DESIGN

    left, right = st.columns([1.15, 0.85])

    with left:

        st.markdown("""
        <div class="glass-card">
            <div style="font-size:19px;font-weight:700;">
                📊 Your Safety Journey
            </div>
            <div class="small-muted">
                An overview of your message analysis activity
            </div>
        </div>
        """, unsafe_allow_html=True)

        if message_history:

            chart_data = pd.DataFrame({
                "Risk Level": [
                    "High Risk",
                    "Medium Risk",
                    "Low Risk"
                ],
                "Messages": [
                    high_count,
                    medium_count,
                    low_count
                ]
            }).set_index("Risk Level")

            st.bar_chart(chart_data)

        else:

            st.markdown("""
            <div class="glass-card"
                 style="text-align:center;padding:35px 20px;">

                <div style="font-size:48px;">🔎</div>

                <div style="font-size:20px;font-weight:700;margin:12px 0;">
                    Your journey starts here!
                </div>

                <div class="small-muted">
                    No messages analyzed yet. Start by checking a job offer
                    or internship message using ScamShield.
                </div>

            </div>
            """, unsafe_allow_html=True)

    with right:

        flagged_count = high_count + medium_count

        st.markdown(f"""
        <div class="glass-card">

            <div style="font-size:20px;font-weight:800;">
                🧠 Safety Intelligence
            </div>

            <div class="small-muted" style="margin-top:5px;">
                Your current platform insights
            </div>

            <hr>

            <div style="font-size:13px;color:#bdc8e5;">
                Total safety checks
            </div>

            <div style="font-size:32px;font-weight:800;color:#ffffff;">
                {total_analyses}
            </div>

            <hr>

            <div style="font-size:13px;color:#bdc8e5;">
                Messages requiring closer review
            </div>

            <div style="font-size:28px;font-weight:800;color:#ffd479;">
                {flagged_count}
            </div>

            <hr>

            <div style="font-size:13px;color:#bdc8e5;">
                Website pattern checks completed
            </div>

            <div style="font-size:28px;font-weight:800;color:#8cc9ff;">
                {total_urls}
            </div>

        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="glass-card">

            <div style="font-size:19px;font-weight:800;">
                ✅ Quick Safety Checklist
            </div>

            <div class="small-muted"
                 style="line-height:2.2;margin-top:10px;">

                🔐 Never share OTPs or passwords<br>
                💳 Avoid unexpected job fees<br>
                🌐 Verify official company websites<br>
                📧 Check recruiter email addresses<br>
                📄 Read offer letters carefully

            </div>

        </div>
        """, unsafe_allow_html=True)

    # RECENT ACTIVITY

    st.markdown(
        "<div class='section-heading'>Recent Activity</div>",
        unsafe_allow_html=True
    )

    if message_history:

        recent = message_history[-5:][::-1]

        recent_df = pd.DataFrame([
            {
                "Date & Time": item["time"],
                "Message": item["message"][:55] + (
                    "..." if len(item["message"]) > 55 else ""
                ),
                "Risk": item["risk"],
                "Score": item["score"]
            }
            for item in recent
        ])

        st.dataframe(
            recent_df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "No recent activity. Start by analyzing your first message."
        )

    st.markdown("""
    <div class="glass-card">
        <div style="font-size:18px;font-weight:700;">
            💡 ScamShield Safety Reminder
        </div>
        <p class="small-muted">
            Never pay money to secure a job or internship without
            independent verification. Never share OTPs, passwords,
            or banking credentials with recruiters.
        </p>
    </div>
    """, unsafe_allow_html=True)


# =====================================================
# MESSAGE ANALYZER
# =====================================================

elif page == t["analyzer"]:

    show_hero(
        "📩 Message Analyzer",
        "Check job offers and internship messages for common scam warning signs."
    )

    st.markdown(
        "<div class='section-heading'>Enter Your Message</div>",
        unsafe_allow_html=True
    )

    samples = {
        "Select a sample message": "",

        "Suspicious Internship": (
            "Congratulations! You are selected for an internship. "
            "Pay registration fee 2999 now. No interview required. "
            "Limited time offer."
        ),

        "Fake Job Offer": (
            "You are selected for the job. Pay processing fee to receive "
            "your offer letter immediately. Guaranteed job."
        ),

        "WhatsApp Recruitment": (
            "Urgent! Apply now through WhatsApp only. "
            "Pay a registration fee to confirm your position."
        ),

        "Normal Internship": (
            "Thank you for applying for our internship. "
            "Please visit our official careers portal for details. "
            "The selection process includes an interview. "
            "There is no application fee."
        )
    }

    selected_sample = st.selectbox(
        "Try a sample message",
        list(samples.keys())
    )

    message = st.text_area(
        "Paste the job or internship message here",
        value=samples[selected_sample],
        height=180,
        placeholder="Paste your message here..."
    )

    if st.button("🔍 Analyze Message", use_container_width=True):

        if not message.strip():

            st.warning("Please enter a message first.")

        else:

            score, risk, found, recommendation = analyze_message(message)

            st.session_state.history.append({
                "time": datetime.now().strftime("%d-%m-%Y %H:%M"),
                "message": message,
                "risk": risk,
                "score": score,
                "warnings": [item[0] for item in found]
            })

            st.markdown("---")

            st.markdown(
                "<div class='section-heading'>Analysis Result</div>",
                unsafe_allow_html=True
            )

            a, b = st.columns(2)

            with a:
                st.metric("Risk Score", f"{score}/100")

            with b:

                st.markdown(
                    f"""
                    <div class="glass-card">
                        <div class="small-muted">
                            Risk Classification
                        </div>
                        <div class="{risk_color(risk)}"
                             style="font-size:25px;margin-top:10px;">
                            {risk}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            st.progress(score / 100)

            if found:

                st.markdown("### ⚠️ Warning Signs Detected")

                for phrase, weight in found:

                    st.warning(
                        f"**{phrase.title()}** — Risk weight: {weight}"
                    )

            else:

                st.success(
                    "No listed warning keywords were detected."
                )

            st.markdown("### 💡 Recommendation")

            st.info(recommendation)

            report = f"""
SCAMSHIELD - MESSAGE ANALYSIS REPORT
====================================

Date: {datetime.now().strftime("%d-%m-%Y %H:%M")}

Message:
{message}

Risk Score: {score}/100
Risk Classification: {risk}

Warning Signs:
{', '.join([item[0] for item in found]) if found else 'No listed warning keywords detected.'}

Recommendation:
{recommendation}

Note:
This report is generated by a rule-based educational prototype.
A low score does not prove that a message or job offer is genuine.
Please independently verify every opportunity.
"""

            st.download_button(
                "⬇️ Download Analysis Report",
                data=report,
                file_name="ScamShield_Analysis_Report.txt",
                mime="text/plain",
                use_container_width=True
            )


# =====================================================
# WEBSITE SAFETY CHECKER
# =====================================================

elif page == t["website"]:

    show_hero(
        "🌐 Website Safety Checker",
        "Inspect website addresses for common suspicious URL patterns."
    )

    st.markdown(
        "<div class='section-heading'>Check a Website URL</div>",
        unsafe_allow_html=True
    )

    url = st.text_input(
        "Enter website URL",
        placeholder="https://example.com"
    )

    if st.button("🔍 Check Website", use_container_width=True):

        if not url.strip():

            st.warning("Please enter a website URL.")

        else:

            score, result, warnings = check_url(url)

            st.session_state.url_history.append({
                "time": datetime.now().strftime("%d-%m-%Y %H:%M"),
                "url": url,
                "risk": result,
                "score": score
            })

            st.markdown("---")

            st.markdown("### Website Analysis Result")

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Pattern Risk Score", f"{score}/100")

            with col2:

                st.markdown(
                    f"""
                    <div class="glass-card">
                        <div class="small-muted">
                            Pattern Classification
                        </div>
                        <div class="{risk_color(result)}"
                             style="font-size:24px;margin-top:10px;">
                            {result}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            st.progress(score / 100)

            st.markdown("### ⚠️ Findings")

            for warning in warnings:
                st.warning(warning)

            st.info(
                "This tool only checks URL patterns. It does not open the "
                "website, verify its owner, or check live malware and fraud "
                "databases. A low score does not prove a website is safe."
            )


# =====================================================
# SCAM AWARENESS ASSISTANT
# =====================================================

elif page == t["assistant"]:

    show_hero(
        "🤖 Scam Awareness Assistant",
        "Get simple guidance about common job, internship, and online recruitment scams."
    )

    st.markdown(
        "<div class='section-heading'>Ask a Safety Question</div>",
        unsafe_allow_html=True
    )

    question = st.text_input(
        "Your question",
        placeholder="Example: Should I pay a registration fee?"
    )

    if st.button("Ask Assistant", use_container_width=True):

        if not question.strip():

            st.warning("Please enter a question.")

        else:

            q = question.lower()

            if any(word in q for word in [
                "fee", "pay", "money", "payment"
            ]):

                answer = (
                    "Be cautious if a recruiter asks you to pay a registration, "
                    "processing, training, or security fee. Verify the company "
                    "using its official website and contact details before "
                    "taking any action."
                )

            elif any(word in q for word in [
                "otp", "password", "bank", "upi"
            ]):

                answer = (
                    "Never share your OTP, password, UPI PIN, card details, "
                    "or banking credentials with a recruiter. Genuine hiring "
                    "processes should not require these secrets."
                )

            elif any(word in q for word in [
                "whatsapp", "telegram", "chat"
            ]):

                answer = (
                    "Be careful with recruitment conducted only through "
                    "messaging apps. Verify the recruiter through the company's "
                    "official careers page and official contact information."
                )

            elif any(word in q for word in [
                "offer", "selected", "job", "internship"
            ]):

                answer = (
                    "Check the company's official website, recruiter email "
                    "domain, job description, interview process, and contact "
                    "details. Do not trust an offer only because it looks official."
                )

            elif any(word in q for word in [
                "link", "url", "website", "site"
            ]):

                answer = (
                    "Check the spelling of the domain and avoid unknown links. "
                    "Do not enter passwords or financial details on suspicious "
                    "websites. HTTPS alone does not guarantee that a website is genuine."
                )

            else:

                answer = (
                    "Stay alert and verify the company independently. Never "
                    "share confidential information or pay unexpected fees. "
                    "If you suspect fraud, save the evidence and report it "
                    "through the appropriate official channel."
                )

            st.markdown("### 💬 Assistant Response")

            st.markdown(
                f'<div class="glass-card">{answer}</div>',
                unsafe_allow_html=True
            )

    st.caption(
        "This is a predefined keyword-based awareness assistant, "
        "not a live AI chatbot."
    )


# =====================================================
# SAFETY TIPS
# =====================================================

elif page == t["tips"]:

    show_hero(
        "🔐 Online Safety Tips",
        "Simple habits to protect yourself while applying for jobs and internships."
    )

    tips = [
        (
            "💳 Never Pay to Get a Job",
            "Be cautious of registration fees, processing fees, security "
            "deposits, and other unexpected payments."
        ),
        (
            "🔑 Protect Your OTP and Password",
            "Never share OTPs, passwords, UPI PINs, or banking credentials."
        ),
        (
            "🌐 Verify the Official Website",
            "Check the domain spelling and use the company's official careers page."
        ),
        (
            "📧 Check Recruiter Email Addresses",
            "Look carefully at the sender's email domain and verify the recruiter."
        ),
        (
            "📄 Read the Offer Carefully",
            "Check the job description, company details, selection process, and terms."
        ),
        (
            "📱 Be Careful with Messaging Apps",
            "Do not trust a job offer only because someone contacted you through WhatsApp or Telegram."
        ),
        (
            "🧾 Keep Evidence",
            "Save suspicious messages, emails, phone numbers, and payment requests."
        ),
        (
            "🚨 Report Suspected Cyber Fraud",
            "In India, you can report cyber financial fraud through the official "
            "cybercrime portal or helpline 1930."
        )
    ]

    for title, description in tips:

        st.markdown(f"""
        <div class="glass-card">
            <div style="font-size:17px;font-weight:700;">
                {title}
            </div>
            <div class="small-muted" style="margin-top:8px;">
                {description}
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="glass-card">
        <div style="font-size:18px;font-weight:700;">
            🛡️ Remember
        </div>
        <div class="small-muted" style="margin-top:8px;">
            If an opportunity sounds too good to be true, pause and verify it
            before sharing information or making payments.
        </div>
    </div>
    """, unsafe_allow_html=True)


# =====================================================
# ANALYSIS HISTORY
# =====================================================

elif page == t["history"]:

    show_hero(
        "📚 Analysis History",
        "Review the messages and website addresses checked during this session."
    )

    tab1, tab2 = st.tabs([
        "📩 Message History",
        "🌐 Website History"
    ])

    with tab1:

        st.markdown("### Message Analysis Records")

        if st.session_state.history:

            history_df = pd.DataFrame([
                {
                    "Date & Time": item["time"],
                    "Message": item["message"],
                    "Risk": item["risk"],
                    "Score": item["score"]
                }
                for item in st.session_state.history[::-1]
            ])

            st.dataframe(
                history_df,
                use_container_width=True,
                hide_index=True
            )

            csv_data = history_df.to_csv(
                index=False
            ).encode("utf-8")

            st.download_button(
                "⬇️ Download Message History",
                data=csv_data,
                file_name="ScamShield_Message_History.csv",
                mime="text/csv"
            )

        else:

            st.info(
                "No message analysis records available in this session."
            )

    with tab2:

        st.markdown("### Website Analysis Records")

        if st.session_state.url_history:

            url_df = pd.DataFrame([
                {
                    "Date & Time": item["time"],
                    "URL": item["url"],
                    "Risk": item["risk"],
                    "Score": item["score"]
                }
                for item in st.session_state.url_history[::-1]
            ])

            st.dataframe(
                url_df,
                use_container_width=True,
                hide_index=True
            )

            csv_data = url_df.to_csv(
                index=False
            ).encode("utf-8")

            st.download_button(
                "⬇️ Download Website History",
                data=csv_data,
                file_name="ScamShield_Website_History.csv",
                mime="text/csv"
            )

        else:

            st.info(
                "No website analysis records available in this session."
            )

    st.caption(
        "History is stored in the current Streamlit session. "
        "It is not a permanent database."
    )


# =====================================================
# ABOUT SCAMSHIELD
# =====================================================

elif page == t["about"]:

    show_hero(
        "ℹ️ About ScamShield",
        "Smart Job & Internship Safety Platform"
    )

    st.markdown("""
    <div class="glass-card">

        <div style="font-size:21px;font-weight:800;">
            🛡️ What is ScamShield?
        </div>

        <p class="small-muted" style="line-height:1.8;">
            ScamShield is a student-focused safety platform designed to help
            job seekers and students identify common warning signs in suspicious
            job offers, internship messages, and website addresses.
        </p>

    </div>

    <div class="glass-card">

        <div style="font-size:19px;font-weight:700;">
            ✨ Key Features
        </div>

        <ul class="small-muted" style="line-height:2;">
            <li>Job and internship message analysis</li>
            <li>Suspicious website URL pattern checking</li>
            <li>Scam awareness assistant</li>
            <li>Online safety tips</li>
            <li>Analysis history and downloadable reports</li>
            <li>English, Hindi, and Telugu navigation options</li>
            <li>Interactive dashboard and risk overview</li>
        </ul>

    </div>

    <div class="glass-card">

        <div style="font-size:19px;font-weight:700;">
            ⚙️ Technology Used
        </div>

        <p class="small-muted" style="line-height:2;">
            Python<br>
            Streamlit<br>
            Regular Expressions<br>
            Pandas<br>
            HTML and CSS
        </p>

    </div>

    <div class="glass-card">

        <div style="font-size:19px;font-weight:700;">
            🎯 Project Objective
        </div>

        <p class="small-muted" style="line-height:1.8;">
            To improve awareness of online recruitment scams and encourage
            students to verify job and internship opportunities before
            sharing personal information or making payments.
        </p>

    </div>

    <div class="glass-card">

        <div style="font-size:19px;font-weight:700;">
            ⚠️ Important Disclaimer
        </div>

        <p class="small-muted" style="line-height:1.8;">
            ScamShield is an educational prototype. Its message analyzer uses
            predefined keywords and rules. Its website checker inspects URL
            patterns only, and its awareness assistant uses predefined
            responses. These tools do not guarantee that a message, company,
            or website is genuine or fraudulent. Always verify independently.
        </p>

    </div>
    """, unsafe_allow_html=True)


# =====================================================
# FOOTER
# =====================================================

st.markdown("---")

st.markdown("""
<div style="text-align:center;color:#aebbe0;font-size:12px;padding:10px;">
    🛡️ ScamShield 5.1 | Smart Job & Internship Safety Platform<br>
    Stay Alert • Verify First • Stay Safe
</div>
""", unsafe_allow_html=True)
