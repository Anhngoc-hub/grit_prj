import streamlit as st
import json
import os

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="Holland Test",
    page_icon="🧠",
    layout="centered"
)

# ---------- LOAD DATA (FIXED PATH) ----------
@st.cache_data
def load_questions():
    try:
        # Get root directory (go up from /pages/)
        BASE_DIR = os.path.dirname(os.path.dirname(__file__))
        file_path = os.path.join(BASE_DIR, "data", "career_test.json")

        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)

    except Exception as e:
        st.error("❌ Error loading questions. Check your file path.")
        st.exception(e)
        return []

questions = load_questions()

# ---------- HEADER ----------
st.markdown("""
<h1 style='text-align: center;'>🧠 Holland Career Test</h1>
<p style='text-align: center; color: gray;'>
Rate how much you agree with each statement
</p>
""", unsafe_allow_html=True)

# ---------- CHECK PROFILE ----------
profile = st.session_state.get("profile", None)

if not profile:
    st.warning("⚠️ Please complete your profile first.")
    if st.button("⬅️ Go back to Profile"):
        st.switch_page("app.py")
    st.stop()

st.success(f"👋 Welcome {profile['name']}")

# ---------- FORM ----------
with st.form("holland_test_form"):

    st.markdown("### 📋 Questions")

    answers = {}

    # Answer scale
    scale = {
        "Strongly Disagree": 1,
        "Disagree": 2,
        "Neutral": 3,
        "Agree": 4,
        "Strongly Agree": 5
    }

    for q in questions:
        st.markdown(f"**{q['id']}. {q['question']}**")

        answers[q["id"]] = st.radio(
            label="",
            options=list(scale.keys()),
            horizontal=True,
            key=f"q_{q['id']}"
        )

        st.markdown("---")

    submitted = st.form_submit_button("📊 Submit Answers")

# ---------- HANDLE SUBMIT ----------
if submitted:

    # Convert answers to numeric
    numeric_answers = {
        qid: scale[ans] for qid, ans in answers.items()
    }

    # Save to session
    st.session_state["answers"] = numeric_answers
    st.session_state["questions"] = questions

    st.success("✅ Test submitted successfully!")

    # Preview
    #with st.expander("🔍 Review your answers"):
    #    st.write(numeric_answers)

    # 🚀 NEXT PAGE
    if st.button("👉 View Result"):
        st.switch_page("pages/3_career_report.py")