import re
import pickle
from datetime import datetime

# Load model and vectorizer
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# Expanded banned words list
BANNED_WORDS = [
    "fuck", "bitch", "asshole", "bastard",
    "idiot", "stupid", "moron", "dumb"
]

def normalize_text(text):
    text = text.lower()

    # Replace common masking symbols
    text = text.replace("@", "a")
    text = text.replace("!", "i")
    text = text.replace("1", "i")
    text = text.replace("*", "")
    text = text.replace("$", "s")

    text = re.sub(r'[^a-zA-Z\s]', '', text)
    return text

def contains_banned_word(text):
    for word in BANNED_WORDS:
        if word in text:
            return True
    return False

def log_blocked_message(message):
    with open("logs.txt", "a") as file:
        file.write(f"{datetime.now()} - BLOCKED: {message}\n")

def moderate_message(message):
    cleaned = normalize_text(message)

    # Rule-based check
    if contains_banned_word(cleaned):
        log_blocked_message(message)
        return "blocked", 1.0

    # ML prediction
    vector = vectorizer.transform([cleaned])
    prediction = model.predict(vector)
    probability = model.predict_proba(vector).max()

    if prediction[0] == "abusive":
        log_blocked_message(message)
        return "blocked", probability

    return "allowed", probability
