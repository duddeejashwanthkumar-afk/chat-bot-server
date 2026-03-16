from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel

from llm_service import generate_sop
from pdf_generator import generate_pdf

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str


class PdfRequest(BaseModel):
    sop_text: str


@app.post("/chat")
def chat(req: ChatRequest):

    response = generate_sop(req.message)

    if "sop" in req.message.lower():
        return {"type": "sop", "response": response}

    return {"type": "chat", "response": response}


@app.post("/generate-pdf")
def create_pdf(req: PdfRequest):

    filepath, filename = generate_pdf(req.sop_text)

    return FileResponse(
        path=filepath,
        filename=filename,
        media_type="application/pdf"
    )