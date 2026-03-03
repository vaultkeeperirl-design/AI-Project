from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
import os

app = FastAPI(title="Project Ouroboros API")

# Allow CORS for local dev (Vite on 5173) and Tauri webviews
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "tauri://localhost"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class PromptRequest(BaseModel):
    prompt: str

@app.get("/health")
def health_check():
    return {"status": "ok", "message": "Ouroboros Backend is running."}

@app.post("/api/agent/run")
def run_agent(request: PromptRequest):
    # This will be wired up to the LangGraph logic later
    return {"status": "success", "result": f"Received prompt: {request.prompt}"}

if __name__ == "__main__":
    # In a sidecar environment, Tauri might provide the port via an argument or environment variable,
    # but we'll use a fixed port for now to simplify.
    uvicorn.run(app, host="127.0.0.1", port=8000)
