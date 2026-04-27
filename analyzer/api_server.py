"""
API Server
FastAPI web server for NRG dashboard and REST API.
Provides endpoints for chat, memory, tasks, graph visualization.
"""

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
import os
import json

# Import NRG subsystems
from main import process_user_input, initialize_nrg, get_daily_briefing
from memory_manager import load_memory, get_memory_stats, search_memory
from neural_graph import get_graph, visualize_graph_structure, get_graph_timeline
from task_planner import get_todays_plan, complete_task, grade_day
from consciousness_engine import load_identity, get_thought_history

# Create FastAPI app
app = FastAPI(
    title="NRG Conscious OS",
    description="Personal AI Operating System API",
    version="1.0.0"
)

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Define request/response models
class ChatRequest(BaseModel):
    message: str

class TaskUpdate(BaseModel):
    task_index: int
    status: str

# ─────────────────────────────────────────────────────────
# CHAT ENDPOINTS
# ─────────────────────────────────────────────────────────

@app.post("/api/chat")
async def chat(request: ChatRequest):
    """Process user message and return AI response."""
    try:
        result = process_user_input(request.message)
        return {
            "success": True,
            "response": result["response"],
            "emotion": result["emotion"],
            "inner_thought": result["inner_thought"]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ─────────────────────────────────────────────────────────
# MEMORY ENDPOINTS
# ─────────────────────────────────────────────────────────

@app.get("/api/memory")
async def get_memory():
    """Get all stored memories."""
    try:
        memory = load_memory()
        return {
            "success": True,
            "memories": memory,
            "total": len(memory)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/memory/stats")
async def get_memory_stats_endpoint():
    """Get memory statistics."""
    try:
        stats = get_memory_stats()
        return {
            "success": True,
            "stats": stats
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/memory/search")
async def search_memory_endpoint(query: str):
    """Search memories by query."""
    try:
        results = search_memory(query)
        return {
            "success": True,
            "results": results,
            "count": len(results)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ─────────────────────────────────────────────────────────
# TASK ENDPOINTS
# ─────────────────────────────────────────────────────────

@app.get("/api/tasks/today")
async def get_today_tasks():
    """Get today's task plan."""
    try:
        plan = get_todays_plan()
        return {
            "success": True,
            "tasks": plan
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/tasks/complete")
async def complete_task_endpoint(request: TaskUpdate):
    """Mark a task as complete."""
    try:
        success = complete_task(request.task_index)
        return {
            "success": success
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/tasks/grade")
async def grade_today():
    """Get today's performance grade."""
    try:
        grade = grade_day()
        return {
            "success": True,
            "grade": grade
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ─────────────────────────────────────────────────────────
# NEURAL GRAPH ENDPOINTS
# ─────────────────────────────────────────────────────────

@app.get("/api/graph")
async def get_graph_data():
    """Get neural graph data."""
    try:
        graph = get_graph()
        return {
            "success": True,
            "graph": graph
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/graph/visualization")
async def get_graph_viz():
    """Get graph in visualization format."""
    try:
        viz = visualize_graph_structure()
        return {
            "success": True,
            "visualization": viz
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/graph/timeline")
async def get_graph_timeline_endpoint(limit: int = 20):
    """Get graph event timeline."""
    try:
        timeline = get_graph_timeline(limit=limit)
        return {
            "success": True,
            "timeline": timeline
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ─────────────────────────────────────────────────────────
# CONSCIOUSNESS ENDPOINTS
# ─────────────────────────────────────────────────────────

@app.get("/api/consciousness/identity")
async def get_nrg_identity():
    """Get NRG's identity configuration."""
    try:
        identity = load_identity()
        return {
            "success": True,
            "identity": identity
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/consciousness/thoughts")
async def get_idle_thoughts(limit: int = 10):
    """Get recent idle thoughts."""
    try:
        thoughts = get_thought_history(limit=limit)
        return {
            "success": True,
            "thoughts": thoughts
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ─────────────────────────────────────────────────────────
# BRIEFING ENDPOINTS
# ─────────────────────────────────────────────────────────

@app.get("/api/briefing/daily")
async def daily_briefing():
    """Get daily briefing summary."""
    try:
        plan = get_todays_plan()
        stats = get_memory_stats()
        identity = load_identity()
        
        return {
            "success": True,
            "briefing": {
                "name": identity.get("name", "NRG"),
                "tasks": plan,
                "memory_stats": stats
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ─────────────────────────────────────────────────────────
# HEALTH CHECK
# ─────────────────────────────────────────────────────────

@app.get("/api/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "service": "NRG Conscious OS"
    }


# ─────────────────────────────────────────────────────────
# ROOT ENDPOINT
# ─────────────────────────────────────────────────────────

@app.get("/")
async def root():
    """API root with documentation."""
    return {
        "service": "NRG Conscious OS API",
        "version": "1.0.0",
        "endpoints": {
            "chat": "/api/chat (POST)",
            "memory": "/api/memory (GET)",
            "tasks": "/api/tasks/today (GET)",
            "graph": "/api/graph (GET)",
            "health": "/api/health (GET)"
        }
    }


# ─────────────────────────────────────────────────────────
# STARTUP
# ─────────────────────────────────────────────────────────

@app.on_event("startup")
async def startup():
    """Initialize NRG on server startup."""
    print("🚀 Starting NRG Conscious OS API Server...")
    initialize_nrg()
    print("✅ NRG API ready!")


if __name__ == "__main__":
    uvicorn.run(
        app,
        host="127.0.0.1",
        port=8000,
        log_level="info"
    )
