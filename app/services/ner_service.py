"""
NER (Named Entity Recognition) service for the Text NER Extraction API.
"""
import time
import requests
from typing import List, Dict, Any, Optional
from config import settings
from utils.logger import get_logger

logger = get_logger()


class NERService:
    """Service for Named Entity Recognition operations."""
    
    def __init__(self):
        """Initialize the NER service with Hugging Face API configuration."""
        self.api_url = "https://router.huggingface.co/hf-inference/models/Babelscape/wikineural-multilingual-ner"
        self.api_token = settings.api_token
        self.headers = {
            "Authorization": f"Bearer {self.api_token}",
            "Content-Type": "application/json"
        }
        logger.info(f"NER service initialized with model: {settings.model_name}")
    
    async def analyze_text(
        self, 
        text: str, 
        confidence_threshold: float = None
    ) -> tuple[List[Dict[str, Any]], float]:
        """
        Analyze text for named entities.
        
        Args:
            text: Text to analyze
            confidence_threshold: Minimum confidence threshold
            
        Returns:
            Tuple of (entities, processing_time)
        """
        if confidence_threshold is None:
            confidence_threshold = settings.confidence_threshold
            
        start_time = time.time()
        
        try:
            # Prepare the request payload
            payload = {
                "inputs": text
            }
            
            # Make the API request
            response = requests.post(
                self.api_url,
                headers=self.headers,
                json=payload,
                timeout=30
            )
            
            # Check for errors
            response.raise_for_status()
            
            # Process results
            result = response.json()
            entities = []
            
            for item in result:
                if item.get('score', 0) >= confidence_threshold:
                    entities.append({
                        "text": item.get('word', ''),
                        "entity_group": item.get('entity_group', 'UNKNOWN'),
                        "score": item.get('score', 0.0),
                        "start": item.get('start', 0),
                        "end": item.get('end', 0)
                    })
            
            processing_time = time.time() - start_time
            return entities, processing_time
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Error in NER analysis: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error in NER analysis: {e}")
            raise
    
    async def analyze_batch(
        self, 
        texts: List[str], 
        confidence_threshold: float = None
    ) -> tuple[List[Dict[str, Any]], float]:
        """
        Analyze multiple texts for named entities.
        
        Args:
            texts: List of texts to analyze
            confidence_threshold: Minimum confidence threshold
            
        Returns:
            Tuple of (results, total_processing_time)
        """
        if confidence_threshold is None:
            confidence_threshold = settings.confidence_threshold
            
        start_time = time.time()
        results = []
        
        try:
            for text in texts:
                entities, _ = await self.analyze_text(text, confidence_threshold)
                results.append({
                    "text": text,
                    "entities": entities,
                    "count": len(entities)
                })
            
            total_time = time.time() - start_time
            return results, total_time
            
        except Exception as e:
            logger.error(f"Error in batch NER analysis: {e}")
            raise
    
    def get_supported_languages(self) -> List[str]:
        """Get list of supported languages."""
        return [
            "German", "English", "Spanish", "French", "Italian", 
            "Dutch", "Polish", "Portuguese", "Russian"
        ] 