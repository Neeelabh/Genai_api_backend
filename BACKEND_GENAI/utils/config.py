# # .env
# DATABASE_URL=postgresql://user:password@localhost:5432/fintech
# OPENAI_API_KEY=sk-xxxx
# FMP_API_KEY=your_fmp_key
# REDIS_URL=redis://localhost:6379
# SECRET_KEY=supersecretjwtkey

# app/utils/config.py
import os   
from pydantic import BaseSettings
class Settings(BaseSettings):
    database_url: str = os.getenv("DATABASE_URL", "postgresql://user:pass@localhost/db")
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
    fmp_api_key: str = os.getenv("FMP_API_KEY", "")
    redis_url: str = os.getenv("REDIS_URL", "redis://localhost:6379")
    secret_key: str = os.getenv("SECRET_KEY", "your-secret")
settings = Settings()
# --- IGNORE ---