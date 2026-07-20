import streamlit as st
import joblib
import os
import re
import nltk

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Download NLTK resources (only the first time)
nltk.download("stopwords")
nltk.download("wordnet")
nltk.download("omw-1.4")

# -----------------------------
# Load Model and Vectorizer
# -----------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_DIR = os.path.join(BASE_DIR, "models")

model = joblib.load(os.path.join(MODEL_DIR, "phishing_random_forest.pkl"))
tfidf = joblib.load(os.path.join(MODEL_DIR, "tfidf_vectorizer.pkl"))

# -----------------------------
# Initialize NLP
# -----------------------------
stop_words = set(stopwords.words("english"))
lemmatizer = WordNetLemmatizer()

# -----------------------------
# Text Cleaning Function
# -----------------------------
def clean_text(text):
    text = text.lower()

    # Remove HTML
    text = re.sub(r"<.*?>", " ", text)

    # Remove URLs
    text = re.sub(r"http\S+|www\S+", " ", text)

    # Remove Email IDs
    text = re.sub(r"\S+@\S+", " ", text)

    # Keep only alphabets
    text = re.sub(r"[^a-zA-Z]", " ", text)

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text).strip()

    words = []

    for word in text.split():
        if word not in stop_words:
            words.append(lemmatizer.lemmatize(word))

    return " ".join(words)

# -----------------------------
# Streamlit Page
# -----------------------------
st.set_page_config(
    page_title="AI-Driven Phishing Email Detection",
    page_icon="📧",
    layout="centered"
)

st.title("📧 AI-Driven Phishing Email Detection")

st.write(
    """
Paste the email content below and click **Predict**.

The model will classify the email as:

- ✅ Legitimate
- ⚠️ Phishing
"""
)

email = st.text_area(
    "Email Text",
    height=250,
    placeholder="Paste the email here..."
)

if st.button("Predict"):

    if email.strip() == "":
        st.warning("Please enter an email.")
    else:

        cleaned = clean_text(email)

        vector = tfidf.transform([cleaned])

        prediction = model.predict(vector)[0]

        probability = model.predict_proba(vector)[0]

        confidence = max(probability) * 100

        st.subheader("Prediction Result")

        if prediction == 1:
            st.error("⚠️ This email is classified as PHISHING.")
        else:
            st.success("✅ This email is classified as LEGITIMATE.")

        st.write(f"**Confidence:** {confidence:.2f}%")

        st.progress(min(confidence / 100, 1.0))

st.markdown("---")
st.caption(
    "Developed using Natural Language Processing (NLP), TF-IDF, and Random Forest."
)