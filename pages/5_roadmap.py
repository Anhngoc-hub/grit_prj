# pages/5_roadmap.py
import streamlit as st
from ai.roadmap_generator import generate_roadmap
from io import BytesIO
import re

# PDF
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

# ---------- CONFIG ----------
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

# ---------- CACHE ROADMAP (🔥 QUAN TRỌNG) ----------
if "roadmap_result" not in st.session_state:
    st.session_state["roadmap_result"] = None

# ---------- GENERATE ROADMAP ----------
if st.session_state["roadmap_result"] is None:
    with st.spinner("Analyzing your personalized roadmap..."):
        try:
            result = generate_roadmap(profile, answers, selected_major)
            st.session_state["roadmap_result"] = result
        except Exception as e:
            st.error("❌ Failed to generate roadmap.")
            st.exception(e)
            st.stop()

result = st.session_state["roadmap_result"]

overview = result.get("overview", "No overview available.")
content = result.get("content", "No roadmap generated.")

# ---------- OVERVIEW ----------
st.markdown("## 🎯 Overview")
st.info(overview)

# ---------- ROADMAP CONTENT ----------
st.markdown("## 🛤️ Your Roadmap")
st.markdown(f"<div class='block'>{content}</div>", unsafe_allow_html=True)

# ---------- CLEAN TEXT ----------
def clean_text(text):
    return re.sub('<[^<]+?>', '', text)

# ---------- DOWNLOAD TXT ----------
def generate_text_file():
    return f"CAREER ROADMAP\n\n{clean_text(overview)}\n\n{clean_text(content)}"

st.download_button(
    label="📄 Download Roadmap (.txt)",
    data=generate_text_file(),
    file_name="career_roadmap.txt",
    mime="text/plain"
)

# ---------- PDF ----------
def generate_pdf():
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer)
    styles = getSampleStyleSheet()

    content_pdf = []

    content_pdf.append(Paragraph("CAREER ROADMAP", styles["Title"]))
    content_pdf.append(Spacer(1, 10))

    content_pdf.append(Paragraph(f"Name: {profile.get('name','Student')}", styles["Normal"]))
    content_pdf.append(Paragraph(f"Major: {major_name}", styles["Normal"]))
    content_pdf.append(Spacer(1, 10))

    content_pdf.append(Paragraph("Overview:", styles["Heading2"]))
    content_pdf.append(Paragraph(clean_text(overview), styles["Normal"]))
    content_pdf.append(Spacer(1, 10))

    content_pdf.append(Paragraph("Roadmap:", styles["Heading2"]))
    content_pdf.append(Paragraph(clean_text(content), styles["Normal"]))

    doc.build(content_pdf)
    buffer.seek(0)
    return buffer

pdf = generate_pdf()

st.download_button(
    label="📄 Download Roadmap (PDF)",
    data=pdf,
    file_name="career_roadmap.pdf",
    mime="application/pdf"
)

# ---------- NAVIGATION ----------
st.markdown("---")
col1, col2 = st.columns(2)

with col1:
    if st.button("⬅️ Back to Report"):
        st.switch_page("pages/4_career_report.py")

with col2:
    if st.button("🏠 Home"):
        st.session_state["roadmap_result"] = None  # reset khi về home
        st.switch_page("app.py")