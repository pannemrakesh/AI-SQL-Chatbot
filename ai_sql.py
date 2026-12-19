import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(
    api_key = os.getenv("GEMINI_API_KEY")
)

def generate_sql(question):
    prompt = f"""
            You are an SQL expert.

        Database table: employees

        Columns:
        emp_id, name, department, salary, city

        Convert the user's question into SQLite SQL.

        Only generate SELECT queries.
        Do not use markdown.
        Return only the SQL query.

        User question :{question}

    """

    response = client.models.generate_content(
        model = "gemini-3.5-flash-lite",
        contents = prompt
    )

    return response.text.strip()