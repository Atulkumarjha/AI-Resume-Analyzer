from fastapi import FastAPI

app = FastAPI(title="Resume Analyzer API")

@app.get("/")
def root():
    return {"message": "Welcome to the Resume Analyzer API"}