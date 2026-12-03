# Deployment & Operations Guide

## 1. Quickstart (Local Development)

### Backend Service (FastAPI)
```bash
# Install Python dependencies
pip install -e .

# Run training, calibration, and audit pipeline
python -m src.ml.models.trainer

# Start FastAPI microservice
uvicorn src.api.main:app --host 0.0.0.0 --port 8000 --reload
```
API Swagger docs will be live at `http://localhost:8000/docs`.

### Frontend Intelligence Platform (Next.js / React)
```bash
cd frontend
npm install
npm run dev
```
Web application dashboard will be live at `http://localhost:3000`.

---

## 2. Docker & Containerized Deployment

```bash
# Build and start all services via Docker Compose
docker-compose up --build -d
```
Services spun up:
- `backend`: FastAPI server on port `8000`
- `frontend`: Intelligence web application on port `3000`
- `db`: PostgreSQL 15 instance on port `5432`
