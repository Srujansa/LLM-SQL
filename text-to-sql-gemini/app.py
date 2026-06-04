from dotenv import load_dotenv
import google.generativeai as genai
import sqlite3
import os

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

PROMPT = """
You are an expert SQL assistant.

Convert the user's English question into a valid SQLite query.

Database: STUDENT

Columns:
NAME
CLASS
MARKS

Examples:

Question: Show all students
SQL:
SELECT * FROM STUDENT;

Question: How many students are there?
SQL:
SELECT COUNT(*) FROM STUDENT;

Return ONLY the SQL query.
Do not return explanations.
Do not use markdown.
"""

def generate_sql(question):
    model = genai.GenerativeModel("gemini-1.5-flash")
    response = model.generate_content(PROMPT + "\nQuestion: " + question)
    return response.text.strip()

def execute_sql(query):
    conn = sqlite3.connect("student.db")
    cur = conn.cursor()
    cur.execute(query)
    rows = cur.fetchall()
    conn.close()
    return rows

def main():
    print("=== Gemini Text-to-SQL ===")

    while True:
        question = input("\nAsk Question (type exit to quit): ")

        if question.lower() == "exit":
            break

        try:
            sql_query = generate_sql(question)

            print("\nGenerated SQL:")
            print(sql_query)

            result = execute_sql(sql_query)

            print("\nResult:")
            for row in result:
                print(row)

        except Exception as e:
            print("Error:", e)

if __name__ == "__main__":
    main()
