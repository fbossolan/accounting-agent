import os
from dotenv import load_dotenv

# env keys
load_dotenv(override=True)
API_KEY = os.getenv("OPENROUTER_API_KEY")

# model url and name
BASE_URL = "https://openrouter.ai/api/v1"
MODEL = "openrouter/free"
