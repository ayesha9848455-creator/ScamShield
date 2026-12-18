import streamlit as st
import pandas as pd
import re
import ipaddress
from urllib.parse import urlparse
from datetime import datetime


# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="ScamShield | Job & Internship Safety",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# 2. MIDNIGHT BLUE & CYAN GLASSMORPHISM THEME
# =========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

:root {
    --midnight: #071426;
    --navy: #0c1d35;
    --blue: #102b4c;
    --cyan: #36d9f5;
    --cyan-light: #8beaff;
    --text: #f2faff;
    --muted: #a9c3d8;
}

/* MAIN BACKGROUND */

.stApp {
    background:
        radial-gradient(circle at 8% 8%, rgba(0,190,230,0.15), transparent 30%),
        radial-gradient(circle at 90% 85%, rgba(30,100,190,0.20), transparent 35%),
        linear-gradient(135deg, #061222 0%, #0b1d34 55%, #071426 100%);
    color: var(--text);
}

header[data-testid="stHeader"] {
    background: rgba(5,18,35,0.35);
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* SIDEBAR */

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #071426, #0d2340);
    border-right: 1px solid rgba(54,217,245,0.22);
}

section[data-testid="stSidebar"] * {
    color: #effaff;
}

/* HERO */

.hero-card {
    background: linear-gradient(
        120deg,
        rgba(10,68,105,0.78),
        rgba(16,42,76,0.85)
    );
    border: 1px solid rgba(54,217,245,0.35);
    border-radius: 22px;
    padding: 28px;
    margin-bottom: 24px;
    box-shadow: 0 12px 40px rgba(0,0,0,0.28);
}

.hero-title {
    font-size: 32px;
    font-weight: 800;
    color: #ffffff;
}

.hero-subtitle {
    color: #b9e7f5;
    font-size: 14px;
    line-height: 1.7;
    margin-top: 8px;
}

/* GLASS CARDS */

.glass-card {
    background: rgba(13,42,68,0.68);
    border: 1px solid rgba(54,217,245,0.25);
    border-radius: 18px;
    padding: 22px;
    box-shadow: 0 8px 32px rgba(0,0,0,0.20);
    margin-bottom: 16px;
}

.metric-card {
    background: linear-gradient(
        145deg,
        rgba(17,55,87,0.92),
        rgba(8,30,52,0.92)
    );
    border: 1px solid rgba(54,217,245,0.28);
    border-radius: 17px;
    padding: 17px;
    min-height: 120px;
    box-shadow: 0 8px 28px rgba(0,0,0,0.20);
}

.metric-icon {
    font-size: 25px;
}

.metric-label {
    color: #a9cce0;
    font-size: 12px;
    margin-top: 10px;
}

.metric-value {
    color: #52e3fa;
    font-size: 28px;
    font-weight: 800;
    margin-top: 5px;
}

.section-heading {
    font-size: 22px;
    font-weight: 700;
    color: #65e6fb;
    margin: 20px 0 14px 0;
}

.small-muted {
    color: #a9c3d8;
    font-size: 13px;
}

/* RISK LABELS */

.status-safe {
    color: #62e7bd;
    font-weight: 700;
}

.status-medium {
    color: #ffd479;
    font-weight: 700;
}

.status-high {
    color: #ff8296;
    font-weight: 700;
}

/* LANGUAGE DROPDOWN */

div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    background-color: #102b49 !important;
    border: 1px solid #36d9f5 !important;
}

div[data-testid="stSelectbox"] div[data-baseweb="select"] * {
    color: #ffffff !important;
}

div[data-baseweb="popover"] {
    background-color: #102b49 !important;
}

ul[role="listbox"] {
    background-color: #102b49 !important;
}

li[role="option"] {
    background-color: #102b49 !important;
    color: #ffffff !important;
}

li[role="option"]:hover {
    background-color: #164c70 !important;
    color: #ffffff !important;
}

/* INPUTS */

.stTextInput input,
.stTextArea textarea {
    background-color: rgba(13,42,68,0.9) !important;
    color: white !important;
    border: 1px solid rgba(54,217,245,0.35) !important;
    border-radius: 10px !important;
}

.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #a9c3d8 !important;
}

/* BUTTONS */

.stButton > button {
    background: linear-gradient(110deg, #087eaa, #20c7e5);
    color: #031522;
    border: 1px solid rgba(139,234,255,0.5);
    border-radius: 10px;
    padding: 10px 18px;
    font-weight: 800;
    transition: 0.2s ease;
}

.stButton > button:hover {
    background: linear-gradient(110deg, #20c7e5, #75eaff);
    color: #031522;
    border: 1px solid #8beaff;
}

/* DOWNLOAD BUTTON */

.stDownloadButton > button {
    background: linear-gradient(110deg, #087eaa, #20c7e5);
    color: #031522;
    border: none;
    border-radius: 10px;
    font-weight: 700;
}

/* TABS */

.stTabs [data-baseweb="tab"] {
    color: #c9f4ff;
}

.stTabs [aria-selected="true"] {
    color: #36d9f5 !important;
}

.stTabs [data-baseweb="tab-highlight"] {
    background-color: #36d9f5;
}

/* DATA TABLE */

.stDataFrame {
    border: 1px solid rgba(54,217,245,0.2);
    border-radius: 12px;
}

/* PROGRESS BAR */

.stProgress > div > div > div > div {
    background-color: #36d9f5;
}

/* METRICS */

div[data-testid="stMetric"] {
    background: rgba(13,42,68,0.55);
    border: 1px solid rgba(54,217,245,0.2);
    border-radius: 12px;
    padding: 12px;
}

/* DIVIDERS */

hr {
    border-color: rgba(54,217,245,0.22);
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# =========================================================
# 3. SESSION STATE
# =========================================================

if "history" not in st.session_state:
    st.session_state.history = []

if "url_history" not in st.session_state:
    st.session_state.url_history = []


# =========================================================
# 4. LANGUAGE TRANSLATIONS
# =========================================================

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


# =========================================================
# 5. MESSAGE ANALYSIS RULES
# =========================================================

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


# =========================================================
# 6. WEBSITE URL ANALYSIS
# =========================================================

def check_url(url):

    score = 0
    warnings = []

    original_url = url.strip()

    if not original_url:
        return 0, "Invalid URL", ["Please enter a website URL."]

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


# =========================================================
# 7. COMMON DISPLAY FUNCTIONS
# =========================================================

def show_hero(title, subtitle):
    st.markdown(
        f"""
        <div class="hero-card">
            <div class="hero-title">{title}</div>
            <div class="hero-subtitle">{subtitle}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def metric_card(icon, label, value):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-icon">{icon}</div>
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def risk_color(risk):
    if risk == "High Risk":
        return "status-high"
    elif risk == "Medium Risk":
        return "status-medium"
    return "status-safe"


# =========================================================
# 8. SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown(
        """
        <div style="text-align:center;padding:15px 5px 20px 5px;">
            <div style="font-size:48px;">🛡️</div>
            <div style="font-size:25px;font-weight:800;color:white;">
                ScamShield
            </div>
            <div style="font-size:12px;color:#a9c3d8;">
                Smart Job & Internship Safety
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")

    language = st.selectbox(
        "🌐 Language",
        ["English", "Hindi", "Telugu"],
        key="language_select"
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

    st.caption("Your digital safety companion.")
    st.caption("ScamShield Version 5.3")


# =========================================================
# 9. DASHBOARD
# =========================================================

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
        '<div class="section-heading">Overview</div>',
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

    left, right = st.columns([1.15, 0.85])

    with left:

        with st.container(border=True):

            st.subheader("📊 Your Safety Journey")
            st.caption("An overview of your message analysis activity")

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

                st.bar_chart(chart_data, use_container_width=True)

            else:

                st.markdown("## 🔎")
                st.markdown("### Your journey starts here!")
                st.write(
                    "No messages analyzed yet. Start by checking a job "
                    "or internship message using ScamShield."
                )

    with right:

        with st.container(border=True):

            st.subheader("🧠 Safety Intelligence")
            st.caption("Your current platform insights")

            flagged_count = high_count + medium_count

            st.metric(
                "Total safety checks",
                total_analyses
            )

            st.metric(
                "Messages requiring closer review",
                flagged_count
            )

            st.metric(
                "Website pattern checks",
                total_urls
            )

        with st.container(border=True):

            st.subheader("✅ Quick Safety Checklist")

            st.markdown("""
            - 🔐 Never share OTPs or passwords.
            - 💳 Avoid unexpected job fees.
            - 🌐 Verify official company websites.
            - 📧 Check recruiter email addresses.
            - 📄 Read offer letters carefully.
            """)

    st.markdown(
        '<div class="section-heading">Recent Activity</div>',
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

    with st.container(border=True):

        st.subheader("💡 ScamShield Safety Reminder")

        st.write(
            "Never pay money to secure a job or internship without "
            "independent verification. Never share OTPs, passwords, "
            "or banking credentials with recruiters."
        )


# =========================================================
# 10. MESSAGE ANALYZER
# =========================================================

elif page == t["analyzer"]:

    show_hero(
        "📩 Message Analyzer",
        "Check job offers and internship messages for common scam warning signs."
    )

    st.subheader("Enter Your Message")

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
            st.subheader("Analysis Result")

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

                st.subheader("⚠️ Warning Signs Detected")

                for phrase, weight in found:
                    st.warning(
                        f"**{phrase.title()}** — Risk weight: {weight}"
                    )

            else:

                st.success(
                    "No listed warning keywords were detected."
                )

            st.subheader("💡 Recommendation")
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


# =========================================================
# 11. WEBSITE SAFETY CHECKER
# =========================================================

elif page == t["website"]:

    show_hero(
        "🌐 Website Safety Checker",
        "Inspect website addresses for common suspicious URL patterns."
    )

    st.subheader("Check a Website URL")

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
            st.subheader("Website Analysis Result")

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

            st.subheader("⚠️ Findings")

            for warning in warnings:
                st.warning(warning)

            st.info(
                "This tool only checks URL patterns. It does not open "
                "the website, verify its owner, or check live malware "
                "and fraud databases. A low score does not prove a "
                "website is safe."
            )


# =========================================================
# 12. SCAM AWARENESS ASSISTANT
# =========================================================

elif page == t["assistant"]:

    show_hero(
        "🤖 Scam Awareness Assistant",
        "Get simple guidance about common job, internship, and online recruitment scams."
    )

    st.subheader("Ask a Safety Question")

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

            st.subheader("💬 Assistant Response")

            with st.container(border=True):
                st.write(answer)

    st.caption(
        "This is a predefined keyword-based awareness assistant, "
        "not a live AI chatbot."
    )


# =========================================================
# 13. SAFETY TIPS
# =========================================================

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

        with st.container(border=True):
            st.subheader(title)
            st.write(description)

    with st.container(border=True):
        st.subheader("🛡️ Remember")
        st.write(
            "If an opportunity sounds too good to be true, pause and verify it "
            "before sharing information or making payments."
        )


# =========================================================
# 14. ANALYSIS HISTORY
# =========================================================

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

        st.subheader("Message Analysis Records")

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

        st.subheader("Website Analysis Records")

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


# =========================================================
# 15. ABOUT SCAMSHIELD
# =========================================================

elif page == t["about"]:

    show_hero(
        "ℹ️ About ScamShield",
        "Smart Job & Internship Safety Platform"
    )

    with st.container(border=True):

        st.subheader("🛡️ What is ScamShield?")

        st.write(
            "ScamShield is a student-focused safety platform designed "
            "to help job seekers and students identify common warning "
            "signs in suspicious job offers, internship messages, "
            "and website addresses."
        )

    with st.container(border=True):

        st.subheader("✨ Key Features")

        st.markdown("""
        - Job and internship message analysis
        - Suspicious website URL pattern checking
        - Scam awareness assistant
        - Online safety tips
        - Analysis history and downloadable reports
        - English, Hindi, and Telugu navigation options
        - Interactive dashboard and risk overview
        """)

    with st.container(border=True):

        st.subheader("⚙️ Technology Used")

        st.markdown("""
        - Python
        - Streamlit
        - Regular Expressions
        - Pandas
        - HTML and CSS
        """)

    with st.container(border=True):

        st.subheader("🎯 Project Objective")

        st.write(
            "To improve awareness of online recruitment scams and "
            "encourage students to verify job and internship opportunities "
            "before sharing personal information or making payments."
        )

    with st.container(border=True):

        st.subheader("⚠️ Important Disclaimer")

        st.write(
            "ScamShield is an educational prototype. Its message analyzer "
            "uses predefined keywords and rules. Its website checker inspects "
            "URL patterns only, and its awareness assistant uses predefined "
            "responses. These tools do not guarantee that a message, company, "
            "or website is genuine or fraudulent. Always verify independently."
        )


# =========================================================
# 16. FOOTER
# =========================================================

st.markdown("---")

st.markdown(
    """
    <div style="text-align:center;color:#a9c3d8;font-size:12px;padding:10px;">
        🛡️ ScamShield 5.3 | Smart Job & Internship Safety Platform<br>
        Stay Alert • Verify First • Stay Safe
    </div>
    """,
    unsafe_allow_html=True
)
