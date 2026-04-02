import os
import json
import fitz
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def extract_text_from_pdf(pdf_path):
    text = ""
    doc = fitz.open(pdf_path)
    for page in doc:
        text += page.get_text()
    return text.strip()

def generate_interview_questions(resume_text, round_type):
    prompt = f"""
You are an interview assistant.

Generate 6 interview questions from this resume.

Round type: {round_type}

Rules:
- HR => only HR questions
- TECHNICAL => only technical questions
- BOTH => both HR and technical
- Return only JSON in this format:
{{
  "questions": [
    "Question 1",
    "Question 2",
    "Question 3"
  ]
}}

Resume:
{resume_text}
"""

    response = client.responses.create(
        model="gpt-5.4",
        input=prompt
    )

    output_text = response.output_text.strip()

    try:
        data = json.loads(output_text)
        return data.get("questions", [])
    except Exception:
        return [line.strip("- ").strip() for line in output_text.split("\n") if line.strip()]