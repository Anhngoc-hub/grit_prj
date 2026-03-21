from services.data_loader import load_career_questions


def analyze_test(answers):
    """
    Phân tích kết quả bài test RIASEC

    answers: list câu trả lời của học sinh
    return: dictionary điểm của 6 nhóm RIASEC
    """

    questions = load_career_questions()

    scores = {
        "R": 0,  # Realistic
        "I": 0,  # Investigative
        "A": 0,  # Artistic
        "S": 0,  # Social
        "E": 0,  # Enterprising
        "C": 0   # Conventional
    }

    # đảm bảo không vượt quá số câu hỏi
    for i, answer in enumerate(answers):

        if i >= len(questions):
            break

        # nếu học sinh chọn Yes
        if answer:

            question_type = questions[i].get("type")

            if question_type in scores:
                scores[question_type] += 1

    return scores


def get_top_codes(scores, top_n=3):
    """
    Lấy top Holland Codes có điểm cao nhất
    """

    sorted_scores = sorted(
        scores.items(),
        key=lambda x: x[1],
        reverse=True
    )

    top_codes = [code for code, score in sorted_scores[:top_n]]

    return top_codes