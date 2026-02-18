from pytrends.request import TrendReq

def get_trending_hashtags(keyword="AI"):
    """
    Fetch trending hashtags safely.
    Returns fallback hashtags if Google Trends fails.
    """

    try:
        # Create connection only when needed
        pytrends = TrendReq(
            hl="en-US",
            tz=360,
            timeout=(10, 25)  # increase timeout
        )

        pytrends.build_payload([keyword])
        trends = pytrends.related_queries()

        if trends[keyword]["top"] is not None:
            hashtags = [
                "#" + row["query"].replace(" ", "")
                for _, row in trends[keyword]["top"].head(5).iterrows()
            ]
            return hashtags

    except Exception as e:
        print("⚠️ Google Trends failed:", e)

    # fallback hashtags (always return something)
    return ["#AI", "#MachineLearning", "#Tech", "#Innovation", "#DataScience"]
