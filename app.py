import streamlit as st

st.set_page_config(
    page_title="ScamShield",
    page_icon="🛡️"
)

st.title("🛡️ ScamShield")
st.subheader("Fake Job & Internship Detector")

st.write(
    "Check suspicious job and internship messages "
    "for common scam warning signs."
)

message = st.text_area(
    "Paste the job or internship description here:"
)

if st.button("Check Message"):
    if message.strip():
        warning_words = [
            "registration fee",
            "pay now",
            "processing fee",
            "guaranteed job",
            "urgent payment",
            "no interview"
        ]

        found = [
            word for word in warning_words
            if word in message.lower()
        ]

        if found:
            st.error("⚠️ Potential Scam Warning!")
            st.write("Warning signs detected:")
            for word in found:
                st.write("- " + word)
            st.info(
                "Be careful. Verify the company "
                "before sharing money or personal details."
            )
        else:
            st.success("No listed warning signs detected.")
            st.info(
                "This does not guarantee the opportunity "
                "is genuine. Verify the employer independently."
            )
    else:
        st.warning("Please enter a job description.")

st.caption("ScamShield | Student Mini Project")
