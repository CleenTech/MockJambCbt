from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from discipline import router as disciplines_router
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os
import psycopg
from psycopg.rows import dict_row

#init fastAPI
app=FastAPI()
@app.get("/api/questions/{subject}")
def get_questions(subject: str):
    allowed = {"chemistry"}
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