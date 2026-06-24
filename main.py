from fastapi import FastAPI
from pydantic import BaseModel
import secrets

app = FastAPI()

class TextRequest(BaseModel):
    text: str

def generate():
    return secrets.token_hex(8)

@app.get("/")
def home():
    return {"message": "Token Generator API"}

@app.get("/generate")
def generate_token():
    return {"token": generate()}

@app.post("/generate-tokens")
def generate_tokens(request: TextRequest):
    words = request.text.split()

    return {
        "tokens": [
            {"word": word, "token": generate()}
            for word in words
        ]
    }
