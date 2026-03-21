import streamlit as st

# Page config
st.set_page_config(
    page_title="Student Profile | Holland Test",
    page_icon="🎯",
    layout="centered"
)

# ---------- STYLE ----------
st.markdown("""
<style>
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}
.title {
    text-align: center;
    font-size: 34px;
    font-weight: bold;
    color: #2c3e50;
}
.subtitle {
    text-align: center;
    font-size: 16px;
    color: #7f8c8d;
    margin-bottom: 30px;
}
.stButton>button {
    width: 100%;
    height: 3em;
    border-radius: 10px;
    font-size: 16px;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)

# ---------- HEADER ----------
st.markdown('<div class="title">🎯 Student Profile</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Tell us about yourself before starting the Holland Test</div>', unsafe_allow_html=True)

# ---------- FORM ----------
with st.form("profile_form"):

    col1, col2 = st.columns(2)

    with col1:
        name = st.text_input("👤 Full Name", placeholder="Enter your name")
    
    with col2:
        age = st.number_input("🎂 Age", min_value=1, max_value=100, step=1)

    st.markdown("### 📚 Strength (Good Subjects)")
    strengths = st.multiselect(
        "Select your strengths",
        ["Math", "Physics", "Chemistry", "Biology", "Literature", "English", "History", "Geography", "IT"]
    )

    st.markdown("### 🎨 Hobby")
    hobby = st.text_area("What do you enjoy doing?", placeholder="e.g. drawing, coding, playing sports...")

    st.markdown("### 🧠 Characteristics")
    characteristics = st.multiselect(
        "Select your personality traits",
        ["Creative", "Logical", "Leader", "Team player", "Independent", "Organized", "Adventurous", "Patient"]
    )

    st.markdown("---")

    submitted = st.form_submit_button("🚀 Save & Continue")

# ---------- HANDLE SUBMIT ----------
if submitted:
    if name.strip() == "" or age == 0:
        st.error("⚠️ Please enter your name and age.")
    else:
        # Save to session
        st.session_state["profile"] = {
            "name": name,
            "age": age,
            "strengths": strengths,
            "hobby": hobby,
            "characteristics": characteristics
        }

        st.success("✅ Profile saved successfully!")

        # Optional preview
       # with st.expander("📄 Preview your profile"):
        #    st.write(st.session_state["profile"])

        # 🚀 NEXT PAGE BUTTON
        if st.button("👉 Go to Holland Test"):
            st.switch_page("pages/2_career_test.py")