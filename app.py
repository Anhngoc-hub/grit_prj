import streamlit as st

# INIT SESSION STATE
if "profile" not in st.session_state:
    st.session_state["profile"] = None

if "answers" not in st.session_state:
    st.session_state["answers"] = None

if "questions" not in st.session_state:
    st.session_state["questions"] = None

if "selected_major" not in st.session_state:
    st.session_state["selected_major"] = None

st.set_page_config(page_title="Holland Test", page_icon="🎯")

st.title("🎯 Holland Career Test")
if st.button("Start"):
    st.switch_page("pages/1_student_profile.py")