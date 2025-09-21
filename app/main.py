import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import solve, chat

app = FastAPI(title="Edu LLM API (Starter)", version="0.1.0")

# CORS for quick tests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(solve.router, prefix="/v1", tags=["solve"])
app.include_router(chat.router, prefix="/v1", tags=["chat"])

@app.get("/v1/health")
def health():
    return {"status":"ok"}
