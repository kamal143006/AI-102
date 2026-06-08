import streamlit as st
import google.generativeai as genai
genai.configure(api_key="AQ.Ab8RN6LM-iEKSsQasv-Po36jGLhpN60HV2Y6aivVYC9An05hiA")
model = genai.GenerativeModel("gemini-2.5-flash")
promt = st.text_input("Enter your prompt")
if st.button("Submit"):
    res = model.generate_content(promt+"GEnerate full blog articles from a topic with title,heading,tone control only reply releated to the blog articles topic if the user ask another than the blog articles topic tell user the given prompt is out of articles and also give short and important content")
    st.write(res.text)