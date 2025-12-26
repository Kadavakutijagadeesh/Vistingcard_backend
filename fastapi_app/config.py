import os
from dotenv import load_dotenv

# Load the .env file
load_dotenv()

class Settings:
    DATABASE_URL: str = os.getenv("DATABASE_URL")

# Create a single instance
settings = Settings()
