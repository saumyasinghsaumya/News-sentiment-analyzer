from fastapi import FastAPI
from app.core.config import settings
from app.core.database import db
from app.api.auth import router as auth_router
from app.dependencies.auth import get_current_user
from fastapi import Depends
from app.api.news import router as news_router


from app.core.security import decode_access_token

app = FastAPI(
    title="AI-Powered News Sentiment Dashboard API",
    version="1.0.0"
)

# Register all routers
app.include_router(auth_router)


@app.get("/")
def home():
    return {
        "message": "AI News Sentiment Dashboard API is running 🚀",
        "database": settings.DATABASE_NAME,
        "algorithm": settings.ALGORITHM
    }


@app.get("/test-db")
def test_db():
    return {
        "database": db.name
    }

@app.get("/me")
async def me(
    current_user=Depends(get_current_user)
):
    return {
        "username": current_user["username"],
        "email": current_user["email"]
    } 


@app.get("/test-token")
async def test_token(token: str):
    return decode_access_token(token)



app.include_router(news_router)