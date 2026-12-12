from fastapi import APIRouter, Depends
from src.config import get_settings, Settings

app_info_router = APIRouter(
    prefix = "/api/v0.1",
    tags = ["App Info"]
)

@app_info_router.get("/app-info")
def get_app_info(request:Settings = Depends(get_settings)):
    
    app_name = request.APP_NAME
    app_version = request.APP_VERSION
    
    return {
        "app_name": app_name,
        "app_version": app_version
    }
