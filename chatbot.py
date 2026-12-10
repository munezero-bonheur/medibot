
import re
import joblib
from pathlib import Path

# ============================================================
# CONFIGURATION
# ============================================================

MODEL_PATH = Path(__file__).parent / "models" / "intent_classifier.pkl"
CONFIDENCE_THRESHOLD = 0.60


# ============================================================
# TEXT PROCESSING
# ============================================================

def normalize_text(text):
    text = text.lower().strip()
    text = re.sub(r"[^\w\s]", " ", text)
    return re.sub(r"\s+", " ", text)


# ============================================================
# MACHINE LEARNING MODEL
# ============================================================

def load_model():
    if not MODEL_PATH.exists():
        return None

    try:
        return joblib.load(MODEL_PATH)
    except Exception:
        return None


def predict_intent(text):
    model = load_model()

    if model is None:
        return None, 0.0

    try:
        probabilities = model.predict_proba([text])[0]
        index = probabilities.argmax()

        return (
            model.classes_[index],
            float(probabilities[index])
        )
    except Exception:
        return None, 0.0


# ============================================================
# ENGLISH RULES
# ============================================================

RULES = {
    "greeting": [
        "hello", "hi", "hey", "good morning",
        "good afternoon", "good evening", "how are you"
    ],
    "clinic_hours": [
        "opening hours", "working hours", "what time",
        "when do you open", "when do you close",
        "are you open", "clinic hours"
    ],
    "clinic_services": [
        "services", "what do you offer", "what services",
        "treatments", "medical services"
    ],
    "appointment": [
        "appointment", "book a doctor", "see a doctor",
        "schedule", "booking", "make an appointment"
    ],
    "location": [
        "where are you", "your location", "address",
        "where is the clinic", "directions"
    ],
    "contact": [
        "phone number", "contact", "email address",
        "telephone", "how can i reach you"
    ],
    "health_information": [
        "headache", "fever", "cough", "malaria",
        "symptoms", "stomach pain", "health advice",
        "i feel sick", "i am sick"
    ],
    "goodbye": [
        "goodbye", "bye", "see you", "thank you bye",
        "that is all", "that's all"
    ]
}


# ============================================================
# KINYARWANDA RULES
# ============================================================

KINYARWANDA_RULES = {
    "greeting": [
        "muraho", "amakuru", "mwaramutse",
        "mwiriwe", "bite", "bimeze bite"
    ],
    "clinic_hours": [
        "mufungura ryari", "mufunga ryari",
        "mukora ryari", "amasaha mukoreraho",
        "amasaha yo gukora"
    ],
    "clinic_services": [
        "mutanga izihe serivisi", "serivisi mutanga",
        "mutanga ubuhe buvuzi", "muvura iki"
    ],
    "appointment": [
        "gufata gahunda", "nabona nte gahunda",
        "kubona muganga", "guhura na muganga",
        "ndashaka kubonana na muganga"
    ],
    "location": [
        "riherereye he", "ivuriro riri he",
        "muri he", "aho muri", "aho riherereye"
    ],
    "contact": [
        "nimero yanyu", "telefone yanyu",
        "nabavugisha nte", "email yanyu"
    ],
    "health_information": [
        "malariya", "umutwe urandya",
        "ndakorora", "mfite umuriro",
        "ndwaye", "ndababara", "ndumva ndwaye"
    ],
    "goodbye": [
        "murabeho", "turasubira",
        "murakoze murabeho", "nibyiza murakoze"
    ]
}


# ============================================================
# FRENCH RULES
# ============================================================

FRENCH_RULES = {
    "greeting": [
        "bonjour", "bonsoir", "salut", "coucou"
    ],
    "clinic_hours": [
        "horaires", "vous ouvrez quand",
        "vous fermez quand", "heures d ouverture",
        "a quelle heure ouvrez vous"
    ],
    "clinic_services": [
        "services", "quels services",
        "que proposez vous", "soins disponibles"
    ],
    "appointment": [
        "rendez vous", "prendre un rendez vous",
        "prendre rendez vous", "voir un medecin",
        "consulter un medecin", "reserver une consultation"
    ],
    "location": [
        "ou etes vous", "adresse", "ou se trouve",
        "localisation", "ou est la clinique"
    ],
    "contact": [
        "numero de telephone", "comment vous contacter",
        "votre email", "contact"
    ],
    "health_information": [
        "mal de tete", "fievre", "toux",
        "je suis malade", "douleur au ventre"
    ],
    "goodbye": [
        "au revoir", "a bientot", "merci au revoir"
    ]
}


# ============================================================
# SWAHILI RULES
# ============================================================

SWAHILI_RULES = {
    "greeting": [
        "habari", "hujambo", "jambo", "habari yako"
    ],
    "clinic_hours": [
        "mnafunga saa ngapi", "mnafungua saa ngapi",
        "masaa ya kazi", "mnafanya kazi lini"
    ],
    "clinic_services": [
        "mnatoa huduma gani", "huduma zenu",
        "huduma mnazotoa"
    ],
    "appointment": [
        "nataka kupanga miadi", "kupanga miadi",
        "kuonana na daktari", "nataka kumuona daktari"
    ],
    "location": [
        "kliniki iko wapi", "mko wapi",
        "anwani yenu", "mahali mlipo"
    ],
    "contact": [
        "namba yenu ya simu", "nawezaje kuwasiliana",
        "barua pepe yenu"
    ],
    "health_information": [
        "nina homa", "kichwa kinauma",
        "ninakohoa", "ninaumwa", "maumivu ya tumbo"
    ],
    "goodbye": [
        "kwa heri", "tutaonana", "asante kwa heri"
    ]
}


# ============================================================
# EMERGENCY DETECTION
# ============================================================

EMERGENCY_KEYWORDS = [
    "emergency",
    "severe bleeding",
    "cannot breathe",
    "difficulty breathing",
    "chest pain",
    "unconscious",
    "seizure",
    "overdose",
    "severe allergic reaction",
    "suicidal",
    "ntabasha guhumeka",
    "ndimo kuva amaraso menshi",
    "ububabare bukabije mu gatuza",
    "yatakaje ubwenge",
    "igicuri"
]


def is_emergency(text):
    normalized = normalize_text(text)

    return any(
        normalize_text(word) in normalized
        for word in EMERGENCY_KEYWORDS
    )


# ============================================================
# ENGLISH RESPONSE HANDLERS
# ============================================================

def handle_greeting(clinic):
    return (
        f"Hello! Welcome to {clinic['name']}. "
        "How can I help you today?"
    )


def handle_clinic_hours(clinic):
    return (
        f"Our clinic working hours are {clinic['hours']}. "
        "Please contact reception for further information."
    )


def handle_clinic_services(clinic):
    services = "\n".join(
        f"• {service}" for service in clinic["services"]
    )

    return (
        "Here are the services offered at our clinic:\n\n"
        f"{services}\n\n"
        "Please contact reception for more details."
    )


def handle_appointment(clinic):
    return (
        "To arrange an appointment, please contact our reception "
        "team by phone or email. They will help you find an "
        "available appointment."
    )


def handle_location(clinic):
    return (
        f"Our clinic location: {clinic['location']}\n\n"
        "Please contact reception for directions."
    )


def handle_contact(clinic):
    return (
        "You can contact our clinic using the details below:\n\n"
        f"Phone: {clinic['phone']}\n"
        f"Email: {clinic['email']}"
    )


def handle_health_information(clinic):
    return (
        "I can provide general health information, but I cannot "
        "diagnose illnesses or prescribe medication.\n\n"
        "Please contact a qualified healthcare professional "
        "for medical advice. If you are experiencing severe "
        "symptoms, seek urgent medical attention."
    )


def handle_goodbye(clinic):
    return (
        "Thank you for contacting MediBot. "
        "Take care and have a good day!"
    )


# ============================================================
# KINYARWANDA RESPONSES
# ============================================================

KINYARWANDA_RESPONSES = {
    "greeting": (
        "Muraho neza! Murakaza neza kuri MediBot. "
        "Twabafasha iki uyu munsi?"
    ),
    "clinic_hours": (
        "Amasaha dukoreraho ni: {hours}. "
        "Ku yandi makuru, mwavugana n'abakozi bacu."
    ),
    "clinic_services": (
        "Dutanga serivisi zikurikira:\n\n{services}\n\n"
        "Ku yandi makuru, mwavugana n'abakozi bacu."
    ),
    "appointment": (
        "Kugira ngo mufate gahunda yo kubonana na muganga, "
        "mwavugana n'abakozi bacu ku biro by'ivuriro."
    ),
    "location": (
        "Aho ivuriro riherereye: {location}\n\n"
        "Mwavugana n'abakozi bacu kugira ngo babafashe kubona inzira."
    ),
    "contact": (
        "Mwatwandikira cyangwa mukaduhamagara kuri:\n\n"
        "Telefone: {phone}\n"
        "Email: {email}"
    ),
    "health_information": (
        "Nshobora kubaha amakuru rusange ajyanye n'ubuzima, "
        "ariko sinshobora gusuzuma indwara cyangwa kubandikira imiti.\n\n"
        "Ku kibazo cy'ubuzima mufite, mugane muganga. "
        "Niba mufite ibimenyetso bikomeye, mujye kwa muganga byihutirwa."
    ),
    "goodbye": (
        "Murakoze gukoresha MediBot. Mugire umunsi mwiza!"
    )
}


def get_kinyarwanda_response(intent, clinic):
    response = KINYARWANDA_RESPONSES.get(intent)

    if response is None:
        return None

    services = "\n".join(
        f"• {service}" for service in clinic["services"]
    )

    return response.format(
        hours=clinic["hours"],
        services=services,
        location=clinic["location"],
        phone=clinic["phone"],
        email=clinic["email"]
    )


# ============================================================
# HANDLER COLLECTION
# ============================================================

HANDLERS = {
    "greeting": handle_greeting,
    "clinic_hours": handle_clinic_hours,
    "clinic_services": handle_clinic_services,
    "appointment": handle_appointment,
    "location": handle_location,
    "contact": handle_contact,
    "health_information": handle_health_information,
    "goodbye": handle_goodbye
}


# ============================================================
# STANDARD RESPONSE FORMAT
# ============================================================

def make_result(
    answer,
    source,
    intent=None,
    confidence=0.0,
    ended=False,
    answer_language="en"
):
    return {
        "answer": answer,
        "source": source,
        "intent": intent,
        "confidence": confidence,
        "ended": ended,
        "answer_language": answer_language
    }


# ============================================================
# INTENT RESPONSE
# ============================================================

def handle_intent(
    intent,
    clinic,
    source,
    confidence=0.0,
    language="en"
):
    if intent not in HANDLERS:
        return None

    if language == "rw":
        answer = get_kinyarwanda_response(intent, clinic)

        if answer:
            return make_result(
                answer=answer,
                source=source,
                intent=intent,
                confidence=confidence,
                ended=(intent == "goodbye"),
                answer_language="rw"
            )

    # French and Swahili responses are translated by main.py.
    answer = HANDLERS[intent](clinic)

    return make_result(
        answer=answer,
        source=source,
        intent=intent,
        confidence=confidence,
        ended=(intent == "goodbye"),
        answer_language="en"
    )


# ============================================================
# RULE MATCHING
# ============================================================

def match_rule(text, rules):
    normalized = normalize_text(text)

    for intent, keywords in rules.items():
        for keyword in keywords:
            if normalize_text(keyword) in normalized:
                return intent

    return None


# ============================================================
# MAIN PROCESSING PIPELINE
# ============================================================

def process_message(
    original_text,
    english_text,
    language,
    clinic
):

    original_normalized = normalize_text(original_text)
    english_normalized = normalize_text(english_text)

    # --------------------------------------------------------
    # 1. EMERGENCY DETECTION
    # --------------------------------------------------------

    if (
        is_emergency(original_normalized)
        or is_emergency(english_normalized)
    ):

        emergency_responses = {
            "en": (
                "This may be a medical emergency. Please seek "
                "immediate medical attention at the nearest hospital "
                "or emergency service. Do not wait for a chatbot response."
            ),
            "rw": (
                "Ibi bishobora kuba ikibazo cyihutirwa. "
                "Mujye kwa muganga cyangwa ku bitaro byegereye "
                "mwebwe ako kanya. Ntutegereze igisubizo cya chatbot."
            )
        }

        answer = emergency_responses.get(
            language,
            emergency_responses["en"]
        )

        answer_language = (
            language if language in emergency_responses else "en"
        )

        return make_result(
            answer=answer,
            source="emergency",
            intent="emergency",
            confidence=1.0,
            answer_language=answer_language
        )

    # --------------------------------------------------------
    # 2. NATIVE LANGUAGE RULES
    # --------------------------------------------------------

    language_rules = {
        "rw": KINYARWANDA_RULES,
        "fr": FRENCH_RULES,
        "sw": SWAHILI_RULES
    }

    if language in language_rules:
        intent = match_rule(
            original_normalized,
            language_rules[language]
        )

        if intent:
            return handle_intent(
                intent=intent,
                clinic=clinic,
                source="rule",
                confidence=1.0,
                language=language
            )

    # --------------------------------------------------------
    # 3. ENGLISH RULES
    # --------------------------------------------------------

    intent = match_rule(
        english_normalized,
        RULES
    )

    if intent:
        return handle_intent(
            intent=intent,
            clinic=clinic,
            source="rule",
            confidence=1.0,
            language=language
        )

    # --------------------------------------------------------
    # 4. MACHINE LEARNING CLASSIFIER
    # --------------------------------------------------------

    predicted_intent, confidence = predict_intent(
        english_normalized
    )

    if (
        predicted_intent is not None
        and confidence >= CONFIDENCE_THRESHOLD
    ):
        return handle_intent(
            intent=predicted_intent,
            clinic=clinic,
            source="classifier",
            confidence=confidence,
            language=language
        )

    # --------------------------------------------------------
    # 5. FALLBACK
    # --------------------------------------------------------

    fallback_responses = {
        "en": (
            "I'm sorry, I couldn't understand your question. "
            "Could you please rephrase it?\n\n"
            "You can ask me about clinic hours, services, "
            "appointments, location or contact information."
        ),
        "rw": (
            "Mbabarira, sinasobanukiwe neza ikibazo cyanyu. "
            "Mushobora kongera kukibaza mu bundi buryo?"
        )
    }

    answer = fallback_responses.get(
        language,
        fallback_responses["en"]
    )

    answer_language = (
        language if language in fallback_responses else "en"
    )

    return make_result(
        answer=answer,
        source="fallback",
        intent="unknown",
        confidence=confidence,
        answer_language=answer_language
    )
