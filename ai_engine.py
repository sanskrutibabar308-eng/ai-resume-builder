
from google import genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))

# Get Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

# Create Gemini client
client = genai.Client(api_key=api_key)


def generate_resume_content(user_data, job_description):

    prompt = f"""
You are an expert professional Resume Writer and ATS Specialist.

Your task is to create a high-quality, professional, ATS-friendly
student resume using ONLY the information provided by the candidate.

The resume must follow a clean, modern, single-column professional
resume format suitable for students, freshers, internships and job
applications.

CANDIDATE INFORMATION:
{user_data}

JOB DESCRIPTION:
{job_description}

IMPORTANT RESUME STRUCTURE:

Create the resume using the following sections in exactly this order.

# CANDIDATE FULL NAME

At the top, display the candidate's full name.
Below the name, include available contact information such as:
- Phone number
- Professional email address
- City and location
- LinkedIn profile
- Portfolio or GitHub link

## CAREER OBJECTIVE

Write a short, meaningful and professional career objective.
It should communicate the candidate's career goals, relevant
knowledge, interests and the value they can bring to an organization.

## PROFESSIONAL EXPERIENCE

Include professional employment experience if provided.
Mention:
- Company name
- Job designation
- Employment duration
- Responsibilities and contributions

If the candidate has no professional experience, do not invent any.

## INTERNSHIPS

Include internship details if provided.
Mention:
- Organization name
- Internship position
- Duration
- Work performed
- Skills learned

## PROJECTS

Include relevant academic and personal projects.

For every project, provide:
- Project title
- Technologies or tools used
- Project description
- Main responsibilities
- Important features or outcomes

Use clear and professional bullet points.

## EDUCATION

Present educational qualifications in reverse chronological order.

Include available details:
- Degree or course
- College or university
- Year of completion or expected graduation
- Percentage, CGPA or grades

## CERTIFICATES

Include certifications, training programs and workshops
actually completed by the candidate.

Mention the certificate name and issuing organization
when available.

## ROLES AND RESPONSIBILITIES

Include leadership positions, college responsibilities,
student coordination, volunteering and organizational roles
if provided by the candidate.

## EXTRA AND CO-CURRICULAR ACTIVITIES

Include relevant extracurricular activities, competitions,
events, achievements and participation.

## LANGUAGES KNOWN

Mention the languages provided by the candidate and
their proficiency levels if available.

STRICT RULES:

1. Never invent personal information, phone numbers,
   email addresses, qualifications or college names.

2. Never create fake work experience, internships,
   certificates, projects or achievements.

3. If a section has no relevant information, omit that section.
   Do not write "Not Available" or create imaginary information.

4. Improve grammar and wording without changing the
   actual meaning of the candidate's information.

5. Use professional action verbs and concise bullet points.

6. Naturally include relevant keywords from the job description
   without keyword stuffing.

7. Give special attention to student and fresher resumes.

8. Keep the resume formal, readable, well-organized and ATS-friendly.

9. Do not include tables, multiple columns, graphics, emojis,
   decorative symbols or unnecessary introductions.

10. Use Markdown headings and bullet points so that the resume
    can be formatted properly in the website.

11. Keep the candidate's name as the main heading.

12. Do not add explanations, suggestions or comments outside
    the resume.

Return ONLY the completed resume content.
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text
