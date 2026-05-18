import streamlit as st

st.title("AI App Test")

api_key = "test_key_123"

user_input = st.text_input("Ask something")

if user_input:
    st.write("You said:", user_input)