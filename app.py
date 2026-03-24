import streamlit as st
from main import run_agent

st.title("AI Research Agent")

topic = st.text_input("Enter Research Topic")

if st.button("Generate Report"):

    report = run_agent(topic)

    st.write(report)