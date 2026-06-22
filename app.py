from openai import OpenAI
from dotenv import load_dotenv
import os

# Load API key
load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

print("=== AI Study Assistant ===")

notes = input("\nPaste your study notes:\n")

while True:
    question = input("\nAsk a question about the notes (or type 'exit'): ")

    if question.lower() == "exit":
        break

    prompt = f"""
You are a study assistant.

Study Notes:
{notes}

Question:
{question}

Answer based only on the study notes.
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    answer = response.choices[0].message.content

    print("\nAnswer:")
    print(answer)