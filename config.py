
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Get Groq API key
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found. Check your .env file.")

# AutoGen LLM configuration
llm_config = {
    "config_list": [
        {
            "model": "openai/gpt-oss-20b",
            "api_key": GROQ_API_KEY,
            "base_url": "https://api.groq.com/openai/v1",
            "api_type": "openai"
        }
    ],
    "temperature": 0.3,
    "timeout": 120
}

print("Groq API configuration loaded successfully!")
