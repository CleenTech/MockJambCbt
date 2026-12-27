from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def home():
    return {"messnage": "Mock JAMB CBT is working"}