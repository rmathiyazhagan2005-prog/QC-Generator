import React from 'react';
import { useNavigate } from 'react-router-dom';
import GenerateForm from '../components/GenerateForm';

export const Generate = () => {
  const navigate = useNavigate();

  const handleSuccess = (projectId) => {
    // Navigate to results page
    navigate(`/project/${projectId}`);
  };

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-4xl font-bold text-gray-800 mb-2">Create New Project</h1>
        <p className="text-gray-600">
          Enter your product details and let our AI generate comprehensive quality control procedures
        </p>
      </div>
      
      <GenerateForm onSuccess={handleSuccess} />
    </div>
  );
};

export default Generate;
