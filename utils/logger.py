"""
Logging configuration for the Text NER Extraction API.
"""
import logging
import logging.handlers
import os
from typing import Optional
from config import settings, LOGGER_NAME


def setup_logger(
    name: Optional[str] = None,
    level: Optional[str] = None,
    log_file: Optional[str] = None
) -> logging.Logger:
    """
    Set up a logger with console and file handlers.
    
    Args:
        name: Logger name (defaults to LOGGER_NAME from config)
        level: Logging level (defaults to settings.log_level)
        log_file: Log file path (defaults to settings.log_file)
    
    Returns:
        Configured logger instance
    """
    # Use defaults from config if not provided
    name = name or LOGGER_NAME
    level = level or settings.log_level
    log_file = log_file or settings.log_file
    
    # Create logger
    logger = logging.getLogger(name)
    logger.setLevel(getattr(logging, level.upper()))
    
    # Avoid adding handlers if they already exist
    if logger.handlers:
        return logger
    
    # Create formatter
    formatter = logging.Formatter(settings.log_format)
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(getattr(logging, level.upper()))
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    
    # File handler (if log_file is specified)
    if log_file:
        # Ensure log directory exists
        log_dir = os.path.dirname(log_file)
        if log_dir and not os.path.exists(log_dir):
            os.makedirs(log_dir, exist_ok=True)
        
        # Create rotating file handler
        file_handler = logging.handlers.RotatingFileHandler(
            log_file,
            maxBytes=settings.log_max_size * 1024 * 1024,  # Convert MB to bytes
            backupCount=settings.log_backup_count
        )
        file_handler.setLevel(getattr(logging, level.upper()))
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    
    return logger


def get_logger(name: Optional[str] = None) -> logging.Logger:
    """
    Get a logger instance.
    
    Args:
        name: Logger name (defaults to LOGGER_NAME from config)
    
    Returns:
        Logger instance
    """
    return logging.getLogger(name or LOGGER_NAME) 