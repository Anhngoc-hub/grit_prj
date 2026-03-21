# ai/roadmap_generator.py
from services.ai_service import ask_ai  # ⚡ api_key đã config sẵn bên trong ai_service

def generate_roadmap(student_profile, holland_code, major):
    """
    Generate AI career roadmap.
    API key is used internally by ask_ai().
    """
    if isinstance(major, dict):
        major_name = major.get("name", "Unknown")
    else:
        major_name = str(major)

    prompt = f"""
You are a career counselor and university advisor.

Student profile: {student_profile}
Holland Code: {holland_code}
Chosen major: {major_name}

Generate a roadmap with:
1. Key skills
2. Important subjects
3. 4-year university plan
4. Possible career paths

Write clearly for high school students.
"""

    response = ask_ai(prompt)  # ✅ api_key dùng trực tiếp trong ai_service
    return {"overview": f"Roadmap for {major_name}", "content": response}