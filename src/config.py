import os
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path

# Load .env file if python-dotenv is available
try:
    from dotenv import load_dotenv
    env_path = Path(__file__).parent.parent / ".env"
    if env_path.exists():
        load_dotenv(env_path)
        print(f"✅ Loaded environment from {env_path}")
except ImportError:
    pass  # python-dotenv not installed, use os.environ directly


class LLMProvider(Enum):
    MOCK = "mock"
    GEMINI = "gemini"
    GEMINI_FLASH = "gemini-flash"  # Ultra-fast for production
    OPENAI = "openai"
    DEEPSEEK = "deepseek"


@dataclass
class Config:
    # General Settings
    PROJECT_NAME: str = "My 100k Novel"
    OUTPUT_DIR: str = "output"
    STATE_FILE: str = "state.json"
    
    # Generation Settings
    TARGET_TOTAL_WORDS: int = 100000
    CHAPTERS_COUNT: int = 30  # Approx 3300 words per chapter
    SCENES_PER_CHAPTER: int = 4 # Approx 800 words per scene
    
    # LLM Settings
    PROVIDER: LLMProvider = LLMProvider.DEEPSEEK
    API_KEY: str = field(default_factory=lambda: os.getenv("DEEPSEEK_API_KEY", "sk-28eb06d3fccd4da89bbf704c1f8a2c2f"))
    MODEL_NAME: str = "deepseek-chat" 
    
    # Context Settings
    MAX_CONTEXT_WORDS: int = 4000 # DeepSeek has larger context
    
    # Image Settings
    ENABLE_IMAGES: bool = True  # Set to False to keep placeholders
    PREFER_AI_IMAGES: bool = False  # Set to True to prefer DALL-E over stock photos

    OPENAI_API_KEY: str = field(default_factory=lambda: os.getenv("OPENAI_API_KEY", ""))
    
    # Gemini Backup
    GEMINI_API_KEY: str = field(default_factory=lambda: os.getenv("GEMINI_API_KEY", ""))
