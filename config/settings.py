import os
from dotenv import load_dotenv

# Cargar variables de entorno del archivo .env
load_dotenv()

class Config:
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    SITE_PATH = os.getenv("SITE_PATH")
    MODEL_NAME = os.getenv("MODEL_NAME")