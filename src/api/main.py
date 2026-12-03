"""
FastAPI Application Entrypoint
==============================
Initializes the Student Early Warning & Intervention Intelligence API.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.api.routers import students, schools, dashboard, optimization, models, fairness

app = FastAPI(
    title="Student Early Warning & Intervention Intelligence API",
    description="Research-grade decision support platform for student dropout prevention and resource optimization.",
    version="1.0.0"
)

# CORS Configuration for local Next.js frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount Routers
app.include_router(dashboard.router, prefix="/api/v1")
app.include_router(students.router, prefix="/api/v1")
app.include_router(schools.router, prefix="/api/v1")
app.include_router(optimization.router, prefix="/api/v1")
app.include_router(models.router, prefix="/api/v1")
app.include_router(fairness.router, prefix="/api/v1")


@app.get("/")
def root():
    return {
        "system": "Student Early Warning & Intervention Intelligence System",
        "status": "OPERATIONAL",
        "version": "1.0.0",
        "docs_url": "/docs"
    }


@app.get("/health")
def health_check():
    return {
        "status": "HEALTHY",
        "api": "OK"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
