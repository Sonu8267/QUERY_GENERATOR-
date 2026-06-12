import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel("gemini-2.5-flash")

def generate_sql(user_input):
    prompt = f"""
    Convert the following natural language request into a SQL query.

    Request:
    {user_input}

    Return only the SQL query.
    """

    response = model.generate_content(prompt)
    return response.text