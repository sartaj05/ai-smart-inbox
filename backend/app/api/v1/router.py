from fastapi import APIRouter

from app.api.v1.inbox import router as inbox_router

api_router = APIRouter()
api_router.include_router(inbox_router)
