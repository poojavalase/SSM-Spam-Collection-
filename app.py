import streamlit as st
import joblib

# Load saved model and vectorizer
model = joblib.load("model.joblib")
vectorizer = joblib.load("scaled.joblib")

st.title("📩 Email/SMS Spam Detection App")

st.write("Enter a message to check whether it is Spam or Not Spam")

# User input
message = st.text_area("Enter your message here")

if st.button("Predict"):
    if message.strip() != "":
        # Transform input
        transformed_message = vectorizer.transform([message])
        
        # Prediction
        prediction = model.predict(transformed_message)

        if prediction[0] == 1:
            st.error("🚨 This is a SPAM message!")
        else:
            st.success("✅ HAM (NOT Spam)")
    else:
        st.warning("Please enter a message!")