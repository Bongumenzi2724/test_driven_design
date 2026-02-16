from fastapi import FastAPI
from .routes import api_router

app=FastAPI(title="Test Driven Simple API")

app.add_route(api_router)