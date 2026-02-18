from llm_helper import llm, safe_llm_invoke
from few_shot import FewShotPosts
import re
import random
from langchain_core.prompts import PromptTemplate
from trending_hashtags import get_trending_hashtags
from viral_hashtag_predictor import predict_viral_hashtags
import requests
from bs4 import BeautifulSoup
import json
from news_fetcher import fetch_latest_ai_news
from utils import calculate_keyword_coverage, calculate_viral_score

# ---------------------------------------------------------
# FUNCTION: Generate post from prompt
# ---------------------------------------------------------
def generate_post_from_prompt(prompt):
    """
    Generates a LinkedIn post from a prompt using the AI model.
    """
    try:
        response = safe_llm_invoke(prompt)
        post_text = response.content
        post_text = re.sub(r"\n\s*\n", "\n\n", post_text.strip())
        return post_text
    except Exception as e:
        print("Error generating post:", e)
        return "💡 Failed to generate AI post. Try again later."

# ---------------------------------------------------------
# FUNCTION: Evaluate engagement (stub)
# ---------------------------------------------------------
def evaluate_engagement(post_text):
    return random.randint(50, 100)

# ---------------------------------------------------------
# FUNCTION: Evaluate quality (stub)
# ---------------------------------------------------------
def evaluate_quality(post_text):
    return random.randint(60, 100)

# ---------------------------------------------------------
# FUNCTION: Extract SEO keywords (stub)
# ---------------------------------------------------------
def extract_seo_keywords(post_text):
    words = post_text.split()
    keywords = [word.strip("#,.!") for word in words if len(word) > 4][:5]
    return keywords

# ---------------------------------------------------------
# FUNCTION: Predict reach (stub)
# ---------------------------------------------------------
def predict_reach(post_text):
    base = random.randint(500, 5000)
    return {
        "predicted_impressions": base * 10,
        "predicted_likes": int(base * 0.2),
        "predicted_comments": int(base * 0.05),
        "predicted_shares": int(base * 0.03)
    }

few_shot = FewShotPosts()

# ---------------------------------------------------
# SEO KEYWORDS
# ---------------------------------------------------
SEO_KEYWORDS = {
    "AI Trends": ["Artificial Intelligence", "AI Tools", "Future of AI", "Generative AI"],
    "ML Applications": ["Machine Learning", "ML Models", "AI Algorithms", "ML Tools"],
    "Data Science Tips": ["Data Science", "Analytics", "Data Analysis", "DS Tools"],
    "AI Agents": ["AI Agents", "Autonomous Agents", "Agentic AI"],
    "Automation": ["Automation", "AI Automation", "Intelligent Automation"],
    "Generative AI": ["Generative AI", "AI Content Generation", "GenAI"],
}

# ---------------------------------------------------
# CLEAN POST
# ---------------------------------------------------
def clean_generated_post(post_text):
    return re.sub(r"\n\s*\n", "\n\n", post_text.strip())

# ---------------------------------------------------
# HASHTAGS
# ---------------------------------------------------
def append_hashtags(post_text, category):
    keywords = SEO_KEYWORDS.get(category, [])
    seo_tags = [f"#{kw.replace(' ', '')}" for kw in keywords]
    trending = get_trending_hashtags(category) or []
    viral = predict_viral_hashtags(post_text) or []
    final = list(dict.fromkeys(seo_tags + trending + viral + ["#AI"]))
    return post_text + "\n\n" + " ".join(final[:8])

# ---------------------------------------------------
# POST EVALUATION
# ---------------------------------------------------
def evaluate_post_ai(post_text):
    template = """
You are a LinkedIn content expert.

Evaluate this post:

{post_text}

Return ONLY valid JSON:

{{
"seo_score": 0-100,
"viral_score": 0-100,
"engagement_score": 0-100,
"quality_score": 0-100,
"improvements": "short suggestion"
}}
"""
    pt = PromptTemplate.from_template(template)
    try:
        response = (pt | llm).invoke({"post_text": post_text})
        data = json.loads(response.content)
        return {
            "seo_score": data.get("seo_score", 70),
            "viral_score": data.get("viral_score", 70),
            "engagement_score": data.get("engagement_score", 70),
            "quality_score": data.get("quality_score", 70),
            "improvements": data.get("improvements", ""),
        }
    except Exception:
        return {
            "seo_score": 70,
            "viral_score": 70,
            "engagement_score": 70,
            "quality_score": 70,
            "improvements": "AI parse failed",
        }

# ---------------------------------------------------
# REACH PREDICTION
# ---------------------------------------------------
def predict_linkedin_reach(post_text, engagement, quality, viral):
    base = viral * 120
    impressions = int(base + random.randint(500, 2000))
    likes = int(impressions * (0.05 + engagement / 1000))
    comments = int(likes * 0.12)
    shares = int(likes * 0.06)
    return {
        "predicted_impressions": impressions,
        "predicted_likes": likes,
        "predicted_comments": comments,
        "predicted_shares": shares,
    }

# ---------------------------------------------------
# CALCULATE QUALITY SCORE
# ---------------------------------------------------
def calculate_quality_score(seo_score, engagement_score, viral_score):
    return round((seo_score + engagement_score + viral_score) / 3, 2)

# ---------------------------------------------------
# AUTO VIRAL LOOP (With Trending Topics)
# ---------------------------------------------------
def auto_generate_until_viral(length, language, category, target_score=90, trending_topics=None):
    attempt = 0
    result = {}

    while True:
        attempt += 1
        # Build AI prompt
        prompt = f"Write a {length} LinkedIn post in {language} about {category}."

        if trending_topics:
            prompt += "\nInclude insights from these trending AI topics:\n"
            for idx, topic in enumerate(trending_topics, 1):
                prompt += f"{idx}. {topic}\n"

        # Generate post
        post_text = generate_post_from_prompt(prompt)
        # ✅ ADD THIS LINE (append viral + SEO + trending hashtags)
        post_text = append_hashtags(post_text, category)
        engagement_score = evaluate_engagement(post_text)
        quality_score = evaluate_quality(post_text)
        seo_keywords = extract_seo_keywords(post_text)
        reach_prediction = predict_reach(post_text)

        result = {
            "post": post_text,
            "engagement_score": engagement_score,
            "quality_score": quality_score,
            "seo_keywords": seo_keywords,
            "reach_prediction": reach_prediction,
            "attempt": attempt
        }

        # Calculate viral score
        keyword_score = calculate_keyword_coverage(post_text, seo_keywords)
        viral_score, _ = calculate_viral_score(result, keyword_score)

        if viral_score >= target_score:
            break

    return result
