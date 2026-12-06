
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Load environment variables
load_dotenv()

# Check API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found. Check your .env file.")

# Initialize Gemini through LangChain
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)

# Test Gemini connection
try:
    response = llm.invoke(
        "Explain Sankranthi festival in South India in 3 sentences."
    )

    print("\nGemini Response:")
    print(response.content)

except Exception as e:
    print(f"Gemini connection failed: {e}")
