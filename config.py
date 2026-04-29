import os
from dotenv import load_dotenv
# Load environment variables from .env file

load_dotenv()
# Groq API configuration
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL")
# Qdrant API configuration
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")
QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_COLLECTION_NAME = os.getenv("QDRANT_COLLECTION_NAME")
# Twilio API configuration
TWILLIO_ACCOUNT_SID = os.getenv("TWILLIO_ACCOUNT_SID")  
TWILLIO_AUTH_TOKEN = os.getenv("TWILLIO_AUTH_TOKEN")
TWILLIO_WHATSAPP_NUMBER = os.getenv("TWILLIO_WHATSAPP_NUMBER")
# Hugging Face API configuration
HF_TOKEN = os.getenv("HF_TOKEN")
