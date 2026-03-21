import google.generativeai as genai

# API key của bạn
genai.configure(api_key="AIzaSyBdHfNEy7j6nk9Xa3qzcY9Jkqs76AsPzQ8")


def ask_ai(prompt):

    model = genai.GenerativeModel("gemini-1.5-pro")

    response = model.generate_content(prompt)

    return response.text