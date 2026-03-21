from services.data_loader import load_majors


def calculate_major_score(major, top_codes):
    """
    Tính điểm phù hợp của một ngành dựa trên Holland Code
    """

    score = 0

    riasec_codes = major.get("riasec", [])

    for code in riasec_codes:
        if code in top_codes:
            score += 1

    return score


def recommend_majors(top_codes, top_n=5):
    """
    Gợi ý Top ngành phù hợp với Holland Code
    """

    majors = load_majors()

    scored_majors = []

    for major in majors:

        score = calculate_major_score(major, top_codes)

        scored_majors.append({
            "name": major.get("name", "Unknown"),
            "field": major.get("field", "Unknown"),
            "score": score
        })

    # sắp xếp theo điểm giảm dần
    scored_majors.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return scored_majors[:top_n]