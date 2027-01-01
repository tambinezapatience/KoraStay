from fastapi import FastAPI

app = FastAPI(
    title="Kora Stay AI Service",
    version="0.1.0",
    description="Separate AI service boundary. Agent orchestration is introduced in later phases.",
)

@app.get("/health/live", tags=["Health"])
async def liveness() -> dict[str, str]:
    return {"status": "ok", "service": "ai-service"}

@app.get("/health/ready", tags=["Health"])
async def readiness() -> dict[str, str]:
    # Provider and internal-service checks are added with their integrations.
    return {"status": "ok", "service": "ai-service"}
