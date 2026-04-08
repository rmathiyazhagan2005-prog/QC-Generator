import React from 'react';
import { useNavigate } from 'react-router-dom';
import ProjectList from '../components/ProjectList';

export const Projects = () => {
  const navigate = useNavigate();

  const handleView = (projectId) => {
    if (projectId === 'new') {
      navigate('/generate');
    } else {
      navigate(`/project/${projectId}`);
    }
  };

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-4xl font-bold text-gray-800 mb-2">Project History</h1>
        <p className="text-gray-600">
          Manage and view all your generated quality control procedures
        </p>
      </div>
      
      <ProjectList onView={handleView} />
    </div>
  );
};

export default Projects;
