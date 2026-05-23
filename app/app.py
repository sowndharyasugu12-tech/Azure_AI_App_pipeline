import streamlit as st
from agent import get_response
st.title("AI Assistant")
q=st.text_input("Ask")
if q:
    st.write(get_response(q))
