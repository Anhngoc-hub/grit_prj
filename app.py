import streamlit as st

st.set_page_config(page_title="Holland Test", page_icon="🎯")

st.title("🎯 Holland Career Test")
if st.button("Start"):
    st.switch_page("pages/1_student_profile.py")