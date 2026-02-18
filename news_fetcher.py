import requests
from bs4 import BeautifulSoup

def fetch_latest_ai_news(max_articles=10):
    """
    Fetch latest AI news headlines and summaries from Google News RSS.
    """
    news_list = []
    rss_url = "https://news.google.com/rss/search?q=Artificial+Intelligence&hl=en-US&gl=US&ceid=US:en"

    try:
        resp = requests.get(rss_url)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.content, "xml")
        items = soup.find_all("item")[:max_articles]

        for item in items:
            news_list.append({
                "title": item.title.text,
                "link": item.link.text,
                "summary": item.description.text
            })

    except Exception as e:
        print("Error fetching AI news:", e)

    return news_list


def get_ai_trending_topics(max_topics=5):
    """
    Return a list of trending AI news headlines.
    """
    news_items = fetch_latest_ai_news(max_articles=max_topics)
    trending_topics = [item["title"] for item in news_items]
    return trending_topics
