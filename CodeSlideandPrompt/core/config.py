"""Configuration module for the AI Thuc Chien project."""

import os
from pathlib import Path

from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# ============================================================================
# SENSITIVE VARIABLES - Loaded from .env file
# ============================================================================
API_KEY = os.getenv("AI_THUCCHIEN_API_KEY")
BASE_URL = os.getenv("BASE_URL", "https://api.thucchien.ai")
DEFAULT_MODEL = os.getenv("DEFAULT_MODEL", "gemini-2.5-flash")

# Output directories (from .env)
OUTPUT_DIR = os.getenv("OUTPUT_DIR", "./output")
OUTPUT_IMAGES_DIR = os.getenv("OUTPUT_IMAGES_DIR", "./output/images")
OUTPUT_VIDEOS_DIR = os.getenv("OUTPUT_VIDEOS_DIR", "./output/videos")
OUTPUT_AUDIO_DIR = os.getenv("OUTPUT_AUDIO_DIR", "./output/audio")

# ============================================================================
# NON-SENSITIVE VARIABLES - Application configuration
# ============================================================================

# Model parameters (None means use API defaults)
DEFAULT_TEMPERATURE = None
DEFAULT_MAX_TOKENS = None
DEFAULT_TOP_P = None
DEFAULT_FREQUENCY_PENALTY = None
DEFAULT_PRESENCE_PENALTY = None

# System messages
DEFAULT_SYSTEM_MESSAGE = "Bạn là một trợ lý ảo thông minh và hữu ích."

# Request configuration
TIMEOUT = 30  # seconds
MAX_RETRIES = 3
RETRY_DELAY = 1  # seconds

# Response configuration
STREAM_RESPONSE = False
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")  # Can be overridden in .env

# Log file configuration
LOG_TO_FILE = True
LOG_TO_CONSOLE = True

# Validation
def validate_config():
    """Validate that all required configuration values are set."""
    if not API_KEY:
        raise ValueError(
            "API_KEY is required but not set. "
            "Please set AI_THUCCHIEN_API_KEY in your .env file"
        )
    if not BASE_URL:
        raise ValueError("BASE_URL is required but not set")
    return True

def ensure_output_dirs():
    """Create output directories if they don't exist"""
    dirs = [OUTPUT_DIR, OUTPUT_IMAGES_DIR, OUTPUT_VIDEOS_DIR, OUTPUT_AUDIO_DIR]
    for directory in dirs:
        Path(directory).mkdir(parents=True, exist_ok=True)

def get_output_path(filename, file_type='image'):
    """
    Get full output path for a file
    
    Args:
        filename (str): Name of the file
        file_type (str): Type of file - 'image', 'video', or 'audio'
    
    Returns:
        str: Full path to the output file
    """
    ensure_output_dirs()
    
    if file_type == 'image':
        return os.path.join(OUTPUT_IMAGES_DIR, filename)
    elif file_type == 'video':
        return os.path.join(OUTPUT_VIDEOS_DIR, filename)
    elif file_type == 'audio':
        return os.path.join(OUTPUT_AUDIO_DIR, filename)
    else:
        return os.path.join(OUTPUT_DIR, filename)