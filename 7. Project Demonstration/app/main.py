from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.routes import router

app = FastAPI(title="FitBuddy - AI Fitness Plan Generator")

app.include_router(router)

@app.get("/health")
def health_check():
    return {"status": "healthy"}
