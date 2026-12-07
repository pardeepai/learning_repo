
import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Initialize Gemini client
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Call Gemini model
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Explain Python decorators with a simple example."
)

# Extract generated response
print(response.text)
