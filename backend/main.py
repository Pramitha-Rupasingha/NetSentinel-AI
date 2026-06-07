from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.api.routes import router

app = FastAPI(
    title="NetSentinel AI",
    description="AI-powered Enterprise Network Security Monitoring Platform",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api/v1")

@app.get("/")
def root():
    return {"message": "NetSentinel AI is running", "status": "online"}

@app.get("/health")
def health():
    return {"status": "healthy", "version": "1.0.0"}
