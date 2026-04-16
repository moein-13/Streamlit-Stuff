import streamlit as st 
import google.generativeai as genai
import os 
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("Gemini_API_Key")
genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-3-flash-preview")

st.title("Professional Sentence Generator" , anchor=False)
st.divider()

user_input = st.text_input("Enter a sentence to make it more professional : "
                           )

if st.button("Generate Professional Sentence"):
    if user_input.strip() == "":
        st.warning("Please enter a sentence before generating a professional version.")
    else:
        with st.spinner("Generating Professional Sentence..."):
            prompt = f"Improve this sentence to make it more professional: {user_input}"
            response = model.generate_content(prompt)
        st.subheader("Professional Sentence:", anchor=False)
        st.write(response.text)