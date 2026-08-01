import os
import google.generativeai as genai

from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer

# ===========================================
# Load Environment Variables
# ===========================================

load_dotenv()

GEMINI_API_KEY = os.getenv("AQ.Ab8RN6K7meEIHT0hAF4i_9ti36y18PpkvcGPxcPmVcVZpqYMXQ")

# ===========================================
# Configure Gemini
# ===========================================

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

gemini_model = genai.GenerativeModel("gemini-3.6-flash")

# ===========================================
# Load Embedding Model
# ===========================================

print("\nLoading Embedding Model...")

embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

print("Embedding Model Loaded Successfully!")