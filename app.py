import streamlit as st
import pickle

# =========================
# LOAD MODEL
# =========================

model = pickle.load(
    open('D:\\AI_PROJECTS\\Email Spam Detector\\spam_model.pkl', 'rb')
)

vectorizer = pickle.load(
    open('D:\\AI_PROJECTS\\Email Spam Detector\\vectorizer.pkl', 'rb')
)

# =========================
# PAGE TITLE
# =========================

st.title("📧 Email Spam Detector")

st.write(
    "Enter an email or SMS message below."
)

# =========================
# USER INPUT
# =========================

user_input = st.text_area(
    "Enter Message"
)

# =========================
# PREDICT BUTTON
# =========================

if st.button("Predict"):

    if user_input.strip() == "":
        st.warning("Please enter a message.")

    else:

        # Convert text into vector
        transformed_input = vectorizer.transform(
            [user_input]
        )

        # Predict
        prediction = model.predict(
            transformed_input
        )

        # Display result
        if prediction[0] == 1:
            st.error("🚨 Spam Message")

        else:
            st.success("✅ Not Spam")