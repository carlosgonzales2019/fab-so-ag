import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    SITE_PATH = os.getenv("SITE_PATH")
    # El nombre del modelo va entre comillas directamente
    MODEL_NAME = "groq/llama-3.3-70b-versatile"