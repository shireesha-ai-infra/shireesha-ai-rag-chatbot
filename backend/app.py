from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from backend.core.prompt import SYSTEM_PROMPT
from backend.core.llm import generate_response

app = FastAPI(title="Shireesha AI Backend")

# 🔐 CORS — mandatory for GitHub Pages
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # later restrict to github.io
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    answer: str

@app.get("/")
def health_check():
    return {"status": "Shireesha AI backend running"}

@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    answer = generate_response(
        system_prompt=SYSTEM_PROMPT,
        user_message=req.message
    )
    return {"answer": answer}