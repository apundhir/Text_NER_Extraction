#!/usr/bin/env python3
"""
Production server for the Text NER Extraction API.
"""
import uvicorn
import sys
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from config import settings
from utils.logger import setup_logger

# Set up logging
logger = setup_logger()


def main():
    """Main function to run the server."""
    logger.info("Starting Text NER Extraction API server")
    logger.info(f"Host: {settings.host}")
    logger.info(f"Port: {settings.port}")
    logger.info(f"Log level: {settings.log_level}")
    
    # Configure uvicorn
    uvicorn_config = {
        "app": "app.main:app",
        "host": settings.host,
        "port": settings.port,
        "workers": settings.workers,
        "log_level": settings.log_level.lower(),
        "access_log": True,
        "use_colors": False,  # Disable colors for production
        "reload": False,  # Disable reload for production
    }
    
    try:
        uvicorn.run(**uvicorn_config)
    except KeyboardInterrupt:
        logger.info("Server stopped by user")
    except Exception as e:
        logger.error(f"Server error: {str(e)}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main() 