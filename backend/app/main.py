from fastapi import FastAPI
from app.services.gmail.gmail_service import fetch_emails

app = FastAPI()

@app.get("/")
def home():
    return {"message": "RegSpan Backend Running"}

@app.get("/emails")
def get_emails():
    emails = fetch_emails()
    return emails