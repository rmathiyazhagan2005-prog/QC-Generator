import React, { useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { ArrowLeft } from 'lucide-react';
import { Button, LoadingSpinner, ErrorAlert } from '../components/common';
import ResultsDisplay from '../components/ResultsDisplay';
import { useProjects } from '../hooks/useApi';

export const Project = () => {
  const { id } = useParams();
  const navigate = useNavigate();
  const { currentProject, getById, loading, error } = useProjects();

  useEffect(() => {
    if (id) {
      getById(id);
    }
  }, [id, getById]);

  if (loading) {
    return <LoadingSpinner message="Loading project..." />;
  }

  if (error) {
    return (
      <div className="space-y-6">
        <Button
          variant="secondary"
          onClick={() => navigate('/projects')}
          className="flex items-center"
        >
          <ArrowLeft className="w-4 h-4 mr-2" />
          Back to Projects
        </Button>
        <ErrorAlert message={error} />
      </div>
    );
  }

  if (!currentProject) {
    return (
      <div className="space-y-6">
        <Button
          variant="secondary"
          onClick={() => navigate('/projects')}
          className="flex items-center"
        >
          <ArrowLeft className="w-4 h-4 mr-2" />
          Back to Projects
        </Button>
        <ErrorAlert message="Project not found" />
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <Button
        variant="secondary"
        onClick={() => navigate('/projects')}
        className="flex items-center"
      >
        <ArrowLeft className="w-4 h-4 mr-2" />
        Back to Projects
      </Button>

      <ResultsDisplay project={currentProject} />
    </div>
  );
};

export default Project;
