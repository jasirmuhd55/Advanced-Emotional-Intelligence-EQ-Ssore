from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from eq_engine import *

app = FastAPI()

# Charts folder
app.mount("/charts", StaticFiles(directory="charts"), name="charts")

# Templates
templates = Jinja2Templates(directory="templates")


# ============================================
# HOME PAGE
# ============================================

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):

    return templates.TemplateResponse(

        "index.html",

        {
            "request": request
        }

    )


# ============================================
# START ASSESSMENT
# ============================================

@app.post("/start", response_class=HTMLResponse)
async def start_assessment(

    request: Request,

    name: str = Form(...),
    age: int = Form(...),
    gender: str = Form(...),
    profession: str = Form(...)

):

    scenario = generate_scenario(
        profession,
        age
    )

    questions = get_questions()

    return templates.TemplateResponse(

        "questions.html",

        {

            "request": request,
            "name": name,
            "age": age,
            "gender": gender,
            "scenario": scenario,
            "questions": questions

        }

    )


# ============================================
# SUBMIT ANSWERS
# ============================================

@app.post("/submit", response_class=HTMLResponse)
async def submit_answers(

    request: Request,

    name: str = Form(...),
    age: int = Form(...),
    gender: str = Form(...),

    self_awareness: str = Form(...),
    empathy: str = Form(...),
    conflict_resolution: str = Form(...),
    resilience: str = Form(...),
    motivation: str = Form(...)

):

    responses = [

        {
            "category": "self_awareness",
            "answer": self_awareness
        },

        {
            "category": "empathy",
            "answer": empathy
        },

        {
            "category": "conflict_resolution",
            "answer": conflict_resolution
        },

        {
            "category": "resilience",
            "answer": resilience
        },

        {
            "category": "motivation",
            "answer": motivation
        }

    ]

    # Validation
    for item in responses:

        if not validate(item["answer"]):

            return HTMLResponse("""

            <h1>Invalid Response</h1>

            <p>
            Please write meaningful answers
            with at least 15 words.
            </p>

            """)

    # AI Analysis
    scores = calculate_scores(
        responses,
        gender,
        age
    )

    # Save Chart
    chart_file = save_chart(name, scores)

    return templates.TemplateResponse(

        "result.html",

        {

            "request": request,
            "name": name,
            "scores": scores,
            "chart_file": chart_file

        }

    )



#  uvicorn app:app --reload
#  http://127.0.0.1:8000