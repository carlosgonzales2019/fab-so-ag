import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    SITE_PATH = os.getenv("SITE_PATH")
    # Definimos el modelo directamente como un texto (string)
    MODEL_NAME = "groq/llama-3.3-70b-versatile"