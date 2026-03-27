import streamlit as st
import pandas as pd
import json
import os

# ---------- CONFIG ----------
st.set_page_config(
    page_title="Career Report",
    page_icon="📊",
    layout="centered"
)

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

# ---------- IMPORT AI ----------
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
<h1 style='text-align: center;'>📊 Career Report</h1>
<p style='text-align: center; color: gray;'>Holland Personality Analysis</p>
""", unsafe_allow_html=True)

if profile:
    st.success(f"👤 {profile.get('name','Student')} | Age: {profile.get('age','?')}")

# ---------- CHART ----------
st.markdown("## 📈 Personality Profile")

df = pd.DataFrame(scores.items(), columns=["Type", "Score"])
df = df.sort_values(by="Score", ascending=False)

st.bar_chart(df.set_index("Type"))

# ---------- TRAITS ----------
st.markdown("### 🌟 Dominant Traits")
st.info(" • ".join(top_types))

st.markdown(f"### 🧬 Holland Code: `{holland_code}`")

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

# ---------- RANK FIELDS ----------
ranked_fields = sorted(
    [(f, score_field(f)) for f in career_fields],
    key=lambda x: x[1],
    reverse=True
)[:3]

# ---------- DISPLAY ----------
st.markdown("## 💼 Recommended Career Fields")

best_major = None  # 🔥 lưu lại để dùng cho roadmap

for field, f_score in ranked_fields:

    st.markdown(f"### 🔹 {field['name']}")
    st.progress(min(f_score / 10, 1.0))
    st.caption(f"Match Score: {round(f_score, 2)}")

    st.write(field["description"])

    related_majors = [m for m in majors if m.get("field") == field.get("id")]

    if related_majors:
        st.markdown("**🎓 Suggested Majors:**")

        ranked_majors = sorted(
            [(m, score_major(m)) for m in related_majors],
            key=lambda x: x[1],
            reverse=True
        )

        for i, (m, m_score) in enumerate(ranked_majors[:3]):
            st.write(f"• **{m['name']}**")
            st.caption(f"{m['description']} (Match: {round(m_score,1)})")

            # 🔥 lấy major tốt nhất đầu tiên
            if best_major is None and i == 0:
                best_major = m

    else:
        st.write("No major data available.")

    st.markdown("---")

# ---------- SAVE BEST MAJOR ----------
if best_major:
    st.session_state["selected_major"] = best_major

# ---------- INSIGHT ----------
st.markdown("## 🧠 Overall Insight")

top_field = ranked_fields[0][0]

if profile:
    st.info(f"""
You are most suited for **{top_field['name']}**.

Your personality code **{holland_code}** (**{', '.join(top_types)}**) shows that you:
- Prefer environments aligned with your strengths
- Can develop strong expertise in this area

Based on your interests like **{profile.get('hobby', 'your hobbies')}**
and strengths in **{', '.join(profile.get('strengths', []))}**,  
this field is a strong match for you.

👉 Focus on building skills in this direction early.
""")

# ---------- NEXT ----------
st.markdown("---")

if st.button("➡️ View Detailed Report"):
    st.switch_page("pages/4_career_report.py")