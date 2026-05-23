

# library to read PDF
from PyPDF2 import PdfReader
# library for google gemini ai
import google.generativeai as genai
import json
import os



# adding api key
my_api_key = os.getenv("API_KEY")
if not my_api_key:
    raise ValueError("Genimi API_KEY not found. Please set environment variable.")

genai.configure(api_key=my_api_key)



def read_resume(file_path):
    reader = PdfReader(file_path)
    text = ""

    for page in reader.pages:
        text += page.extract_text()

    cleaned_text = " ".join(text.split())

    # Limit text for AI
    return cleaned_text[:1500]



def generate_questions(resume_text):
    # AI Prompt
    prompt = f"""
            You are an interviewer.

            Based on the following resume, generate 5 interview questions.

            IMPORTANT:
                -Return output ONLY in JSON format
                -Do NOT add any explanation
                -Format:

            {{
            "questions": [
                "Question 1",
                "Question 2",
                "Question 3",
                "Question 4",
                "Question 5",
            ]
            }}

            Resume:
            {resume_text}
                """
    # Load Gemini model
    model = genai.GenerativeModel("gemini-3-flash-preview")
    # Call Gemini API
    response = model.generate_content(prompt)
    data = json.loads(response.text)
    return data
    


        
def evaluate_answers(answers):
# Evaluation from AI
    prompt = f"""
        You are an interviewer.

        Evaluate the following answers:

        {answers}

        IMPORTANT:
        - Return ONLY valid JSON
        - Do NOT add explanation
        - Do NOT add markdown
        - Do NOT add ```json
        - Do NOT add trailing commas

        Format:

        [
            {{
                "question": "...",
                "score": "x/10",
                "feedback": "..."
            }}
        ]
        """
        
    model = genai.GenerativeModel("gemini-3-flash-preview")
    response = model.generate_content(prompt)
    data = json.loads(response.text)
    return data