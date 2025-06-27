"""
NER (Named Entity Recognition) router for the Text NER Extraction API.
"""
from typing import List, Dict, Any, Optional
from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, Field

from config import settings
from utils.logger import get_logger
from app.services.ner_service import NERService

router = APIRouter()
logger = get_logger()

# Initialize NER service
ner_service = NERService()


class AnalyzeRequest(BaseModel):
    """Request model for text analysis."""
    text: str = Field(..., description="Text to analyze", min_length=1, max_length=10000)
    confidence_threshold: Optional[float] = Field(
        default=settings.confidence_threshold,
        description="Minimum confidence threshold for entity detection",
        ge=0.0,
        le=1.0
    )


class AnalyzeResponse(BaseModel):
    """Response model for text analysis."""
    text: str
    entities: List[Dict[str, Any]]
    processing_time: float
    model: str


class BatchAnalyzeRequest(BaseModel):
    """Request model for batch text analysis."""
    texts: List[str] = Field(..., description="List of texts to analyze", min_items=1, max_items=100)
    confidence_threshold: Optional[float] = Field(
        default=settings.confidence_threshold,
        description="Minimum confidence threshold for entity detection",
        ge=0.0,
        le=1.0
    )


class BatchAnalyzeResponse(BaseModel):
    """Response model for batch text analysis."""
    results: List[Dict[str, Any]]
    total_processing_time: float
    model: str


@router.post("/analyze", response_model=AnalyzeResponse)
async def analyze_text(request: AnalyzeRequest):
    """Analyze text for named entities."""
    try:
        logger.info(f"Analyzing text: '{request.text[:50]}{'...' if len(request.text) > 50 else ''}'")
        
        entities, processing_time = await ner_service.analyze_text(
            request.text, 
            request.confidence_threshold
        )
        
        logger.info(f"Found {len(entities)} entities in {processing_time:.3f}s")
        
        return AnalyzeResponse(
            text=request.text,
            entities=entities,
            processing_time=processing_time,
            model=settings.model_name
        )
        
    except Exception as e:
        logger.error(f"Error analyzing text: {e}")
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


@router.post("/analyze/batch", response_model=BatchAnalyzeResponse)
async def analyze_batch(request: BatchAnalyzeRequest):
    """Analyze multiple texts for named entities."""
    try:
        logger.info(f"Analyzing batch of {len(request.texts)} texts")
        
        results, total_time = await ner_service.analyze_batch(
            request.texts,
            request.confidence_threshold
        )
        
        logger.info(f"Processed {len(request.texts)} texts in {total_time:.3f}s")
        
        return BatchAnalyzeResponse(
            results=results,
            total_processing_time=total_time,
            model=settings.model_name
        )
        
    except Exception as e:
        logger.error(f"Error analyzing batch: {e}")
        raise HTTPException(status_code=500, detail=f"Batch analysis failed: {str(e)}")


@router.get("/supported-languages")
async def get_supported_languages():
    """Get list of supported languages."""
    try:
        languages = ner_service.get_supported_languages()
        return languages
    except Exception as e:
        logger.error(f"Error getting supported languages: {e}")
        raise HTTPException(status_code=500, detail="Failed to get supported languages")


@router.get("/entities/persons")
async def extract_persons(
    text: str = Query(..., description="Text to analyze"),
    confidence_threshold: float = Query(
        default=settings.confidence_threshold,
        description="Minimum confidence threshold",
        ge=0.0,
        le=1.0
    )
):
    """Extract person entities from text."""
    try:
        entities, _ = await ner_service.analyze_text(text, confidence_threshold)
        persons = [entity["text"] for entity in entities if entity["entity_group"] == "PER"]
        return {"persons": persons}
    except Exception as e:
        logger.error(f"Error extracting persons: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to extract persons: {str(e)}")


@router.get("/entities/locations")
async def extract_locations(
    text: str = Query(..., description="Text to analyze"),
    confidence_threshold: float = Query(
        default=settings.confidence_threshold,
        description="Minimum confidence threshold",
        ge=0.0,
        le=1.0
    )
):
    """Extract location entities from text."""
    try:
        entities, _ = await ner_service.analyze_text(text, confidence_threshold)
        locations = [entity["text"] for entity in entities if entity["entity_group"] == "LOC"]
        return {"locations": locations}
    except Exception as e:
        logger.error(f"Error extracting locations: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to extract locations: {str(e)}")


@router.get("/entities/organizations")
async def extract_organizations(
    text: str = Query(..., description="Text to analyze"),
    confidence_threshold: float = Query(
        default=settings.confidence_threshold,
        description="Minimum confidence threshold",
        ge=0.0,
        le=1.0
    )
):
    """Extract organization entities from text."""
    try:
        entities, _ = await ner_service.analyze_text(text, confidence_threshold)
        organizations = [entity["text"] for entity in entities if entity["entity_group"] == "ORG"]
        return {"organizations": organizations}
    except Exception as e:
        logger.error(f"Error extracting organizations: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to extract organizations: {str(e)}")


@router.get("/entities/{entity_type}")
async def extract_entities_by_type(
    entity_type: str,
    text: str = Query(..., description="Text to analyze"),
    confidence_threshold: float = Query(
        default=settings.confidence_threshold,
        description="Minimum confidence threshold",
        ge=0.0,
        le=1.0
    )
):
    """Extract entities of a specific type from text."""
    try:
        entities, _ = await ner_service.analyze_text(text, confidence_threshold)
        filtered_entities = [
            entity["text"] for entity in entities 
            if entity["entity_group"].upper() == entity_type.upper()
        ]
        return {f"{entity_type.lower()}s": filtered_entities}
    except Exception as e:
        logger.error(f"Error extracting {entity_type} entities: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to extract {entity_type} entities: {str(e)}") 