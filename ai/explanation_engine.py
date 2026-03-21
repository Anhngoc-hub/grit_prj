from services.ai_service import ask_ai


def generate_explanation(student_profile, holland_code, majors):

    major_list = ", ".join([m["name"] for m in majors])

    prompt = f"""
You are a professional career counselor.

Student profile:
{student_profile}

Holland Code:
{holland_code}

Recommended majors:
{major_list}

Explain why these majors are suitable for the student.

Write the explanation in simple language for high school students.

Structure the answer like this:

1. Why these majors fit the student
2. Skills the student should develop
3. Possible future careers
"""

    response = ask_ai(prompt)

    return response