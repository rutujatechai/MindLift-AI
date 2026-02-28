import streamlit as st

st.title("MindLift AI – Micro-Support Demo")
user_input = st.text_input("How are you feeling today?")
if user_input:
    st.write("AI Response: We understand. Try a 2-minute breathing exercise!")
