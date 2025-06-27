"""
Health check router for the Text NER Extraction API.
"""
from typing import Dict, Any

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from config import settings
from utils.logger import get_logger

logger = get_logger()
router = APIRouter()


class HealthResponse(BaseModel):
    """Health check response model."""
    status: str
    model: str
    api_token_configured: bool
    version: str


@router.get("/")
async def health_check():
    """Health check endpoint."""
    try:
        return {
            "status": "healthy",
            "model": settings.model_name,
            "api_token_configured": bool(settings.api_token),
            "version": settings.api_version
        }
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        raise HTTPException(status_code=500, detail="Health check failed")


@router.get("/ready")
async def readiness_check():
    """Readiness check endpoint."""
    try:
        # Add any additional readiness checks here
        # For example, check if the model is loaded or API token is valid
        return {
            "status": "ready",
            "model": settings.model_name,
            "api_token_configured": bool(settings.api_token)
        }
    except Exception as e:
        logger.error(f"Readiness check failed: {e}")
        raise HTTPException(status_code=503, detail="Service not ready") 