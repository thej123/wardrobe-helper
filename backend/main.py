from dotenv import load_dotenv
import os
from pathlib import Path

# Load environment variables FIRST, before any other imports that depend on them
# Get the directory where this file is located
env_path = Path(__file__).parent / '.env'
load_dotenv(dotenv_path=env_path)

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import auth, items, outfits, ai

app = FastAPI(
    title="Wardrobe Helper API",
    description="Backend API for Wardrobe Helper mobile app",
    version="1.0.0"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:8081",
        "exp://localhost:8081",
        "exp://192.168.*.*:8081",
    ] + (os.getenv("ALLOWED_ORIGINS", "").split(",") if os.getenv("ALLOWED_ORIGINS") else []),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(items.router, prefix="/api/items", tags=["items"])
app.include_router(outfits.router, prefix="/api/outfits", tags=["outfits"])
app.include_router(ai.router, prefix="/api/ai", tags=["ai"])


@app.get("/")
async def root():
    return {"message": "Wardrobe Helper API", "version": "1.0.0"}


@app.get("/health")
async def health():
    return {"status": "healthy"}

