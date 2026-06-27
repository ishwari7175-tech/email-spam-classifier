import streamlit as st
import pickle

model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

st.title("Email Spam Classifier")

email = st.text_area("Enter your message")

if st.button("Predict"):
    data = vectorizer.transform([email])
    prediction = model.predict(data)

    if prediction[0] == 1:
        st.error("Spam Email")
    else:
        st.success("Not Spam")