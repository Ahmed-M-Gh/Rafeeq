from .routes import app_info_router
from fastapi import FastAPI

app = FastAPI()

app.include_router(app_info_router)