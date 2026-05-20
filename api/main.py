import os
import logging
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from api.routes import router as api_router
from api.middleware import RequestTracingMiddleware, RateLimitingMiddleware

# Setup structured logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

app = FastAPI(
    title="Google ADK Multi-Agent System",
    description="Enterprise-grade multi-agent system powered by Neo4j and MCP.",
    version="1.0.0"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Configure specifically for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Custom Middlewares
app.add_middleware(RequestTracingMiddleware)
app.add_middleware(RateLimitingMiddleware)

# OpenTelemetry Instrumentation
FastAPIInstrumentor.instrument_app(app)

# Include Routes
app.include_router(api_router, prefix="/api/v1")

@app.get("/")
async def root():
    return {"message": "Welcome to the Google ADK Multi-Agent API"}
