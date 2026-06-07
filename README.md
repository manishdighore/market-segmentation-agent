# Healthcare Market Segmentation AI Agent

Single-service FastAPI + React app for healthcare market segmentation analysis.

The React frontend is built into static assets and served by FastAPI, so the app can run on Render as one web service.

## Features

- Market and segment selection
- Healthcare segmentation matrix
- Protect / at-risk account analysis
- Chat assistant with optional OpenAI support
- Offline rule-based chat mode when no API key is configured
- Excel export for segmentation matrices

## Supported Markets

- Netherlands
- Switzerland
- United Kingdom
- Germany
- France
- Sweden
- Portugal

## Supported Segments

- Doctors & Physicians
- Hospitals
- Medical Centres & Clinics
- Nurses & Allied Health

## Local Development

Run the backend and frontend separately during development.

### Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

Backend: http://localhost:8000

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Frontend: http://localhost:5173

The Vite dev server proxies `/api` requests to `http://localhost:8000`.

## Single-Service Production Run

Build the frontend:

```bash
cd frontend
npm install
npm run build
```

Then run FastAPI from the backend:

```bash
cd ../backend
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8000
```

FastAPI will serve:

- `/api/*` backend endpoints
- `/assets/*` built frontend assets
- `/` and all non-API paths as the React app

## Docker

Build and run the single-service Docker image:

```bash
docker build -t healthcare-market-segmentation-agent .
docker run --rm -p 10000:10000 healthcare-market-segmentation-agent
```

Open http://localhost:10000.

## Render Deployment

This repo includes:

- `Dockerfile`
- `render.yaml`
- `.dockerignore`

On Render:

1. Create a new Web Service from this repository.
2. Use Docker as the environment.
3. Keep the default health check path: `/api/health`.
4. Add optional environment variables if you want AI chat:

```text
OPENAI_API_KEY=your_key_here
OPENAI_MODEL=gpt-4o
```

If no OpenAI key is set, the app still runs in offline chat mode.

## API

Useful endpoints:

- `GET /api/health`
- `GET /api/markets`
- `GET /api/segments`
- `GET /api/research/{market}/{segment}`
- `GET /api/matrix/{market}/{segment}`
- `POST /api/chat`
- `GET /api/export/{market}/{segment}`
