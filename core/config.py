from dotenv import load_dotenv
import os

load_dotenv()

GEMINI_KEY = os.getenv("GOOGLE_API_KEY")
OPEN_AI_KEY = os.getenv("OPEN_API_KEY")


MODEL_GEMINI = "gemini-2.5-flash"
MODEL_OPENAI = "gpt-3"
ENCODING_MODEL = "gpt2"

MAX_INPUT_TOKEN = 4000
MAX_OUTPUT_TOKENS = 800

TEMPERATURE_QNA = 0.2

REQUEST_TIMEOUT = 20
MAX_RETRIES = 3

CHUNK = 400

MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME")
