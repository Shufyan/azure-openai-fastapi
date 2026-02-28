import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    AZURE_OPENAI_API_KEY: str = os.getenv("AZURE_OPENAI_API_KEY")
    AZURE_OPENAI_ENDPOINT: str = os.getenv("AZURE_OPENAI_ENDPOINT")
    AZURE_OPENAI_DEPLOYMENT: str = os.getenv("AZURE_OPENAI_DEPLOYMENT")
    AZURE_OPENAI_API_VERSION: str = os.getenv("AZURE_OPENAI_API_VERSION")
    AZURE_OPENAI_MAX_TOKENS: int = int(os.getenv("AZURE_OPENAI_MAX_TOKENS", 2048))
    AZURE_OPENAI_TEMPERATURE: float = float(os.getenv("AZURE_OPENAI_TEMPERATURE", 0.7))
    AZURE_OPENAI_TOP_P: float = float(os.getenv("AZURE_OPENAI_TOP_P", 1.0))
    AZURE_OPENAI_FREQUENCY_PENALTY: float = float(os.getenv("AZURE_OPENAI_FREQUENCY_PENALTY", 0.0))
    AZURE_OPENAI_PRESENCE_PENALTY: float = float(os.getenv("AZURE_OPENAI_PRESENCE_PENALTY", 0.0))

settings = Settings()