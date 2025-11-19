#!/usr/bin/env python3
"""
FastAPI Hello World Application
A simple API for learning DevOps practices
"""
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Dict, Optional
import os
import socket
from datetime import datetime

# Create FastAPI app
app = FastAPI(
    title="Hello DevOps API",
    description="A simple FastAPI application for learning Docker, Kubernetes, and CI/CD",
    version="1.0.0"
)


# Models
class HealthResponse(BaseModel):
    status: str
    timestamp: str
    hostname: str
    version: str


class HelloResponse(BaseModel):
    message: str
    timestamp: str
    hostname: str


class EchoRequest(BaseModel):
    message: str


# Get environment variables
ENV = os.getenv("ENVIRONMENT", "development")
VERSION = os.getenv("VERSION", "1.0.0")


# Root endpoint
@app.get("/", response_model=HelloResponse)
async def read_root():
    """Root endpoint - Hello World"""
    return HelloResponse(
        message="Hello, DevOps World! 🚀",
        timestamp=datetime.utcnow().isoformat(),
        hostname=socket.gethostname()
    )


# Hello with name
@app.get("/hello/{name}", response_model=HelloResponse)
async def hello_name(name: str):
    """Personalized hello message"""
    return HelloResponse(
        message=f"Hello, {name}! Welcome to DevOps learning! 🎉",
        timestamp=datetime.utcnow().isoformat(),
        hostname=socket.gethostname()
    )


# Echo endpoint
@app.post("/echo", response_model=Dict[str, str])
async def echo(request: EchoRequest):
    """Echo back the message"""
    return {
        "echo": request.message,
        "timestamp": datetime.utcnow().isoformat(),
        "hostname": socket.gethostname()
    }


# Health check endpoint (for Kubernetes)
@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint for Kubernetes probes"""
    return HealthResponse(
        status="healthy",
        timestamp=datetime.utcnow().isoformat(),
        hostname=socket.gethostname(),
        version=VERSION
    )


# Readiness check (for Kubernetes)
@app.get("/ready")
async def readiness_check():
    """Readiness check endpoint"""
    return {
        "status": "ready",
        "timestamp": datetime.utcnow().isoformat()
    }


# Liveness check (for Kubernetes)
@app.get("/live")
async def liveness_check():
    """Liveness check endpoint"""
    return {
        "status": "alive",
        "timestamp": datetime.utcnow().isoformat()
    }


# Info endpoint
@app.get("/info")
async def app_info():
    """Application information"""
    return {
        "app": "FastAPI Hello World",
        "version": VERSION,
        "environment": ENV,
        "hostname": socket.gethostname(),
        "python_version": os.sys.version.split()[0],
        "timestamp": datetime.utcnow().isoformat()
    }


# Error demonstration endpoint
@app.get("/error")
async def trigger_error():
    """Endpoint to demonstrate error handling"""
    raise HTTPException(
        status_code=500,
        detail="This is a simulated error for testing purposes"
    )


# Metrics endpoint (simple)
@app.get("/metrics")
async def metrics():
    """Simple metrics endpoint"""
    return {
        "requests_total": "N/A (not implemented)",
        "uptime": "N/A (not implemented)",
        "memory_usage": "N/A (not implemented)"
    }


# Custom exception handler
@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": exc.detail,
            "timestamp": datetime.utcnow().isoformat(),
            "path": str(request.url)
        }
    )


# Startup event
@app.on_event("startup")
async def startup_event():
    print("=" * 60)
    print("🚀 FastAPI Hello World API Starting...")
    print(f"   Version: {VERSION}")
    print(f"   Environment: {ENV}")
    print(f"   Hostname: {socket.gethostname()}")
    print("=" * 60)


# Shutdown event
@app.on_event("shutdown")
async def shutdown_event():
    print("=" * 60)
    print("👋 FastAPI Hello World API Shutting Down...")
    print("=" * 60)


# Run with uvicorn if executed directly
if __name__ == "__main__":
    import uvicorn
    
    print("\n" + "=" * 60)
    print("🚀 Starting FastAPI Hello World API")
    print("=" * 60)
    print("📍 API: http://localhost:8000")
    print("📚 Docs: http://localhost:8000/docs")
    print("📖 ReDoc: http://localhost:8000/redoc")
    print("=" * 60 + "\n")
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,  # Auto-reload on code changes
        log_level="info"
    )
