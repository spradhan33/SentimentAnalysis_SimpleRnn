import streamlit as st
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.datasets import imdb

# ---------------- LOAD MODEL ----------------
model = load_model("simple_rnn_imdb_model.h5")

# ---------------- LOAD WORD INDEX ----------------
word_index = imdb.get_word_index()

# Same values used in notebook
max_features = 1000
max_len = 200

# ---------------- STREAMLIT UI ----------------
st.title("🎬 Movie Review Sentiment Analysis (SimpleRNN)")
st.write("Enter a movie review to predict whether it is **Positive** or **Negative**.")

# User input
review = st.text_area(
    "Enter your movie review here",
    height=150,
    placeholder="This movie was amazing and I really enjoyed it..."
)

# ---------------- TEXT PREPROCESSING FUNCTION ----------------
def preprocess_text(text):
    words = text.lower().split()
    encoded_review = []

    for word in words:
        index = word_index.get(word)
        if index is not None:
            encoded_review.append(index + 3)  # ✅ FIX

    padded_review = pad_sequences(
        [encoded_review],
        maxlen=200
    )

    return padded_review
# ---------------- PREDICTION ----------------
if st.button("Predict Sentiment"):
    if review.strip() == "":
        st.warning("Please enter a review.")
    else:
        processed_review = preprocess_text(review)
        prediction = model.predict(processed_review)
        probability = prediction[0][0]

        st.write(f"**Sentiment Score:** {probability:.2f}")

        if probability > 0.5:
            st.success("✅ Positive Review")
        else:
            st.error("❌ Negative Review")
