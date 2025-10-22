# news_fetcher_tool.py
import os
import requests
from crewai.tools import tool  

@tool("News Fetcher Tool")
def news_fetcher_tool(topic: str) -> list:
    """
    Fetches latest news articles about a given topic using Serper.dev Google News API.
    Returns a list of up to 5 articles: [{"title": str, "link": str, "snippet": str}]
    """
    url = "https://google.serper.dev/news"
    payload = {"q": topic, "num": 5}
    headers = {
        "X-API-KEY": os.getenv("SERPER_API_KEY"),
        "Content-Type": "application/json"
    }
    response = requests.post(url, json=payload, headers=headers)
    news_results = response.json().get("news", [])

    articles = []
    for item in news_results[:5]:
        articles.append({
            "title": item.get("title", "No title"),
            "link": item.get("link", ""),
            "snippet": item.get("snippet", "")
        })
    return articles
