"""
Database service for MongoDB operations
"""
from typing import List, Dict, Any, Optional
from bson import ObjectId
from datetime import datetime
from motor.motor_asyncio import AsyncDatabase
from models.schemas import ProjectCreate, ProjectUpdate, ProjectDocument
import logging

logger = logging.getLogger(__name__)

class ProjectService:
    """Service for project database operations"""
    
    def __init__(self, db: AsyncDatabase):
        """Initialize with database instance"""
        self.db = db
        self.collection = db.projects
    
    async def create_project(self, project: ProjectCreate, generated_output: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Create a new project
        
        Args:
            project: ProjectCreate object
            generated_output: Optional AI generated output
            
        Returns:
            Created project document
        """
        try:
            project_doc = {
                "product_name": project.product_name,
                "category": project.category,
                "specifications": project.specifications,
                "manufacturing_process": project.manufacturing_process,
                "regulations": project.regulations,
                "risk_level": project.risk_level,
                "generated_output": generated_output,
                "created_at": datetime.utcnow(),
                "updated_at": None
            }
            
            result = await self.collection.insert_one(project_doc)
            project_doc["_id"] = str(result.inserted_id)
            
            logger.info(f"✓ Created project: {project.product_name}")
            return project_doc
            
        except Exception as e:
            logger.error(f"Error creating project: {e}")
            raise
    
    async def get_all_projects(self, skip: int = 0, limit: int = 50) -> List[Dict[str, Any]]:
        """
        Get all projects with pagination
        
        Args:
            skip: Number of projects to skip
            limit: Maximum projects to return
            
        Returns:
            List of projects
        """
        try:
            projects = []
            cursor = self.collection.find({}).skip(skip).limit(limit).sort("created_at", -1)
            
            async for project in cursor:
                project["_id"] = str(project["_id"])
                projects.append(project)
            
            logger.info(f"Retrieved {len(projects)} projects")
            return projects
            
        except Exception as e:
            logger.error(f"Error retrieving projects: {e}")
            raise
    
    async def get_project_by_id(self, project_id: str) -> Optional[Dict[str, Any]]:
        """
        Get project by ID
        
        Args:
            project_id: Project ID
            
        Returns:
            Project document or None
        """
        try:
            # Try to convert to ObjectId
            try:
                object_id = ObjectId(project_id)
            except:
                return None
            
            project = await self.collection.find_one({"_id": object_id})
            
            if project:
                project["_id"] = str(project["_id"])
                logger.info(f"Retrieved project: {project_id}")
            
            return project
            
        except Exception as e:
            logger.error(f"Error retrieving project {project_id}: {e}")
            raise
    
    async def update_project(self, project_id: str, update_data: ProjectUpdate) -> Optional[Dict[str, Any]]:
        """
        Update project
        
        Args:
            project_id: Project ID
            update_data: ProjectUpdate object
            
        Returns:
            Updated project document
        """
        try:
            try:
                object_id = ObjectId(project_id)
            except:
                return None
            
            update_dict = update_data.model_dump(exclude_unset=True)
            update_dict["updated_at"] = datetime.utcnow()
            
            result = await self.collection.find_one_and_update(
                {"_id": object_id},
                {"$set": update_dict},
                return_document=True
            )
            
            if result:
                result["_id"] = str(result["_id"])
                logger.info(f"✓ Updated project: {project_id}")
            
            return result
            
        except Exception as e:
            logger.error(f"Error updating project {project_id}: {e}")
            raise
    
    async def delete_project(self, project_id: str) -> bool:
        """
        Delete project
        
        Args:
            project_id: Project ID
            
        Returns:
            True if deleted, False otherwise
        """
        try:
            try:
                object_id = ObjectId(project_id)
            except:
                return False
            
            result = await self.collection.delete_one({"_id": object_id})
            
            if result.deleted_count > 0:
                logger.info(f"✓ Deleted project: {project_id}")
                return True
            
            return False
            
        except Exception as e:
            logger.error(f"Error deleting project {project_id}: {e}")
            raise
    
    async def search_projects(self, query: str, skip: int = 0, limit: int = 20) -> List[Dict[str, Any]]:
        """
        Search projects by product name or category
        
        Args:
            query: Search query
            skip: Number of projects to skip
            limit: Maximum projects to return
            
        Returns:
            List of matching projects
        """
        try:
            projects = []
            cursor = self.collection.find({
                "$or": [
                    {"product_name": {"$regex": query, "$options": "i"}},
                    {"category": {"$regex": query, "$options": "i"}}
                ]
            }).skip(skip).limit(limit)
            
            async for project in cursor:
                project["_id"] = str(project["_id"])
                projects.append(project)
            
            logger.info(f"Search returned {len(projects)} results for: {query}")
            return projects
            
        except Exception as e:
            logger.error(f"Error searching projects: {e}")
            raise
    
    async def get_projects_count(self) -> int:
        """Get total number of projects"""
        try:
            count = await self.collection.count_documents({})
            return count
        except Exception as e:
            logger.error(f"Error counting projects: {e}")
            raise
