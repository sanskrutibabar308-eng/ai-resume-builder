from google import genai
from dotenv import load_dotenv
import os

# Load .env
load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))

# Get Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

# Create Gemini client
client = genai.Client(api_key=api_key)


def generate_resume_content(user_data, job_description):

    prompt = f"""
You are an expert ATS Resume Writer and Career Assistant.

Create a professional ATS-friendly resume using the candidate
information and job description provided below.

CANDIDATE INFORMATION:
{user_data}

JOB DESCRIPTION:
{job_description}

Create the following sections:

1. Professional Summary
2. Technical Skills
3. Soft Skills
4. Education
5. Work Experience
6. Projects
7. Certifications
8. Achievements

Rules:
- Make the resume ATS-friendly.
- Use relevant keywords from the job description naturally.
- Do not invent qualifications or experience.
- Improve the wording of the candidate's actual information.
- Use professional action verbs.
- Keep the content concise and professional.
- If the candidate is a fresher, make the resume suitable for a fresher.
- Return only the resume content.
    """
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text