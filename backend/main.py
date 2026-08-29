from fastapi import FastAPI

from backend.api.processes import router as process_router
from backend.api.roles import router as role_router
from backend.api.skills import router as skill_router
from backend.api.activities import router as activity_router
from backend.api.ai import router as ai_router

app = FastAPI(
    title="Workforce Intelligence API",
    description="Process × Role × Skill Intelligence Graph",
    version="1.0.0",
)


app.include_router(process_router)
app.include_router(role_router)
app.include_router(skill_router)
app.include_router(activity_router)
app.include_router(ai_router)

@app.get("/")
def root():
    return {
        "application": "Workforce Intelligence",
        "status": "running",
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }
