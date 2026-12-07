import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv(override=True)
api_key=os.getenv("GEMINI_API_KEY")

llm=ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
)
params={
    "max_new_tokens": 50,
    "min_new_tokens":10,
    "temperature":0.5,
    "top_p":0.9,
    "top_k":50,
}

response=llm.invoke("Explain Python decorators in two sentences.", params)
print(response.content)