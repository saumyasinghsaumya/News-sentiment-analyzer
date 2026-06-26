from fastapi import APIRouter
from app.services.sentiment_service import analyze_sentiment
from app.services.news_service import get_chart_data



from app.services.news_service import (
    get_top_headlines,
    get_sentiment_summary,
    get_dashboard_data,
    search_news
)

router = APIRouter(
    prefix="/news",
    tags=["News"]
)


@router.get("/top-headlines")
def top_headlines():
    return get_top_headlines()

from app.services.sentiment_service import analyze_sentiment


@router.get("/analyze")
def analyze(text: str):
    return analyze_sentiment(text)

@router.get("/summary")
def sentiment_summary():
    return get_sentiment_summary()

@router.get("/dashboard")
def dashboard():
    return get_dashboard_data()


@router.get("/search")
def search(query: str):
    return search_news(query)

@router.get("/chart-data")
def chart_data():
    return get_chart_data()
