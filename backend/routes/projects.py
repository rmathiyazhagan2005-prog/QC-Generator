"""
API Routes for projects
"""
from fastapi import APIRouter, Depends, HTTPException, status
from typing import List, Optional
from models.schemas import (
    GenerateRequest, ProjectCreate, ProjectUpdate, ProjectResponse,
    APIResponse, GeneratedOutput
)
from services.project_service import ProjectService
from ai.gemini_service import get_gemini_service
from services.export_service import ExportService
from config import get_database
from fastapi.responses import StreamingResponse
import logging
import json

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api", tags=["projects"])

def get_project_service(db=Depends(get_database)) -> ProjectService:
    """Dependency to get project service"""
    return ProjectService(db)

@router.post("/generate", response_model=APIResponse)
async def generate_qc_procedures(
    request: GenerateRequest,
    project_service: ProjectService = Depends(get_project_service)
):
    """
    Generate QC procedures using AI
    
    Args:
        request: GenerateRequest with product details
        
    Returns:
        APIResponse with generated procedures
    """
    try:
        # Call Gemini AI
        gemini_service = get_gemini_service()
        generated_output = await gemini_service.generate_qc_procedures(request.model_dump())
        
        # Create project with generated output
        project_create = ProjectCreate(
            product_name=request.product_name,
            category=request.category,
            specifications=request.specifications,
            manufacturing_process=request.manufacturing_process,
            regulations=request.regulations,
            risk_level=request.risk_level
        )
        
        project = await project_service.create_project(project_create, generated_output)
        
        return APIResponse(
            success=True,
            message="QC procedures generated successfully",
            data={
                "project_id": str(project["_id"]),
                "generated_output": generated_output
            }
        )
        
    except ValueError as e:
        logger.error(f"Validation error: {e}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Error generating procedures: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to generate QC procedures"
        )

@router.get("/projects", response_model=APIResponse)
async def get_all_projects(
    skip: int = 0,
    limit: int = 50,
    project_service: ProjectService = Depends(get_project_service)
):
    """Get all projects with pagination"""
    try:
        projects = await project_service.get_all_projects(skip=skip, limit=limit)
        count = await project_service.get_projects_count()
        
        return APIResponse(
            success=True,
            message="Projects retrieved successfully",
            data={
                "projects": projects,
                "total": count,
                "skip": skip,
                "limit": limit
            }
        )
        
    except Exception as e:
        logger.error(f"Error retrieving projects: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retrieve projects"
        )

@router.get("/project/{project_id}", response_model=APIResponse)
async def get_project(
    project_id: str,
    project_service: ProjectService = Depends(get_project_service)
):
    """Get specific project by ID"""
    try:
        project = await project_service.get_project_by_id(project_id)
        
        if not project:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found"
            )
        
        return APIResponse(
            success=True,
            message="Project retrieved successfully",
            data={"project": project}
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error retrieving project: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retrieve project"
        )

@router.put("/project/{project_id}", response_model=APIResponse)
async def update_project(
    project_id: str,
    update_data: ProjectUpdate,
    project_service: ProjectService = Depends(get_project_service)
):
    """Update project"""
    try:
        project = await project_service.update_project(project_id, update_data)
        
        if not project:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found"
            )
        
        return APIResponse(
            success=True,
            message="Project updated successfully",
            data={"project": project}
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error updating project: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to update project"
        )

@router.delete("/project/{project_id}", response_model=APIResponse)
async def delete_project(
    project_id: str,
    project_service: ProjectService = Depends(get_project_service)
):
    """Delete project"""
    try:
        deleted = await project_service.delete_project(project_id)
        
        if not deleted:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found"
            )
        
        return APIResponse(
            success=True,
            message="Project deleted successfully",
            data=None
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error deleting project: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to delete project"
        )

@router.get("/project/{project_id}/export/pdf")
async def export_pdf(
    project_id: str,
    project_service: ProjectService = Depends(get_project_service)
):
    """Export project as PDF"""
    try:
        project = await project_service.get_project_by_id(project_id)
        
        if not project:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found"
            )
        
        pdf_buffer = ExportService.generate_pdf(project)
        
        return StreamingResponse(
            iter([pdf_buffer.getvalue()]),
            media_type="application/pdf",
            headers={"Content-Disposition": f"attachment; filename={project['product_name']}.pdf"}
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error exporting PDF: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to export PDF"
        )

@router.get("/project/{project_id}/export/docx")
async def export_docx(
    project_id: str,
    project_service: ProjectService = Depends(get_project_service)
):
    """Export project as DOCX"""
    try:
        project = await project_service.get_project_by_id(project_id)
        
        if not project:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found"
            )
        
        docx_buffer = ExportService.generate_docx(project)
        
        return StreamingResponse(
            iter([docx_buffer.getvalue()]),
            media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            headers={"Content-Disposition": f"attachment; filename={project['product_name']}.docx"}
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error exporting DOCX: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to export DOCX"
        )

@router.get("/search")
async def search_projects(
    q: str,
    skip: int = 0,
    limit: int = 20,
    project_service: ProjectService = Depends(get_project_service)
):
    """Search projects by name or category"""
    try:
        if not q or len(q) < 2:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Search query must be at least 2 characters"
            )
        
        projects = await project_service.search_projects(q, skip=skip, limit=limit)
        
        return APIResponse(
            success=True,
            message="Search completed successfully",
            data={"projects": projects}
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error searching projects: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to search projects"
        )

@router.get("/health")
async def health_check():
    """Health check endpoint"""
    return APIResponse(
        success=True,
        message="API is healthy",
        data=None
    )
