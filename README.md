# MediBot Clinic – Multilingual Virtual Clinic Assistant

## 1. Live Application

**Streamlit App:** https://medibot-trsy8ufxkadvrmppjzh3wt.streamlit.app/

## 2. Project Purpose

MediBot Clinic is a multilingual chatbot designed to help patients and visitors access basic clinic information quickly and easily.

Users can ask questions about clinic opening hours, available services, appointments, location, and contact information.

The project aims to make clinic information more accessible to people who communicate in different languages, including English, Kinyarwanda, French, and Swahili.

**Target users:** Patients, visitors, and people looking for general clinic information.

## 3. Intents and Supported Questions

MediBot recognizes eight main intent categories:

| Intent | Purpose |
|---|---|
| Greeting | Responds to greetings |
| Clinic Hours | Provides opening and closing information |
| Clinic Services | Explains available clinic services |
| Appointment | Helps users understand how to arrange appointments |
| Location | Provides clinic location information |
| Contact | Provides clinic contact information |
| Health Information | Handles general health-information questions |
| Goodbye | Ends the conversation politely |

## 4. How MediBot Works

MediBot uses a combination of rule-based processing and machine learning.

### Step 1: User Message
The user enters a question through the Streamlit chat interface.

### Step 2: Language Detection
The application detects the user's language or uses the language selected by the user.

### Step 3: Rule-Based Processing
The chatbot checks for known phrases, greetings, common questions, and emergency-related keywords.

### Step 4: Machine Learning Classification
If no rule matches, the message is processed by a machine learning classifier.

The model uses:

- **TF-IDF:** Converts text into numerical features that the model can understand.
- **Logistic Regression:** Predicts the most likely intent based on the user's message.
- **Confidence Threshold:** A threshold of 0.60 is used to help determine whether the prediction is reliable enough.

### Step 5: Response or Fallback
If an intent is recognized, MediBot provides the corresponding response. If the confidence is too low or the question is not recognized, it provides a fallback response asking the user to rephrase the question.

## 5. Technologies Used

- Python
- Streamlit
- Pandas
- Scikit-learn
- TF-IDF Vectorization
- Logistic Regression
- Joblib
- Langdetect
- Deep Translator

## 6. Model Training and Test Results

The initial intent-classification model was trained using a dataset containing 64 training examples across eight intent categories.

A separate test dataset containing 24 examples was used to evaluate the model.

**Baseline test accuracy: 70.83%**

The test dataset is kept separate from the training data to evaluate how well the model handles examples it has not trained on.

## 7. Multilingual Support

MediBot is designed to support conversations in:

- English
- Kinyarwanda
- French
- Swahili

The application combines language detection, phrase-based rules, and translation support to handle multilingual questions.

## 8. User Feedback and Improvements

User feedback and testing are important for improving the chatbot.

The project improvement process includes:

1. Testing the chatbot with different questions and languages.
2. Identifying questions that are misunderstood.
3. Adding correctly labelled examples to the training dataset.
4. Retraining the intent classifier.
5. Comparing the updated model with the baseline using the same test dataset.

## 9. Limitations and Future Improvements

### Current Limitations
- The initial training dataset is relatively small.
- Some questions may not be recognized correctly.
- Translation quality depends on the translation service and internet connectivity.
- The chatbot provides general clinic information and is not a replacement for professional medical care.
- Google Sheets conversation logging is still pending completion and verification.

### Future Improvements
- Expand the training dataset with more real-world examples.
- Improve Kinyarwanda, French, and Swahili recognition.
- Improve classification accuracy through additional training and testing.
- Complete and verify secure Google Sheets conversation logging.
- Improve the chatbot's ability to handle different ways of asking the same question.

## 10. Privacy and Responsible Use

Users should not enter sensitive personal information such as full names, phone numbers, identification numbers, or private medical details.

Conversation logging must be clearly disclosed to users and handled securely in accordance with applicable data-protection requirements.

## 11. Conclusion

MediBot Clinic demonstrates how rule-based processing and machine learning can be combined to build a multilingual clinic-information assistant.

The project provides a foundation for making basic clinic information easier to access while allowing future improvements through testing, user feedback, and additional training data.
