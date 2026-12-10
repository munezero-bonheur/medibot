
import re
import unicodedata

import streamlit as st
from deep_translator import GoogleTranslator
from langdetect import detect, LangDetectException

from chatbot import process_message


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="MediBot | Clinic Assistant",
    page_icon="🏥",
    layout="centered"
)


# ============================================================
# CLINIC INFORMATION
# Replace placeholders with verified clinic information.
# ============================================================

CLINIC = {
    "name": "MediBot Clinic",
    "hours": "Monday-Saturday, 8:00 AM-6:00 PM",
    "location": "Please contact reception for the clinic's address.",
    "phone": "Please add the clinic's official phone number.",
    "email": "Please add the clinic's official email address.",
    "services": [
        "General consultation",
        "Laboratory services",
        "Vaccination",
        "Dental consultation",
        "Maternal and child health"
    ]
}


# ============================================================
# LANGUAGE CONFIGURATION
# ============================================================

LANGUAGES = {
    "Auto Detect": "auto",
    "English": "en",
    "Kinyarwanda": "rw",
    "French": "fr",
    "Swahili": "sw"
}


def normalize_for_detection(text):
    """Normalize text for language marker matching."""

    text = text.lower().strip()
    text = unicodedata.normalize("NFD", text)

    text = "".join(
        char for char in text
        if unicodedata.category(char) != "Mn"
    )

    text = re.sub(r"[^\w\s]", " ", text)
    return re.sub(r"\s+", " ", text)


# Common phrases that help identify short messages reliably.
LANGUAGE_MARKERS = {
    "rw": [
        "muraho", "amakuru", "mwaramutse",
        "mwiriwe", "murakoze", "mufungura ryari",
        "mufunga ryari", "muganga", "ivuriro",
        "ndashaka", "muri he", "mutanga izihe serivisi"
    ],

    "fr": [
        "bonjour", "bonsoir", "salut",
        "je voudrais", "je veux", "rendez vous",
        "prendre un rendez vous", "medecin",
        "clinique", "vous ouvrez quand",
        "quels services", "au revoir"
    ],

    "sw": [
        "habari", "hujambo", "jambo",
        "nataka", "miadi", "daktari",
        "kliniki", "mnafungua", "mnafunga",
        "huduma gani", "asante", "kwa heri"
    ]
}


def detect_language(text):
    """Detect language using known phrases before langdetect."""

    normalized = normalize_for_detection(text)

    # Check specific language phrases first.
    for language, markers in LANGUAGE_MARKERS.items():
        for marker in markers:
            normalized_marker = normalize_for_detection(marker)

            if normalized_marker in normalized:
                return language

    # Use langdetect for messages without known markers.
    try:
        detected = detect(text)

        if detected in ["en", "rw", "fr", "sw"]:
            return detected

        return "en"

    except LangDetectException:
        return "en"


# ============================================================
# TRANSLATION
# ============================================================

def translate_text(text, source, target):
    """Translate text using Google Translator."""

    if not text or source == target:
        return text

    try:
        return GoogleTranslator(
            source=source,
            target=target
        ).translate(text)

    except Exception:
        return text


# ============================================================
# SESSION STATE
# ============================================================

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "Hello! Welcome to MediBot. "
                "How can I help you today?"
            ),
            "details": None
        }
    ]

if "conversation_ended" not in st.session_state:
    st.session_state.conversation_ended = False

if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown("""
<style>
    .stApp {
        background-color: #f5f7fb;
    }

    .main .block-container {
        max-width: 900px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    .hero {
        background: linear-gradient(135deg, #123c69, #247ba0);
        padding: 28px;
        border-radius: 16px;
        color: white;
        margin-bottom: 20px;
    }

    .info-card {
        background: white;
        padding: 15px;
        border-radius: 12px;
        border: 1px solid #e5eaf0;
        margin-bottom: 15px;
    }

    div[data-testid="stChatMessage"] {
        border-radius: 12px;
    }
</style>
""", unsafe_allow_html=True)


# ============================================================
# HEADER - NATIVE STREAMLIT, NO HTML
# ============================================================

st.title("🏥 MediBot Clinic")

st.write(
    "Welcome to MediBot! Your multilingual virtual clinic "
    "assistant. Ask questions about clinic services, "
    "appointments and general health information."
)

st.divider()


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.title("🏥 MediBot")
    st.write("Multilingual Clinic Assistant")

    st.divider()

    st.subheader("Language")

    selected_language = st.selectbox(
        "Choose your preferred language",
        options=list(LANGUAGES.keys()),
        index=0
    )

    language_code = LANGUAGES[selected_language]

    st.divider()

    st.subheader("Clinic Information")

    st.write(f"**Clinic:** {CLINIC['name']}")
    st.write(f"**Working hours:** {CLINIC['hours']}")

    st.divider()

    st.subheader("Available Languages")

    st.write("🇬🇧 English")
    st.write("🇷🇼 Kinyarwanda")
    st.write("🇫🇷 French")
    st.write("🇰🇪 Swahili")

    st.divider()

    if st.button(
        "🔄 Start New Conversation",
        use_container_width=True
    ):
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": (
                    "Hello! Welcome to MediBot. "
                    "How can I help you today?"
                ),
                "details": None
            }
        ]

        st.session_state.conversation_ended = False
        st.session_state.pending_prompt = None

        st.rerun()


# ============================================================
# INFORMATION NOTICE
# ============================================================

st.info(
    "MediBot provides general clinic information. "
    "It does not diagnose illnesses or prescribe medication."
)


# ============================================================
# QUICK QUESTIONS
# ============================================================

st.subheader("💬 Quick Questions")

quick_questions = [
    "What are your working hours?",
    "What services do you offer?",
    "How can I book an appointment?",
    "Where is the clinic located?",
    "How can I contact the clinic?"
]

columns = st.columns(2)

for index, question in enumerate(quick_questions):

    with columns[index % 2]:

        if st.button(
            question,
            key=f"quick_{index}",
            use_container_width=True
        ):
            st.session_state.pending_prompt = question
            st.rerun()


# ============================================================
# CONVERSATION DISPLAY
# ============================================================

st.subheader("💬 Conversation")

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        details = message.get("details")

        if details and message["role"] == "assistant":

            with st.expander("Response details"):

                st.write(
                    f"**Detected intent:** {details['intent']}"
                )

                st.write(
                    f"**Processing method:** {details['source']}"
                )

                st.write(
                    f"**Confidence:** {details['confidence']:.2%}"
                )

                st.write(
                    f"**Detected language:** {details['language']}"
                )


# ============================================================
# CHAT INPUT AND PROCESSING
# ============================================================

if st.session_state.conversation_ended:

    st.warning(
        "This conversation has ended. "
        "Start a new conversation to continue."
    )

else:

    prompt = st.chat_input("Type your message here...")

    if st.session_state.pending_prompt:
        prompt = st.session_state.pending_prompt
        st.session_state.pending_prompt = None

    if prompt:

        # Display user's message.
        st.session_state.messages.append({
            "role": "user",
            "content": prompt,
            "details": None
        })

        with st.chat_message("user"):
            st.markdown(prompt)

        # ----------------------------------------------------
        # DETECT LANGUAGE
        # ----------------------------------------------------

        if language_code == "auto":
            detected_language = detect_language(prompt)
        else:
            detected_language = language_code

        # ----------------------------------------------------
        # TRANSLATE USER MESSAGE TO ENGLISH
        # ----------------------------------------------------

        if detected_language == "en":
            english_question = prompt
        else:
            english_question = translate_text(
                prompt,
                source=detected_language,
                target="en"
            )

        # ----------------------------------------------------
        # PROCESS MESSAGE
        # ----------------------------------------------------

        with st.chat_message("assistant"):

            with st.spinner("MediBot is thinking..."):

                result = process_message(
                    original_text=prompt,
                    english_text=english_question,
                    language=detected_language,
                    clinic=CLINIC
                )

                answer = result["answer"]
                answer_language = result["answer_language"]

                # Translate the answer into the user's language.
                if answer_language != detected_language:

                    answer = translate_text(
                        answer,
                        source=answer_language,
                        target=detected_language
                    )

                st.markdown(answer)

                with st.expander("Response details"):

                    st.write(
                        f"**Detected intent:** {result['intent']}"
                    )

                    st.write(
                        f"**Processing method:** {result['source']}"
                    )

                    st.write(
                        f"**Confidence:** {result['confidence']:.2%}"
                    )

                    st.write(
                        f"**Detected language:** {detected_language}"
                    )

        # ----------------------------------------------------
        # SAVE CONVERSATION
        # ----------------------------------------------------

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer,
            "details": {
                "intent": result["intent"],
                "source": result["source"],
                "confidence": result["confidence"],
                "language": detected_language
            }
        })

        # ----------------------------------------------------
        # CLOSE CONVERSATION
        # ----------------------------------------------------

        if result["ended"]:
            st.session_state.conversation_ended = True

        st.rerun()


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "MediBot | Multilingual Clinic Assistant | AITCD001"
)
