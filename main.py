
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
from pathlib import Path

from ai_engine import generate_resume_content

app = FastAPI()

# Project directory
BASE_DIR = Path(__file__).resolve().parent


# Resume form information
class ResumeRequest(BaseModel):
    name: str
    phone: str = ""
    email: str = ""
    location: str = ""

    linkedin: str = ""
    github: str = ""
    portfolio: str = ""

    objective: str = ""
    education: str = ""
    skills: str = ""
    technical_skills: str = ""
    soft_skills: str = ""

    experience: str = ""
    professional_experience: str = ""
    internships: str = ""

    projects: str = ""

    certificates: str = ""
    roles_responsibilities: str = ""
    activities: str = ""
    languages: str = ""

    job_description: str = ""


@app.get("/")
async def home():
    return FileResponse(BASE_DIR / "index.html")


@app.post("/generate")
async def generate_resume(data: ResumeRequest):

    user_data = f"""
CANDIDATE PERSONAL DETAILS:

Full Name:
{data.name}

Phone Number:
{data.phone}

Email Address:
{data.email}

City / Location:
{data.location}

ONLINE PROFILES:

LinkedIn:
{data.linkedin}

GitHub:
{data.github}

Portfolio:
{data.portfolio}

CAREER OBJECTIVE:
{data.objective}

EDUCATION:
{data.education}

TECHNICAL SKILLS:
{data.technical_skills}

Other Skills:
{data.skills}

SOFT SKILLS:
{data.soft_skills}

PROFESSIONAL EXPERIENCE:
{data.professional_experience}

Additional Experience:
{data.experience}

INTERNSHIPS:
{data.internships}

PROJECTS:
{data.projects}

CERTIFICATES:
{data.certificates}

ROLES AND RESPONSIBILITIES:
{data.roles_responsibilities}

EXTRA AND CO-CURRICULAR ACTIVITIES:
{data.activities}

LANGUAGES KNOWN:
{data.languages}
"""

    resume = generate_resume_content(
        user_data,
        data.job_description
    )

    return {"resume": resume}
