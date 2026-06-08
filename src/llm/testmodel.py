# test_model.py

import google.generativeai as genai
import os

genai.configure(
    api_key=os.getenv("GOOGLE_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-3-flash"
)

response = model.generate_content(
    "What is AWS EC2?"
)

print(response.text)