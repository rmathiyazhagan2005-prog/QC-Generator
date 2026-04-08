"""
MongoDB Models and Pydantic schemas
"""
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime
from bson import ObjectId

# ========== Pydantic Models (Request/Response) ==========

class QCProcedure(BaseModel):
    """Quality Control Procedure"""
    step: str
    description: str
    tools_required: str

class InspectionChecklist(BaseModel):
    """Inspection Checklist Item"""
    item: str
    criteria: str
    method: str

class TestingProtocol(BaseModel):
    """Testing Protocol"""
    test_name: str
    procedure: str
    expected_result: str

class ComplianceRequirement(BaseModel):
    """Compliance Requirement"""
    standard: str
    requirement: str
    status: str

class RiskAnalysis(BaseModel):
    """Risk Analysis Item"""
    risk: str
    impact: str
    mitigation: str

class GeneratedOutput(BaseModel):
    """AI Generated Output"""
    quality_control_procedures: List[QCProcedure]
    inspection_checklists: List[InspectionChecklist]
    testing_protocols: List[TestingProtocol]
    compliance_requirements: List[ComplianceRequirement]
    risk_analysis: List[RiskAnalysis]

class ProjectBase(BaseModel):
    """Base Project Schema"""
    product_name: str
    category: str
    specifications: str
    manufacturing_process: str
    regulations: str
    risk_level: str  # Low, Medium, High, Critical

class ProjectCreate(ProjectBase):
    """Project Creation Request"""
    pass

class ProjectUpdate(BaseModel):
    """Project Update Request"""
    product_name: Optional[str] = None
    category: Optional[str] = None
    specifications: Optional[str] = None
    manufacturing_process: Optional[str] = None
    regulations: Optional[str] = None
    risk_level: Optional[str] = None
    generated_output: Optional[Dict[str, Any]] = None

class ProjectResponse(ProjectBase):
    """Project Response with ID"""
    id: str = Field(alias="_id")
    generated_output: Optional[GeneratedOutput] = None
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        populate_by_name = True

# ========== MongoDB Documents ==========

class ProjectDocument(BaseModel):
    """MongoDB Project Document"""
    _id: Optional[ObjectId] = None
    product_name: str
    category: str
    specifications: str
    manufacturing_process: str
    regulations: str
    risk_level: str
    generated_output: Optional[Dict[str, Any]] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = None

    class Config:
        arbitrary_types_allowed = True

class APIResponse(BaseModel):
    """Standard API Response"""
    success: bool
    message: str
    data: Optional[Dict[str, Any]] = None
    error: Optional[str] = None

class GenerateRequest(BaseModel):
    """Generate QC Procedures Request"""
    product_name: str
    category: str
    specifications: str
    manufacturing_process: str
    regulations: str
    risk_level: str
