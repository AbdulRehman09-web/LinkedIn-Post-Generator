# viral_hashtag_predictor.py
from llm_helper import llm
from langchain_core.prompts import PromptTemplate


def predict_viral_hashtags(post_text):
    """
    AI predicts most viral LinkedIn hashtags.
    """

    template = """
    You are a LinkedIn growth strategist.

    Based on this post, suggest 5 hashtags most likely to go viral.
    Focus on engagement and discoverability.

    Return ONLY hashtags separated by space.

    Post:
    {post}
    """

    chain = PromptTemplate.from_template(template) | llm
    response = chain.invoke({"post": post_text})

    tags = response.content.strip().split()

    # ensure valid format
    return [tag if tag.startswith("#") else "#" + tag for tag in tags[:5]]
