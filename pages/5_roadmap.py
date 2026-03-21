# pages/5_roadmap.py
import streamlit as st
from ai.roadmap_generator import generate_roadmap

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="Career Roadmap",
    page_icon="🛤️",
    layout="centered"
)

# ---------- STYLE ----------
st.markdown("""
<style>
h1, h2, h3 { font-family: 'Segoe UI', sans-serif; }
.block {
    padding: 15px;
    border-radius: 10px;
    background-color: #f9f9f9;
    margin-bottom: 15px;
}
</style>
""", unsafe_allow_html=True)

# ---------- SESSION ----------
profile = st.session_state.get("profile")
answers = st.session_state.get("answers")
selected_major = st.session_state.get("selected_major")

if not profile or not answers or not selected_major:
    st.warning("⚠️ Please complete previous steps first.")
    if st.button("⬅️ Go Back"):
        st.switch_page("pages/4_career_report.py")
    st.stop()

major_name = selected_major.get("name") if isinstance(selected_major, dict) else str(selected_major)

# ---------- HEADER ----------
st.markdown("""
<h1 style='text-align: center;'>🛤️ Your Personalized Career Roadmap</h1>
<p style='text-align: center; color: gray;'>Generated based on your profile and chosen major</p>
""", unsafe_allow_html=True)

st.success(f"👤 {profile.get('name','Student')} | Major: {major_name}")

# ---------- GENERATE ROADMAP ----------
with st.spinner("Analyzing your personalized roadmap..."):
    result = generate_roadmap(profile, answers, selected_major)

overview = result.get("overview", "")
content = result.get("content", "")

# ---------- OVERVIEW ----------
st.markdown("## 🎯 Overview")
st.info(overview)

# ---------- ROADMAP CONTENT ----------
st.markdown("## 🛤️ Your Roadmap")
st.markdown(f"<div class='block'>{content}</div>", unsafe_allow_html=True)

# ---------- DOWNLOAD BUTTON ----------
def generate_text_file():
    text = f"CAREER ROADMAP\n\n{overview}\n\n{content}"
    return text

st.download_button(
    label="📄 Download Roadmap (.txt)",
    data=generate_text_file(),
    file_name="career_roadmap.txt",
    mime="text/plain"
)

# ---------- NAVIGATION ----------
st.markdown("---")
col1, col2 = st.columns(2)

with col1:
    if st.button("⬅️ Back to Report"):
        st.switch_page("pages/4_career_report.py")

with col2:
    if st.button("🏠 Home"):
        st.switch_page("app.py")