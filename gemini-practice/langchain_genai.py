import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv(override=True)

api_key = os.getenv("GEMINI_API_KEY")

print("API key loaded:", bool(api_key))

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=api_key,
    vertexai=False,
    temperature=0
)

response = llm.invoke("Explain Python decorators in two sentences.")

print(response.content)