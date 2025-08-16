from dotenv import load_dotenv
import os
from crewai import LLM

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("❌ Missing GEMINI_API_KEY in environment variables")

llm = LLM(
    model="gemini/gemini-2.0-flash", 
    api_key=api_key,
    temperature=0.5
)
