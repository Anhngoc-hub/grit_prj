from services.ai_service import ask_ai


def generate_roadmap(student_profile, holland_code, major):
    """
    Tạo lộ trình học tập cho ngành được gợi ý
    """

    prompt = f"""
You are a career counselor and university advisor.

Student profile:
{student_profile}

Holland Code:
{holland_code}

Chosen major:
{major}

Create a learning roadmap for this student.

The roadmap should include:

1. Key skills the student should develop
2. Important subjects to study
3. A simple 4-year university learning plan
4. Possible career paths after graduation

Write the explanation in simple language suitable for high school students.
"""

    roadmap = ask_ai(prompt)

    return roadmap