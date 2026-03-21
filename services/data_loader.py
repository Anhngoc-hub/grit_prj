import json
import os


# Lấy đường dẫn tới thư mục data
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")


def load_json(filename):
    """
    Hàm chung để đọc file JSON
    """
    filepath = os.path.join(DATA_DIR, filename)

    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)

    return data


def load_majors():
    """
    Load danh sách ngành học
    """
    return load_json("majors.json")


def load_career_fields():
    """
    Load nhóm ngành nghề
    """
    return load_json("career_fields.json")


def load_career_questions():
    """
    Load câu hỏi bài test hướng nghiệp
    """
    return load_json("career_test_questions.json")