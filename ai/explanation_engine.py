from services.ai_service import ask_ai


def generate_explanation(student_profile, holland_code, majors):
    # Handle majors safely
    major_list = ", ".join(
        [m.get("name", "") for m in majors if m.get("name")]
    )

    if not major_list:
        major_list = "No specific majors provided"

    # Build strong prompt
    prompt = f"""
You are a professional and insightful career counselor.

Student profile:
{student_profile}

Holland Code: {holland_code}

Recommended majors: {major_list}

Your task:
Give a PERSONALIZED explanation for THIS student.

Requirements:
- Refer specifically to the student's traits, interests, or strengths
- Avoid generic sentences like "this matches your interests"
- Be clear, practical, and realistic
- Use simple English for high school students
- Use bullet points where helpful

Structure your answer:

1. Why these majors fit THIS student
- Explain clearly using the student's profile

2. Skills the student should develop
- Give specific, actionable skills (e.g., communication, coding, problem-solving)

3. Possible future careers
- Give concrete job examples (not vague)

Start with a short friendly sentence to the student.
"""

    # Call AI safely
    try:
        response = ask_ai(prompt)
        return response.strip() if response else "No response generated."
    except Exception as e:
        return f"Error generating explanation: {str(e)}"