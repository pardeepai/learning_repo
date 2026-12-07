import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv(override=True)

api_key = os.getenv("GEMINI_API_KEY")

print("API key loaded:", bool(api_key))

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=api_key,
    temperature=0
)
#zero short prompt
prompt = "Explain Python decorators in two sentences."
params={
    "max_new_tokens": 50,
    "min_new_tokens": 10,
    "temperature": 0.5,
    "top_p": 0.9,
    "top_k": 50,
}

response = llm.invoke(prompt,params)

print(response.text)