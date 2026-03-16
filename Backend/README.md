# Backend (FastAPI)

This backend is a FastAPI service for generating SOP-style responses and PDF exports.

## Requirements

- Python 3.10+
- venv (recommended)

## Install

```bash
cd Backend
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
# source venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
uvicorn app:app --host 0.0.0.0 --port 8000
```

## Endpoints

- `POST /chat`
  - request: `{ "message": "your question" }`
  - response: `{ "type": "chat"|"sop", "response": "..."}`
- `POST /generate-pdf`
  - request: `{ "sop_text": "your generated SOP text" }`
  - response: PDF file stream

## Notes

- CORS is enabled for all origins.
- PDF generation uses `reportlab` and saves generated file in `generated/`.
