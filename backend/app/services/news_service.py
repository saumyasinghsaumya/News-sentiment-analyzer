import requests

from app.core.config import settings
from app.services.sentiment_service import analyze_sentiment


def get_top_headlines():
    url = (
        "https://newsapi.org/v2/top-headlines"
        f"?country=us"
        f"&apiKey={settings.NEWS_API_KEY}"
    )

    response = requests.get(url)
    data = response.json()
    results = []

    for article in data["articles"]:
        title = article.get("title", "")
        sentiment = analyze_sentiment(title)

        results.append({
            "title": title,
            "source": article["source"]["name"],
            "publishedAt": article["publishedAt"],
            "sentiment": sentiment["sentiment"],
            "score": sentiment["score"]
        })

    return results


def get_sentiment_summary():
    url = (
        "https://newsapi.org/v2/top-headlines"
        f"?country=us"
        f"&apiKey={settings.NEWS_API_KEY}"
    )

    response = requests.get(url)
    data = response.json()

    positive = 0
    negative = 0
    neutral = 0

    for article in data["articles"]:
        title = article.get("title", "")
        result = analyze_sentiment(title)

        if result["sentiment"] == "Positive":
            positive += 1
        elif result["sentiment"] == "Negative":
            negative += 1
        else:
            neutral += 1

    return {
        "total_articles": len(data["articles"]),
        "positive": positive,
        "negative": negative,
        "neutral": neutral
    }


def get_dashboard_data():
    articles = get_top_headlines()

    positive = 0
    negative = 0
    neutral = 0

    for article in articles:
        if article["sentiment"] == "Positive":
            positive += 1
        elif article["sentiment"] == "Negative":
            negative += 1
        else:
            neutral += 1

    return {
        "summary": {
            "total_articles": len(articles),
            "positive": positive,
            "negative": negative,
            "neutral": neutral
        },
        "articles": articles
    }


def search_news(query: str):
    url = (
        "https://newsapi.org/v2/everything"
        f"?q={query}"
        f"&sortBy=publishedAt"
        f"&apiKey={settings.NEWS_API_KEY}"
    )

    response = requests.get(url)
    data = response.json()
    results = []

    for article in data.get("articles", []):
        title = article.get("title", "")
        sentiment = analyze_sentiment(title)

        results.append({
            "title": title,
            "source": article["source"]["name"],
            "publishedAt": article["publishedAt"],
            "sentiment": sentiment["sentiment"],
            "score": sentiment["score"]
        })

    return {
        "keyword": query,
        "total_articles": len(results),
        "articles": results
    }
def get_chart_data():

    articles = get_top_headlines()

    positive = 0
    negative = 0
    neutral = 0

    for article in articles:

        if article["sentiment"] == "Positive":
            positive += 1

        elif article["sentiment"] == "Negative":
            negative += 1

        else:
            neutral += 1

    return {
        "pie_chart": [
            {
                "name": "Positive",
                "value": positive
            },
            {
                "name": "Negative",
                "value": negative
            },
            {
                "name": "Neutral",
                "value": neutral
            }
        ]
    }