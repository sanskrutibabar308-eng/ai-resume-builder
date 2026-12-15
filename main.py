from fastapi import FastAPI
from pydantic import BaseModel
from ai_engine import generate_resume_content
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pathlib import Path

app = FastAPI()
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

    return {
        "resume": resume
    }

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