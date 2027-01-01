from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from discipline import router as disciplines_router
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os
from dotenv import load_dotenv
load_dotenv()
import psycopg
from psycopg.rows import dict_row
from pathlib import Path
import os
from dotenv import load_dotenv

from fastapi import HTTPException, Query
from psycopg.rows import dict_row

app=FastAPI()
#ISCIPLINES
DISCIPLINES = {
      "mbbs": ["english", "physics", "chemistry", "biology"],
      "nursing": ["english", "physics", "chemistry", "biology"],
    "health": ["english", "physics", "chemistry", "biology"],
      "civil": ["english", "mathematics", "physics", "chemistry"],
    "engineering": ["english", "mathematics", "physics", "chemistry"],
      "sciences": ["english", "mathematics", "physics", "chemistry"],
      "law": ["english", "literature", "government", "crs"],
      "arts": ["english", "literature", "government", "history"],
      "social_sciences": ["english", "mathematics", "economics", "government"],
      "management": ["english", "mathematics", "economics", "commerce"],
      "agriculture": ["english", "chemistry", "biology", "agriculture"],
                 }
ALLOWED_SUBJECTS = {s for subjects in DISCIPLINES.values() for s in subjects}








BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env", override=True)
  # override=True avoids stale shell exports

DATABASE_URL = os.environ["DATABASE_URL"]



#init fastAPI
#app=FastAPI()
@app.get("/api/questions/{subject}")
def get_questions(subject: str):
    subject=subject.strip().lower()
    allowed = ALLOWED_SUBJECTS
    if subject not in allowed:
        return {"error": "unknown subject"}
    with psycopg.connect(os.environ["DATABASE_URL"], row_factory=dict_row) as conn:
        rows = conn.execute(f"SELECT id, questions, a, b, c, d FROM {subject} ORDER BY id").fetchall()
    return rows

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")
app.include_router(disciplines_router)

#home page
@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(request=request, name="index.html")

#sections display
@app.get("/sections/{name}")
def get_section(name: str):
    allowed = {"login.html", "distinctions.html"}
    if name not in allowed:
         return {"error": "not found"}
    return FileResponse(f"templates/sections/{name}")

#exam page init
@app.get("/exam")
def exam():
    return FileResponse("templates/exam.html")
#submit and score
@app.post("/api/submit/{subject}")
async def submit(subject: str, request: Request):
    subject=subject.strip().lower()
    allowed = ALLOWED_SUBJECTS
    if subject not in allowed:
        return {"error": "unknown subject"}
    data = await request.json()
    answers = data.get("answers", {})
    with psycopg.connect(os.environ["DATABASE_URL"], row_factory=dict_row) as conn:
        rows = conn.execute(f"SELECT id, answer FROM {subject} ORDER BY id").fetchall()
    score = 0
    details = []
    for row in rows:
        chosen = str(answers.get(str(row["id"]), "")).upper()
        correct = row["answer"].strip().upper()
        is_correct = chosen == correct
        if is_correct:
            score += 1
        details.append({"id": row["id"], "chosen": chosen, "correct": correct, "is_correct": is_correct})
    return {"score": score, "total": len(rows), "details": details}

#result page
@app.get("/result")
def result():
    return FileResponse("templates/result.html")
