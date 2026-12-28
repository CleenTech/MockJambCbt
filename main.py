from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from discipline import router as disciplines_router
from fastapi.staticfiles import StaticFiles
app=FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

app = FastAPI()
templates = Jinja2Templates(directory="templates")

app.include_router(disciplines_router)

@app.get("/")
def home(request: Request):

    return templates.TemplateResponse(request=request, name="index.html")