from google import genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Get API key
api_key = os.getenv("GEMINI_API_KEY")

# Check whether API key exists
if not api_key:
    raise ValueError(
        "GEMINI_API_KEY not found. Check your .env file."
    )

# Create client
client = genai.Client(api_key=api_key)

# Call Gemma model
response = client.models.generate_content(
    model="gemma-4-26b-a4b-it",
    contents="Explain Generative AI in simple terms."
)

# Print the response
print(response.text)