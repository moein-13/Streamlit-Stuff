import streamlit as st
import os
import google.generativeai as genai

from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

api_key = os.getenv("Gemini_API_Key")
genai.configure(api_key = api_key)

model = genai.GenerativeModel("gemini-3-flash-preview")


st.title("Gemini API Key Prompt", anchor=False)
st.divider()

user_prompt = st.text_input("Enter your prompt here : ")

if st.button("Generate Response"):
    if user_prompt.strip() == "":
        st.warning("Please enter a prompt before generating a response.")
    else:
        with st.spinner("Generating response..."):
            response = model.generate_content(user_prompt)
        st.subheader("Gemini API Response :",anchor=False)
        st.write(response.text)