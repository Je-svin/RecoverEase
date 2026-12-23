
import streamlit as st


# ==================================================
# 1. TRANSLATED COMMON LABELS
# ==================================================

COMMON = {
    "English": {
        "yes": "Yes",
        "no": "No",
        "unsure": "Not sure",
        "submit": "Get Recovery Guide",
        "title": "Let's Understand Your Problem",
        "question": "What happened to your Instagram account?",
        "progress": "Questionnaire progress",
        "warning": "Never enter your password, OTP, or recovery codes.",
        "followup": "Follow-up Questions",
        "step": "Answer the questions below to receive relevant guidance.",
        "select_problem": "Select the problem that best describes your situation.",
        "required": "Please answer both follow-up questions."
    },

    "Malayalam": {
        "yes": "അതെ",
        "no": "ഇല്ല",
        "unsure": "ഉറപ്പില്ല",
        "submit": "വീണ്ടെടുക്കൽ മാർഗ്ഗനിർദ്ദേശം നേടുക",
        "title": "നിങ്ങളുടെ പ്രശ്നം മനസ്സിലാക്കാം",
        "question": "നിങ്ങളുടെ ഇൻസ്റ്റാഗ്രാം അക്കൗണ്ടിന് എന്താണ് സംഭവിച്ചത്?",
        "progress": "ചോദ്യാവലിയുടെ പുരോഗതി",
        "warning": "നിങ്ങളുടെ പാസ്‌വേഡ്, OTP, റിക്കവറി കോഡുകൾ എന്നിവ നൽകരുത്.",
        "followup": "തുടർ ചോദ്യങ്ങൾ",
        "step": "ശരിയായ മാർഗ്ഗനിർദ്ദേശം ലഭിക്കാൻ താഴെയുള്ള ചോദ്യങ്ങൾക്ക് ഉത്തരം നൽകുക.",
        "select_problem": "നിങ്ങളുടെ പ്രശ്നത്തിന് അനുയോജ്യമായത് തിരഞ്ഞെടുക്കുക.",
        "required": "ദയവായി രണ്ട് തുടർ ചോദ്യങ്ങൾക്കും ഉത്തരം നൽകുക."
    },

    "Hindi": {
        "yes": "हाँ",
        "no": "नहीं",
        "unsure": "पता नहीं",
        "submit": "रिकवरी गाइड प्राप्त करें",
        "title": "आइए आपकी समस्या समझते हैं",
        "question": "आपके Instagram अकाउंट के साथ क्या हुआ?",
        "progress": "प्रश्नावली की प्रगति",
        "warning": "अपना पासवर्ड, OTP या रिकवरी कोड दर्ज न करें।",
        "followup": "अनुवर्ती प्रश्न",
        "step": "सही मार्गदर्शन पाने के लिए नीचे दिए गए प्रश्नों के उत्तर दें।",
        "select_problem": "अपनी स्थिति से संबंधित समस्या चुनें।",
        "required": "कृपया दोनों अनुवर्ती प्रश्नों के उत्तर दें।"
    },

    "Tamil": {
        "yes": "ஆம்",
        "no": "இல்லை",
        "unsure": "தெரியவில்லை",
        "submit": "மீட்பு வழிகாட்டியைப் பெறவும்",
        "title": "உங்கள் பிரச்சினையைப் புரிந்துகொள்வோம்",
        "question": "உங்கள் Instagram கணக்கிற்கு என்ன நடந்தது?",
        "progress": "கேள்வித்தாள் முன்னேற்றம்",
        "warning": "உங்கள் கடவுச்சொல், OTP அல்லது மீட்பு குறியீட்டை உள்ளிட வேண்டாம்.",
        "followup": "தொடர்க் கேள்விகள்",
        "step": "சரியான வழிகாட்டுதலைப் பெற கீழே உள்ள கேள்விகளுக்குப் பதிலளிக்கவும்.",
        "select_problem": "உங்கள் நிலைக்கு ஏற்ற பிரச்சினையைத் தேர்ந்தெடுக்கவும்.",
        "required": "இரண்டு தொடர்க் கேள்விகளுக்கும் பதிலளிக்கவும்."
    }
}


# ==================================================
# 2. MAIN PROBLEM OPTIONS
# ==================================================

ISSUES = {
    "English": {
        "password": "Someone changed my password",
        "email": "My email address was changed",
        "phone": "My phone number was changed",
        "login": "I cannot log in to my account",
        "takeover": "Someone else is using my account",
        "messages": "Messages are being sent without my permission",
        "disabled": "My account has been disabled",
        "unknown": "I don't know what happened"
    },

    "Malayalam": {
        "password": "ആരോ എന്റെ പാസ്‌വേഡ് മാറ്റി",
        "email": "എന്റെ ഇമെയിൽ വിലാസം മാറ്റി",
        "phone": "എന്റെ ഫോൺ നമ്പർ മാറ്റി",
        "login": "എനിക്ക് അക്കൗണ്ടിൽ ലോഗിൻ ചെയ്യാൻ കഴിയുന്നില്ല",
        "takeover": "മറ്റൊരാൾ എന്റെ അക്കൗണ്ട് ഉപയോഗിക്കുന്നു",
        "messages": "എന്റെ അനുവാദമില്ലാതെ അക്കൗണ്ടിൽ നിന്ന് സന്ദേശങ്ങൾ അയക്കുന്നു",
        "disabled": "എന്റെ അക്കൗണ്ട് പ്രവർത്തനരഹിതമാക്കി",
        "unknown": "എന്താണ് സംഭവിച്ചതെന്ന് എനിക്കറിയില്ല"
    },

    "Hindi": {
        "password": "किसी ने मेरा पासवर्ड बदल दिया",
        "email": "मेरा ईमेल पता बदल दिया गया",
        "phone": "मेरा फोन नंबर बदल दिया गया",
        "login": "मैं अपने अकाउंट में लॉग इन नहीं कर पा रहा हूँ",
        "takeover": "कोई और मेरा अकाउंट इस्तेमाल कर रहा है",
        "messages": "मेरी अनुमति के बिना संदेश भेजे जा रहे हैं",
        "disabled": "मेरा अकाउंट निष्क्रिय कर दिया गया है",
        "unknown": "मुझे नहीं पता कि क्या हुआ"
    },

    "Tamil": {
        "password": "யாரோ எனது கடவுச்சொல்லை மாற்றிவிட்டார்கள்",
        "email": "எனது மின்னஞ்சல் முகவரி மாற்றப்பட்டது",
        "phone": "எனது தொலைபேசி எண் மாற்றப்பட்டது",
        "login": "எனது கணக்கில் உள்நுழைய முடியவில்லை",
        "takeover": "வேறொருவர் எனது கணக்கைப் பயன்படுத்துகிறார்",
        "messages": "எனது அனுமதியின்றி செய்திகள் அனுப்பப்படுகின்றன",
        "disabled": "எனது கணக்கு முடக்கப்பட்டுள்ளது",
        "unknown": "என்ன நடந்தது என்று எனக்குத் தெரியவில்லை"
    }
}


# ==================================================
# 3. ISSUE-SPECIFIC FOLLOW-UP QUESTIONS
# ==================================================

FOLLOW_UPS = {

    "English": {
        "password": [
            "Can you still access the email address linked to your Instagram account?",
            "Did you receive an email from Instagram saying your password was changed?"
        ],
        "email": [
            "Can you still access your original email account?",
            "Did Instagram send you a notification about the email address change?"
        ],
        "phone": [
            "Can you still access the email address linked to your account?",
            "Do you still have access to your original phone number?"
        ],
        "login": [
            "Have you tried resetting your password using Instagram's recovery option?",
            "Can you access the email or phone number linked to your account?"
        ],
        "takeover": [
            "Can you still log in to your Instagram account?",
            "Can you still access the email address linked to your account?"
        ],
        "messages": [
            "Can you still log in to your Instagram account?",
            "Have you noticed any other unfamiliar activity on your account?"
        ],
        "disabled": [
            "Does Instagram display a message explaining why your account was disabled?",
            "Does Instagram show you an option to appeal the decision?"
        ],
        "unknown": [
            "Can you currently log in to your Instagram account?",
            "Have you received any unusual security emails from Instagram?"
        ]
    },

    "Malayalam": {
        "password": [
            "നിങ്ങളുടെ ഇൻസ്റ്റാഗ്രാം അക്കൗണ്ടുമായി ബന്ധിപ്പിച്ച ഇമെയിൽ ഇപ്പോഴും ഉപയോഗിക്കാൻ കഴിയുമോ?",
            "പാസ്‌വേഡ് മാറ്റിയതായി ഇൻസ്റ്റാഗ്രാമിൽ നിന്ന് ഇമെയിൽ ലഭിച്ചോ?"
        ],
        "email": [
            "നിങ്ങളുടെ പഴയ ഇമെയിൽ അക്കൗണ്ട് ഇപ്പോഴും ഉപയോഗിക്കാൻ കഴിയുമോ?",
            "ഇമെയിൽ വിലാസം മാറ്റിയതായി ഇൻസ്റ്റാഗ്രാമിൽ നിന്ന് അറിയിപ്പ് ലഭിച്ചോ?"
        ],
        "phone": [
            "നിങ്ങളുടെ അക്കൗണ്ടുമായി ബന്ധിപ്പിച്ച ഇമെയിൽ ഇപ്പോഴും ഉപയോഗിക്കാൻ കഴിയുമോ?",
            "നിങ്ങളുടെ പഴയ ഫോൺ നമ്പർ ഇപ്പോഴും ഉപയോഗിക്കാൻ കഴിയുമോ?"
        ],
        "login": [
            "ഇൻസ്റ്റാഗ്രാമിന്റെ പാസ്‌വേഡ് റീസെറ്റ് ഓപ്ഷൻ ഉപയോഗിച്ച് ശ്രമിച്ചിട്ടുണ്ടോ?",
            "നിങ്ങളുടെ അക്കൗണ്ടുമായി ബന്ധിപ്പിച്ച ഇമെയിലോ ഫോൺ നമ്പറോ ഉപയോഗിക്കാൻ കഴിയുമോ?"
        ],
        "takeover": [
            "നിങ്ങളുടെ ഇൻസ്റ്റാഗ്രാം അക്കൗണ്ടിൽ ഇപ്പോഴും ലോഗിൻ ചെയ്യാൻ കഴിയുമോ?",
            "നിങ്ങളുടെ അക്കൗണ്ടുമായി ബന്ധിപ്പിച്ച ഇമെയിൽ ഇപ്പോഴും ഉപയോഗിക്കാൻ കഴിയുമോ?"
        ],
        "messages": [
            "നിങ്ങളുടെ ഇൻസ്റ്റാഗ്രാം അക്കൗണ്ടിൽ ഇപ്പോഴും ലോഗിൻ ചെയ്യാൻ കഴിയുമോ?",
            "നിങ്ങളുടെ അക്കൗണ്ടിൽ മറ്റ് സംശയാസ്പദമായ പ്രവർത്തനങ്ങൾ ശ്രദ്ധിച്ചിട്ടുണ്ടോ?"
        ],
        "disabled": [
            "അക്കൗണ്ട് പ്രവർത്തനരഹിതമാക്കിയതിന്റെ കാരണം ഇൻസ്റ്റാഗ്രാം കാണിക്കുന്നുണ്ടോ?",
            "തീരുമാനത്തിനെതിരെ അപ്പീൽ നൽകാനുള്ള ഓപ്ഷൻ കാണിക്കുന്നുണ്ടോ?"
        ],
        "unknown": [
            "നിങ്ങളുടെ ഇൻസ്റ്റാഗ്രാം അക്കൗണ്ടിൽ ഇപ്പോൾ ലോഗിൻ ചെയ്യാൻ കഴിയുമോ?",
            "ഇൻസ്റ്റാഗ്രാമിൽ നിന്ന് അസാധാരണമായ സുരക്ഷാ ഇമെയിലുകൾ ലഭിച്ചിട്ടുണ്ടോ?"
        ]
    },

    "Hindi": {
        "password": [
            "क्या आप अभी भी अपने Instagram अकाउंट से जुड़े ईमेल तक पहुंच सकते हैं?",
            "क्या आपको Instagram से पासवर्ड बदलने का ईमेल मिला?"
        ],
        "email": [
            "क्या आप अभी भी अपने पुराने ईमेल अकाउंट तक पहुंच सकते हैं?",
            "क्या Instagram ने ईमेल बदलने के बारे में सूचना भेजी?"
        ],
        "phone": [
            "क्या आप अपने अकाउंट से जुड़े ईमेल तक पहुंच सकते हैं?",
            "क्या आपके पास अभी भी अपना पुराना फोन नंबर है?"
        ],
        "login": [
            "क्या आपने Instagram के पासवर्ड रीसेट विकल्प का उपयोग किया है?",
            "क्या आप अपने अकाउंट से जुड़े ईमेल या फोन नंबर तक पहुंच सकते हैं?"
        ],
        "takeover": [
            "क्या आप अभी भी अपने Instagram अकाउंट में लॉग इन कर सकते हैं?",
            "क्या आप अपने अकाउंट से जुड़े ईमेल तक पहुंच सकते हैं?"
        ],
        "messages": [
            "क्या आप अभी भी अपने Instagram अकाउंट में लॉग इन कर सकते हैं?",
            "क्या आपने अपने अकाउंट में कोई अन्य संदिग्ध गतिविधि देखी है?"
        ],
        "disabled": [
            "क्या Instagram आपके अकाउंट को निष्क्रिय करने का कारण दिखाता है?",
            "क्या Instagram अपील करने का विकल्प दिखाता है?"
        ],
        "unknown": [
            "क्या आप अभी अपने Instagram अकाउंट में लॉग इन कर सकते हैं?",
            "क्या आपको Instagram से कोई असामान्य सुरक्षा ईमेल मिला है?"
        ]
    },

    "Tamil": {
        "password": [
            "உங்கள் Instagram கணக்குடன் இணைக்கப்பட்ட மின்னஞ்சலை இன்னும் அணுக முடியுமா?",
            "கடவுச்சொல் மாற்றப்பட்டதாக Instagram மின்னஞ்சல் அனுப்பியதா?"
        ],
        "email": [
            "உங்கள் பழைய மின்னஞ்சல் கணக்கை இன்னும் அணுக முடியுமா?",
            "மின்னஞ்சல் மாற்றம் குறித்து Instagram அறிவிப்பு அனுப்பியதா?"
        ],
        "phone": [
            "உங்கள் கணக்குடன் இணைக்கப்பட்ட மின்னஞ்சலை இன்னும் அணுக முடியுமா?",
            "உங்கள் பழைய தொலைபேசி எண்ணை இன்னும் பயன்படுத்த முடியுமா?"
        ],
        "login": [
            "Instagram கடவுச்சொல் மீட்டமைப்பு விருப்பத்தை முயற்சித்தீர்களா?",
            "உங்கள் கணக்குடன் இணைக்கப்பட்ட மின்னஞ்சல் அல்லது தொலைபேசி எண்ணை அணுக முடியுமா?"
        ],
        "takeover": [
            "உங்கள் Instagram கணக்கில் இன்னும் உள்நுழைய முடியுமா?",
            "உங்கள் கணக்குடன் இணைக்கப்பட்ட மின்னஞ்சலை அணுக முடியுமா?"
        ],
        "messages": [
            "உங்கள் Instagram கணக்கில் இன்னும் உள்நுழைய முடியுமா?",
            "உங்கள் கணக்கில் வேறு ஏதேனும் சந்தேகத்திற்கிடமான செயல்பாட்டைக் கவனித்தீர்களா?"
        ],
        "disabled": [
            "உங்கள் கணக்கு ஏன் முடக்கப்பட்டது என்பதை Instagram காட்டுகிறதா?",
            "முடிவை எதிர்த்து மேல்முறையீடு செய்யும் விருப்பம் உள்ளதா?"
        ],
        "unknown": [
            "இப்போது உங்கள் Instagram கணக்கில் உள்நுழைய முடியுமா?",
            "Instagram இலிருந்து ஏதேனும் விசித்திரமான பாதுகாப்பு மின்னஞ்சல் வந்ததா?"
        ]
    }
}


# ==================================================
# 4. QUESTIONNAIRE FUNCTION
# ==================================================

def render_questionnaire(language):

    # Get language-specific information
    common = COMMON.get(language, COMMON["English"])
    issues = ISSUES.get(language, ISSUES["English"])
    followups = FOLLOW_UPS.get(language, FOLLOW_UPS["English"])

    # ------------------------------------------------
    # QUESTIONNAIRE HEADER
    # ------------------------------------------------

    st.html("""
    <div style="
        background: white;
        border: 1px solid #DCE5F0;
        border-radius: 16px;
        padding: 22px;
        margin-bottom: 18px;
    ">
        <div style="
            color: #2563EB;
            font-size: 13px;
            font-weight: 700;
            margin-bottom: 8px;
        ">
            STEP 1 · ACCOUNT RECOVERY
        </div>
        <h2 style="
            color: #183B63;
            margin: 0;
            font-size: 25px;
        ">
            Tell us what happened
        </h2>
        <p style="
            color: #64748B;
            margin: 8px 0 0 0;
        ">
            Answer a few simple questions to receive recovery guidance.
        </p>
    </div>
    """)

    st.header(common["title"])

    st.caption(common["step"])

    # ------------------------------------------------
    # PROGRESS INDICATOR
    # ------------------------------------------------

    st.progress(0.5)

    st.caption(common["progress"])

    # ------------------------------------------------
    # SELECT THE MAIN PROBLEM
    # ------------------------------------------------

    st.markdown("### 1. " + common["question"])

    st.caption(common["select_problem"])

    selected_label = st.radio(
        common["question"],
        options=list(issues.values()),
        key=f"problem_selection_{language}",
        label_visibility="collapsed"
    )

    selected_issue = next(
        key for key, value in issues.items()
        if value == selected_label
    )

    # ------------------------------------------------
    # FOLLOW-UP QUESTIONS
    # ------------------------------------------------

    st.divider()

    st.markdown("### 2. " + common["followup"])

    st.caption(
        "Please select the answer that best describes your situation."
    )

    questions = followups[selected_issue]

    answer_options = [
        common["yes"],
        common["no"],
        common["unsure"]
    ]

    answers = []

    # First follow-up question
    for index, question in enumerate(questions):

        with st.container(border=True):

            st.markdown(f"**Question {index + 1}**")

            answer = st.radio(
                question,
                options=answer_options,
                key=f"{language}_{selected_issue}_question_{index}",
                horizontal=True
            )

            answers.append(answer)

    # ------------------------------------------------
    # SECURITY WARNING
    # ------------------------------------------------

    st.warning(common["warning"])

    # ------------------------------------------------
    # SUBMIT QUESTIONNAIRE
    # ------------------------------------------------

    if st.button(
        common["submit"],
        use_container_width=True,
        type="primary"
    ):

        status_map = {
            common["yes"]: "yes",
            common["no"]: "no",
            common["unsure"]: "unsure"
        }

        # Save selected problem
        st.session_state["selected_issue"] = selected_issue

        # Save normalized answers
        st.session_state["followup_answers"] = [
            status_map[answer] for answer in answers
        ]

        # Backward compatibility
        st.session_state["email_status"] = (
            status_map[answers[0]]
        )

        st.session_state["questionnaire_submitted"] = True

        return True

    return False
