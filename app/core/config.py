import os

BASE_API_URL = "https://hospital-directory.onrender.com"
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
