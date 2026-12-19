
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

from ai_engine import generate_resume_content

app = FastAPI()

# All uploaded files are in the repository root
BASE_DIR = Path(__file__).resolve().parent

# Load HTML files directly from the root folder
templates = Jinja2Templates(directory=str(BASE_DIR))

# Serve CSS and JavaScript files from the root folder
app.mount(
    "/static",
    StaticFiles(directory=str(BASE_DIR)),
    name="static"
)


class ResumeRequest(BaseModel):
    name: str
    education: str
    skills: str
    experience: str
    job_description: str


@app.post("/generate")
async def generate_resume(data: ResumeRequest):

    user_data = f"""
Name: {data.name}

Education:
{data.education}

Skills:
{data.skills}

Experience / Projects:
{data.experience}
"""

    resume = generate_resume_content(
        user_data,
        data.job_description
    )

    return {"resume": resume}


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )
