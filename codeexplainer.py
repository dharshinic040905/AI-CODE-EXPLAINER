import streamlit as st
import google.generativeai as genai 
genai.configure(api_key="AQ.Ab8RN6IdreLfbTT2MvnGmMO5L8yfO1DF0wBBNDzewHsr0RoaPg")
model = genai.GenerativeModel("gemini-2.5-flash")
st.title("AI CODE EXPLAINER")
prompt=st.text_input("Enter your questions :")
if st.button("submit"):
    response=model.generate_content(prompt+"You are an AI code explainer. Analyze the provided code snippet, understand its functionality, and generate a clear explanation of how the code works. Break down complex concepts into simple terms, provide examples if necessary, and ensure that the explanation is easy to understand for users with varying levels of programming knowledge."
    "important point is to explain the code like 5 year old child can also understand the code.")
    st.write(response.text)
