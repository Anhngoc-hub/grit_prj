from services.data_loader import load_majors


def calculate_major_score(major, top_codes):
    """
    Calculate how well a major matches a student's Holland Code
    using weighted scoring.
    """

    score = 0
    riasec_codes = major.get("riasec", [])

    # Weight system: earlier codes are more important
    weights = {
        0: 3,  # strongest match
        1: 2,
        2: 1
    }

    for index, code in enumerate(top_codes):
        if code in riasec_codes:
            score += weights.get(index, 0)

    return score


def recommend_majors(top_codes, top_n=5):
    """
    Recommend top majors based on Holland Code matching.
    """

    majors = load_majors()
    scored_majors = []

    for major in majors:
        score = calculate_major_score(major, top_codes)

        # Skip irrelevant majors
        if score > 0:
            matched_codes = [
                code for code in top_codes
                if code in major.get("riasec", [])
            ]

            scored_majors.append({
                "name": major.get("name", "Unknown"),
                "field": major.get("field", "Unknown"),
                "score": score,
                "match_percent": int((score / 6) * 100),  # max score = 6
                "matched_codes": matched_codes
            })

    # Sort by:
    # 1. Highest score
    # 2. More matched traits
    scored_majors.sort(
        key=lambda x: (x["score"], len(x["matched_codes"])),
        reverse=True
    )

    return scored_majors[:top_n]