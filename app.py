import streamlit as st
from few_shot import FewShotPosts
from post_generator import auto_generate_until_viral
from news_fetcher import get_ai_trending_topics
from utils import calculate_keyword_coverage, calculate_viral_score

LEN_OPTIONS = ["Short", "Medium", "Long"]
LANG_OPTIONS = ["Hinglish", "English"]

# ---------------------------------------------------------
# VIRAL SCORE DISPLAY
# ---------------------------------------------------------
def display_viral_score(result, keyword_score):
    viral_score, breakdown = calculate_viral_score(result, keyword_score)

    if viral_score >= 90:
        color = "🟢"
    elif viral_score >= 70:
        color = "🟡"
    else:
        color = "🔴"

    tooltip_text = f"""
Virality Breakdown

Engagement: {breakdown['Engagement Contribution']}
Quality: {breakdown['Quality Contribution']}
SEO: {breakdown['SEO Contribution']}

Total Score: {breakdown['Total Viral Score']} / 100
"""

    st.metric("🔥 Viral Score", f"{color} {viral_score}/100", help=tooltip_text)
    st.progress(viral_score)
    return viral_score

# ---------------------------------------------------------
# ENGAGEMENT + QUALITY
# ---------------------------------------------------------
def display_metrics(result):
    engagement = result.get("engagement_score", 0)
    quality = result.get("quality_score", 0)

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Engagement Score", f"{engagement}/100")
    with col2:
        st.metric("Quality Score", f"{quality}/100")

# ---------------------------------------------------------
# AI REACH PREDICTION DISPLAY
# ---------------------------------------------------------
def display_reach_prediction(result):
    rp = result.get("reach_prediction")
    if not rp:
        return

    st.subheader("📊 AI Predicted LinkedIn Reach")
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("👀 Impressions", f"{rp['predicted_impressions']:,}")
    col2.metric("👍 Likes", f"{rp['predicted_likes']:,}")
    col3.metric("💬 Comments", f"{rp['predicted_comments']:,}")
    col4.metric("🔁 Shares", f"{rp['predicted_shares']:,}")

# ---------------------------------------------------------
# UI STYLE
# ---------------------------------------------------------
def apply_custom_styles():
    st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #0e1118, #161b22, #1c2333);
        color: white;
    }
    .post-text {
        background: rgba(255,255,255,0.05);
        padding: 20px;
        border-radius: 14px;
    }
    </style>
    """, unsafe_allow_html=True)

# ---------------------------------------------------------
# MAIN APP
# ---------------------------------------------------------
def main():
    st.set_page_config(page_title="LinkedIn Post Generator", layout="wide")
    apply_custom_styles()

    st.title("🚀 AI Viral LinkedIn Post Generator")
    st.write("Auto-optimized posts with viral scoring + reach prediction")

    col1, col2, col3 = st.columns(3)
    fsp = FewShotPosts()

    with col1:
        selected_category = st.selectbox("Category", options=fsp.get_tags())
    with col2:
        selected_length = st.selectbox("Length", LEN_OPTIONS)
    with col3:
        selected_language = st.selectbox("Language", LANG_OPTIONS)

    # Display Trending AI Topics
    st.subheader("🔥 Trending AI Topics")
    trending_topics = get_ai_trending_topics(max_topics=5)
    for idx, topic in enumerate(trending_topics, 1):
        st.markdown(f"{idx}. {topic}")

    # Generate Viral Post
    if st.button("Generate Viral Post"):
        status = st.empty()
        status.text("AI optimizing for maximum virality...")

        result = auto_generate_until_viral(
            selected_length,
            selected_language,
            selected_category,
            target_score=90,
            trending_topics=trending_topics
        )

        status.success(f"Optimized in {result.get('attempt',1)} attempts")

        keywords = result.get("seo_keywords", [])
        keyword_score = calculate_keyword_coverage(result["post"], keywords)

        st.subheader("Generated Post")
        st.markdown(f'<div class="post-text">{result["post"]}</div>', unsafe_allow_html=True)

        st.subheader("Virality Analysis")
        display_viral_score(result, keyword_score)

        st.subheader("Post Metrics")
        display_metrics(result)
        display_reach_prediction(result)

if __name__ == "__main__":
    main()
