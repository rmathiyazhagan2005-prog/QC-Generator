"""
FastAPI Main Application
AI Quality Control Procedure Generator
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from config import connect_to_mongo, disconnect_from_mongo
from routes import projects
import logging
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Application lifespan
@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application startup and shutdown"""
    # Startup
    logger.info("🚀 Starting application...")
    await connect_to_mongo()
    logger.info("✓ Application started successfully")
    
    yield
    
    # Shutdown
    logger.info("🛑 Shutting down application...")
    await disconnect_from_mongo()
    logger.info("✓ Application shutdown complete")

# Create FastAPI app
app = FastAPI(
    title="AI Quality Control Procedure Generator",
    description="Generate QC procedures, checklists, and compliance documentation using AI",
    version="1.0.0",
    lifespan=lifespan
)

# CORS Configuration
cors_origins = os.getenv(
    "CORS_ORIGINS",
    '["http://localhost:3000", "http://localhost:5173"]'
)

# Parse CORS origins
try:
    import json
    cors_list = json.loads(cors_origins) if isinstance(cors_origins, str) else cors_origins
except:
    cors_list = ["http://localhost:3000", "http://localhost:5173"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(projects.router)

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "AI Quality Control Procedure Generator API",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/api/health"
    }

@app.get("/api/info")
async def api_info():
    """API information"""
    return {
        "name": "AI Quality Control Procedure Generator",
        "version": "1.0.0",
        "description": "Generate QC procedures, checklists, and compliance documentation",
        "endpoints": {
            "generate": "POST /api/generate",
            "get_projects": "GET /api/projects",
            "get_project": "GET /api/project/{id}",
            "update_project": "PUT /api/project/{id}",
            "delete_project": "DELETE /api/project/{id}",
            "export_pdf": "GET /api/project/{id}/export/pdf",
            "export_docx": "GET /api/project/{id}/export/docx",
            "search": "GET /api/search?q=query"
        }
    }

if __name__ == "__main__":
    import uvicorn
    
    port = int(os.getenv("PORT", 8000))
    debug = os.getenv("DEBUG", "True").lower() == "true"
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=port,
        reload=debug,
        log_level="info"
    )
