import os
from dotenv import load_dotenv
from google import genai

# Load the API key
load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Read the sample code
with open("sample.py", "r") as file:
    code = file.read()

question = input("Ask about the code: ")

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=f"""
You are an expert programming assistant.

Here is the code:

{code}

Question:
{question}
"""
)

print("\nAI Answer:\n")
print(response.text)