# utils.py

# ---------------------------------------------------------
# KEYWORD COVERAGE
# ---------------------------------------------------------
def calculate_keyword_coverage(post_text, keywords):
    total_keywords = len(keywords)
    found = sum(1 for kw in keywords if kw.lower() in post_text.lower())
    return round((found / total_keywords) * 100) if total_keywords > 0 else 0

# ---------------------------------------------------------
# VIRAL SCORE CALCULATOR
# ---------------------------------------------------------
def calculate_viral_score(result, keyword_score):
    engagement = result.get("engagement_score", 0)
    quality = result.get("quality_score", 0)

    viral_score = int(
        (engagement * 0.5) +
        (quality * 0.3) +
        (keyword_score * 0.2)
    )

    breakdown = {
        "Engagement Contribution": int(engagement * 0.5),
        "Quality Contribution": int(quality * 0.3),
        "SEO Contribution": int(keyword_score * 0.2),
        "Total Viral Score": viral_score
    }

    return viral_score, breakdown