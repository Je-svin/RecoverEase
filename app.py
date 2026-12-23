
import streamlit as st

from modules.questionnaire import render_questionnaire
from modules.recovery import (
    get_recovery_guide,
    get_personalized_recommendations
)
from modules.language import get_ui_text
from database.db import create_database, save_response


# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="RecoverEase",
    page_icon="🛡️",
    layout="centered"
)


# ==================================================
# 2. CUSTOM CSS
# ==================================================

st.markdown("""
<style>

.stApp {
    background-color: #F5F8FC;
}

.block-container {
    max-width: 1050px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    color: #183B63;
    font-weight: 700;
}

p, li {
    color: #475569;
    line-height: 1.7;
}

.stButton > button,
.stLinkButton > a {
    background-color: #2563EB;
    color: white !important;
    border: none;
    border-radius: 10px;
    padding: 0.65rem 1.2rem;
    font-weight: 600;
}

.stButton > button:hover,
.stLinkButton > a:hover {
    background-color: #1D4ED8;
    color: white !important;
}

[data-testid="stAlert"] {
    border-radius: 12px;
    border: none;
}

[data-testid="stSidebar"] {
    background-color: #EAF1FA;
}

.stRadio {
    background-color: white;
    padding: 14px;
    border-radius: 10px;
}

hr {
    border-color: #DCE5F0;
}

footer {
    visibility: hidden;
}

[data-testid="stHeader"] {
    background: transparent;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# 3. DATABASE INITIALIZATION
# ==================================================

create_database()


# ==================================================
# 4. SESSION STATE
# ==================================================

defaults = {
    "language": "English",
    "recovery_started": False,
    "questionnaire_submitted": False,
    "response_saved": False
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ==================================================
# 5. LANGUAGE SELECTION
# ==================================================

language_options = {
    "English": "English",
    "മലയാളം": "Malayalam",
    "हिन्दी": "Hindi",
    "தமிழ்": "Tamil"
}

with st.sidebar:

    st.title("🌐 Language")

    selected_language = st.selectbox(
        "Choose your language",
        options=list(language_options.keys()),
        index=list(language_options.values()).index(
            st.session_state.language
        )
    )

    language = language_options[selected_language]

    st.session_state.language = language

    text = get_ui_text(language)

    st.divider()

    st.markdown("### 🛡️ RecoverEase")

    st.caption(
        "Your trusted guide to recovering a hacked Instagram account."
    )


# ==================================================
# 6. HOMEPAGE HERO SECTION
# ==================================================

st.html("""
<div style="
    background: linear-gradient(135deg, #102A43, #2563EB);
    padding: 42px 35px;
    border-radius: 20px;
    margin-bottom: 28px;
">

    <div style="
        font-size: 15px;
        font-weight: 600;
        color: #BFDBFE;
        margin-bottom: 12px;
    ">
        🛡️ YOUR ACCOUNT SAFETY MATTERS
    </div>

    <h1 style="
        color: #FFFFFF;
        font-size: 38px;
        font-weight: 800;
        margin-bottom: 12px;
    ">
        RecoverEase
    </h1>

    <p style="
        color: #E2E8F0;
        font-size: 17px;
        margin-bottom: 0;
    ">
        Your trusted guide to recovering a hacked Instagram account.
    </p>

</div>
""")


# ==================================================
# 7. WELCOME SECTION
# ==================================================

if not st.session_state.recovery_started:

    st.header(text.get("welcome", "Welcome!"))

    st.write(text.get(
        "description",
        "Has someone hacked your Instagram account? "
        "Don't worry. RecoverEase will guide you through "
        "the official recovery process step by step."
    ))

    st.info(text.get(
        "note",
        "You don't need technical knowledge to use RecoverEase."
    ))

    st.warning(text.get(
        "warning",
        "Never share your Instagram password, OTP, "
        "or recovery codes with anyone."
    ))


# ==================================================
# 8. START RECOVERY
# ==================================================

if not st.session_state.recovery_started:

    if st.button(
        text.get("start", "Start Recovery"),
        use_container_width=True
    ):

        st.session_state.recovery_started = True
        st.session_state.questionnaire_submitted = False
        st.session_state.response_saved = False

        st.session_state.pop("selected_issue", None)
        st.session_state.pop("followup_answers", None)
        st.session_state.pop("email_status", None)

        st.rerun()


# ==================================================
# 9. QUESTIONNAIRE
# ==================================================

if st.session_state.recovery_started:

    st.divider()

    st.subheader(
        text.get("recovery_title", "Let's understand your problem")
    )

    questionnaire_result = render_questionnaire(language)

    if questionnaire_result:

        st.session_state.questionnaire_submitted = True

        st.rerun()


# ==================================================
# 10. RECOVERY RESULTS
# ==================================================

if st.session_state.questionnaire_submitted:

    issue = st.session_state.get(
        "selected_issue",
        "unknown"
    )

    answers = st.session_state.get(
        "followup_answers",
        ["unsure", "unsure"]
    )

    st.divider()

    st.title("📋 Recovery Guidance")

    # ----------------------------------------------
    # SELECTED PROBLEM
    # ----------------------------------------------

    issue_labels = {
        "password": "Password changed or forgotten",
        "email": "Email address changed",
        "phone": "Phone number changed",
        "login": "Unable to log in",
        "takeover": "Account taken over",
        "messages": "Suspicious messages or activity",
        "disabled": "Account disabled",
        "unknown": "Other account problem"
    }

    st.markdown("### Selected Problem")

    st.info(
        issue_labels.get(issue, "Other account problem")
    )

    # ----------------------------------------------
    # SAVE RESPONSE
    # ----------------------------------------------

    if not st.session_state.response_saved:

        try:

            save_response(
                issue,
                answers,
                language
            )

            st.session_state.response_saved = True

        except Exception as error:

            st.warning(
                "Your response could not be saved. "
                "Your recovery guidance is still available."
            )

    # ----------------------------------------------
    # GENERAL RECOVERY GUIDE
    # ----------------------------------------------

    st.markdown(
        "### " + text.get("steps_title", "Recovery Steps")
    )

    guide = get_recovery_guide(
        issue,
        language
    )

    if isinstance(guide, dict):

        heading = guide.get("heading")

        if heading:
            st.markdown(f"#### {heading}")

        for index, step in enumerate(
            guide.get("steps", []),
            start=1
        ):
            st.markdown(f"**{index}.** {step}")

    elif isinstance(guide, list):

        for index, step in enumerate(guide, start=1):
            st.markdown(f"**{index}.** {step}")

    else:
        st.write(guide)

    # ----------------------------------------------
    # PERSONALIZED RECOMMENDATIONS
    # ----------------------------------------------

    st.divider()

    recommendations = get_personalized_recommendations(
        issue,
        answers,
        language
    )

    if recommendations:

        st.subheader(
            recommendations.get(
                "heading",
                "Personalized Recommendations"
            )
        )

        for index, step in enumerate(
            recommendations.get("steps", []),
            start=1
        ):
            st.markdown(f"**{index}.** {step}")

    # ----------------------------------------------
    # ANSWER SUMMARY
    # ----------------------------------------------

    st.divider()

    st.subheader("Your Answers")

    answer_labels = {
        "yes": {
            "English": "Yes",
            "Malayalam": "അതെ",
            "Hindi": "हाँ",
            "Tamil": "ஆம்"
        },
        "no": {
            "English": "No",
            "Malayalam": "ഇല്ല",
            "Hindi": "नहीं",
            "Tamil": "இல்லை"
        },
        "unsure": {
            "English": "Not sure",
            "Malayalam": "ഉറപ്പില്ല",
            "Hindi": "पता नहीं",
            "Tamil": "தெரியவில்லை"
        }
    }

    for index, answer in enumerate(answers, start=1):

        translated_answer = answer_labels.get(
            answer,
            answer_labels["unsure"]
        ).get(language, answer)

        st.write(
            f"**Question {index}:** {translated_answer}"
        )

    # ----------------------------------------------
    # OFFICIAL INSTAGRAM RECOVERY
    # ----------------------------------------------

    st.divider()

    st.subheader("🔗 Official Instagram Recovery")

    st.write(
        "Continue your recovery through Instagram's official "
        "hacked-account recovery page."
    )

    st.link_button(
        text.get(
            "official_link",
            "Open Instagram Recovery"
        ),
        "https://www.instagram.com/hacked/",
        use_container_width=True
    )

    # ----------------------------------------------
    # SECURITY REMINDERS
    # ----------------------------------------------

    st.divider()

    st.subheader("🔐 Security Reminders")

    reminders = [
        "Never share your Instagram password with anyone.",
        "Never share your OTP or recovery codes.",
        "Only use official Instagram recovery links.",
        "RecoverEase never asks for your Instagram login details."
    ]

    for reminder in reminders:
        st.markdown(f"✓ {reminder}")

    # ----------------------------------------------
    # DISCLAIMER
    # ----------------------------------------------

    st.info(
        "RecoverEase is an independent guidance tool. "
        "It cannot access, unlock, or recover Instagram accounts. "
        "Instagram alone verifies account ownership and "
        "decides whether an account can be recovered."
    )

    # ----------------------------------------------
    # RESTART
    # ----------------------------------------------

    st.divider()

    if st.button(
        text.get("restart", "Start Again"),
        use_container_width=True
    ):

        st.session_state.recovery_started = False
        st.session_state.questionnaire_submitted = False
        st.session_state.response_saved = False

        st.session_state.pop("selected_issue", None)
        st.session_state.pop("followup_answers", None)
        st.session_state.pop("email_status", None)

        st.rerun()


# ==================================================
# 11. FOOTER
# ==================================================

st.divider()

st.html("""
<div style="
    text-align: center;
    color: #64748B;
    padding: 15px;
    font-size: 13px;
">
    🛡️ RecoverEase | Your Account Safety Matters
</div>
""")
