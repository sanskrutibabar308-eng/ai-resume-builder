
from fastapi import FastAPI, Request
from pydantic import BaseModel
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pathlib import Path

from ai_engine import generate_resume_content

app = FastAPI()


# Resume form information
class ResumeRequest(BaseModel):

    # Basic details
    name: str
    phone: str = ""
    email: str = ""
    location: str = ""

    # Online profiles
    linkedin: str = ""
    github: str = ""
    portfolio: str = ""

    # Career details
    objective: str = ""
    education: str = ""
    skills: str = ""
    technical_skills: str = ""
    soft_skills: str = ""

    # Experience
    experience: str = ""
    professional_experience: str = ""
    internships: str = ""

    # Projects
    projects: str = ""

    # Additional resume sections
    certificates: str = ""
    roles_responsibilities: str = ""
    activities: str = ""
    languages: str = ""

    # Job description
    job_description: str = ""


@app.post("/generate")
async def generate_resume(data: ResumeRequest):

    # Collect all candidate information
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

    # Generate professional resume using Gemini
    resume = generate_resume_content(
        user_data,
        data.job_description
    )

    return {
        "resume": resume
    }


# Frontend configuration
BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"


app.mount(
    "/static",
    StaticFiles(directory=FRONTEND_DIR / "static"),
    name="static"
)


templates = Jinja2Templates(
    directory=FRONTEND_DIR / "templates"
)


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )
