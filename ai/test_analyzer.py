# ai/test_analyzer.py

def analyze_test(questions, answers):
    """
    Analyze Holland Test (RIASEC)
    
    questions: list câu hỏi (có id + type)
    answers: dict {question_id: score}
    
    return:
        scores: dict RIASEC
        top_types: list top 3 nhóm tính cách
    """

    # Khởi tạo
    scores = {"R":0, "I":0, "A":0, "S":0, "E":0, "C":0}

    # Tính điểm
    for q in questions:
        q_id = q.get("id")
        q_type = q.get("type")

        if q_id in answers and q_type in scores:
            scores[q_type] += answers[q_id]

    # Sắp xếp top
    sorted_types = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    top_types = [t for t, _ in sorted_types[:3]]

    return {
        "scores": scores,
        "top_types": top_types
    }