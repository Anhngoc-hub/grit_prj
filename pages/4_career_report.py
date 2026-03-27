import streamlit as st
import json
import os
from io import BytesIO
import re

# PDF
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

# ---------- CONFIG ----------
st.set_page_config(
    page_title="Detailed Career Report",
    page_icon="📄",
    layout="centered"
)

# ---------- STYLE ----------
st.markdown("""
<style>
h1, h2, h3 {
    font-family: 'Segoe UI', sans-serif;
}
.stProgress > div > div > div > div {
    background-color: #4CAF50;
}
</style>
""", unsafe_allow_html=True)

# ---------- PATH ----------
BASE_DIR = os.path.dirname(os.path.dirname(__file__))

def load_json(filename):
    try:
        path = os.path.join(BASE_DIR, "data", filename)
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        st.error(f"❌ Error loading {filename}")
        st.exception(e)
        return []

# ---------- IMPORT ----------
from ai.test_analyzer import analyze_test

# ---------- SESSION ----------
answers = st.session_state.get("answers")
questions = st.session_state.get("questions")
profile = st.session_state.get("profile")

if not answers or not questions:
    st.warning("⚠️ Please complete the test first.")
    if st.button("⬅️ Go to Test"):
        st.switch_page("pages/2_career_test.py")
    st.stop()

# ---------- LOAD DATA ----------
career_fields = load_json("career_fields.json")
majors = load_json("majors.json")

# ---------- ANALYSIS ----------
result = analyze_test(questions, answers)

scores = result.get("scores", {})
top_types = result.get("top_types", [])

if not scores or not top_types:
    st.error("❌ Failed to analyze test results.")
    st.stop()

holland_code = "".join(top_types)

# ---------- HEADER ----------
st.markdown("""
<h1 style='text-align: center;'>📄 Detailed Career Report</h1>
<p style='text-align: center; color: gray;'>Personalized Career Insights</p>
""", unsafe_allow_html=True)

if profile:
    st.success(f"👤 {profile.get('name','Student')} | Age: {profile.get('age','?')}")

# ---------- SUMMARY ----------
st.markdown("## 🧬 Your Holland Code")
st.info(f"{holland_code} ({', '.join(top_types)})")

# ---------- INTERPRETATION ----------
st.markdown("## 🔍 What This Means")
st.write(f"""
- **{top_types[0]}** → Core personality  
- **{top_types[1]}** → Work approach  
- **{top_types[2]}** → Working style  

👉 You thrive in environments aligned with this combination.
""")

# ---------- SCORING ----------
def score_field(field):
    codes = field.get("related_codes", [])
    if not codes:
        return 0
    return sum(scores.get(c, 0) for c in codes) / len(codes)

def score_major(major):
    codes = major.get("riasec", [])
    if not codes:
        return 0
    return sum(scores.get(c, 0) for c in codes) / len(codes)

# ---------- FIELD ----------
ranked_fields = sorted(
    [(f, score_field(f)) for f in career_fields],
    key=lambda x: x[1],
    reverse=True
)

top_field = ranked_fields[0][0]

st.markdown("## 💼 Best Career Direction")
st.success(f"🎯 {top_field['name']}")
st.write(top_field["description"])

# ---------- MAJOR ----------
ranked_majors = sorted(
    [(m, score_major(m)) for m in majors],
    key=lambda x: x[1],
    reverse=True
)[:5]

st.markdown("## 🎓 Top 5 Recommended Majors")

for i, (m, m_score) in enumerate(ranked_majors, 1):
    st.markdown(f"### {i}. {m['name']}")
    st.progress(min(m_score / 10, 1.0))
    st.caption(f"Match Score: {round(m_score, 2)}")

    st.write(m["description"])

    if m.get("field") == top_field.get("id"):
        st.success("⭐ Strong match with your top career field")

    st.markdown("---")

# 🔥 FIX QUAN TRỌNG (lưu object, không phải string)
best_major = ranked_majors[0][0]
st.session_state["selected_major"] = best_major

# ---------- DEVELOPMENT ----------
st.markdown("## 🚀 How to Develop Yourself")
st.write(f"""
To succeed in **{top_field['name']}**, you should:

- Build strong foundational knowledge  
- Practice real-world skills early  
- Work on projects related to your interests  
- Stay consistent  

👉 Start early to gain advantage.
""")

# ---------- PERSONAL ----------
if profile:
    st.markdown("## 👤 Personalized Advice")
    st.info(f"""
Based on your interests (**{profile.get('hobby', '...')}**)  
and strengths (**{', '.join(profile.get('strengths', []))}**):

👉 Choose environments where you can apply these strengths  
👉 Don’t follow trends blindly — choose what fits YOU
""")

# ---------- PDF ----------
st.markdown("## 📥 Export Report")

def clean_text(text):
    return re.sub('<[^<]+?>', '', text)

def generate_pdf():
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer)
    styles = getSampleStyleSheet()

    content = []

    content.append(Paragraph("CAREER REPORT", styles["Title"]))
    content.append(Spacer(1, 10))

    if profile:
        content.append(Paragraph(f"Name: {profile.get('name','')}", styles["Normal"]))

    content.append(Paragraph(f"Holland Code: {holland_code}", styles["Normal"]))
    content.append(Spacer(1, 10))

    content.append(Paragraph("Top Traits:", styles["Heading2"]))
    content.append(Paragraph(", ".join(top_types), styles["Normal"]))
    content.append(Spacer(1, 10))

    content.append(Paragraph("Best Career Field:", styles["Heading2"]))
    content.append(Paragraph(clean_text(top_field['name']), styles["Normal"]))
    content.append(Paragraph(clean_text(top_field['description']), styles["Normal"]))
    content.append(Spacer(1, 10))

    content.append(Paragraph("Top 5 Majors:", styles["Heading2"]))
    for m, _ in ranked_majors:
        content.append(Paragraph(f"- {clean_text(m['name'])}", styles["Normal"]))

    doc.build(content)
    buffer.seek(0)
    return buffer

pdf = generate_pdf()

st.download_button(
    label="📄 Download PDF Report",
    data=pdf,
    file_name="career_report.pdf",
    mime="application/pdf"
)

# ---------- NAV ----------
st.markdown("---")

if st.button("🚀 Get Your Roadmap"):
    st.switch_page("pages/5_roadmap.py")