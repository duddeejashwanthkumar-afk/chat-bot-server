# AI SOP Generator (FastAPI + React)

Unified repository for an AI-powered SOP/chat assistant with PDF generation.

## Project structure

- `Backend/`: FastAPI server, chat endpoint, SOP generation, PDF export.
- `Frontend/frontend/`: React app (Create React App) with chat UI and PDF download flow.
- `docker-compose.yml`: full-stack local deployment with backend + frontend.

## Features

- Chat-based user prompt interface
- Backend tagging with `type: "chat" | "sop"`
- SOP text generation and markdown support
- PDF generation endpoint (`/generate-pdf`) with blob response
- Single-click PDF download for SOP output

## Prerequisites

- Python 3.10+
- Node.js 18+ / npm 9+
- (Optional) Docker + Docker Compose

## Option 1: Run with Docker Compose

From repository root:

```bash
docker-compose up --build
```

- Frontend: http://localhost:3000
- Backend:  http://localhost:8000

## Option 2: Run backend + frontend separately

### Backend

```bash
cd Backend
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
# source venv/bin/activate
pip install -r requirements.txt
uvicorn app:app --host 0.0.0.0 --port 8000
```

### Frontend

```bash
cd Frontend/frontend
npm install
npm start
```

Open http://localhost:3000

## API contract

- POST `/chat`
  - body: `{ "message": "your question" }`
  - response: `{ "type": "chat" | "sop", "response": "..." }`
- POST `/generate-pdf`
  - body: `{ "sop_text": "..." }`
  - response: PDF stream

## Development notes

- Backend PDF output is saved to `Backend/generated/`
- CORS is enabled for all origins in backend
- Frontend uses `src/api.js` for API calls
- React chat UI logic in `src/Chat.js`

## Testing

- Frontend: `npm test` from `Frontend/frontend`
- Backend: add pytest suite as needed (not included by default)

## License

Add your license and attribution as needed.
