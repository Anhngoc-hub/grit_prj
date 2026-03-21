# services/ai_service.py
import google.generativeai as genai
import os

# ⚡ API key trực tiếp trong module
API_KEY = "AIzaSyBm3JLuq0QKy8ZQjxmtlwuX4PJhf9wUozk"
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
def ask_ai(prompt: str) -> str:
    """
    Call Google Generative AI, tự chọn model khả dụng.
    Fallback nếu tất cả model đều down.
    """
    # Danh sách model ưu tiên
    preferred_models = ["gemini-1.5-flash"]

    # Lấy danh sách model khả dụng từ API
    try:
        available_models = [m.name for m in genai.list_models()]
    except Exception as e:
        print(f"Failed to list models: {e}")
        available_models = []

    # Chọn model khả dụng đầu tiên
    model_to_use = None
    for m in preferred_models:
        if m in available_models:
            model_to_use = m
            break

    if model_to_use is None:
        print("No preferred model available. Using fallback text.")
        return (
            "⚠️ AI model unavailable. Placeholder roadmap generated.\n\n"
            "- Key skills: ...\n"
            "- Subjects: ...\n"
            "- 4-year plan: ...\n"
            "- Career paths: ..."
        )

    # Gọi model khả dụng
    try:
        response = genai.generate_text(model=model_to_use, prompt=prompt, temperature=0.7)
        return response.text
    except Exception as e:
        print(f"AI generation failed for {model_to_use}: {e}")
        return (
            "⚠️ AI model unavailable. Placeholder roadmap generated.\n\n"
            "- Key skills: ...\n"
            "- Subjects: ...\n"
            "- 4-year plan: ...\n"
            "- Career paths: ..."
        )