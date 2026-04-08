import React from 'react';
import { Eye, Trash2, FileText, Clock } from 'lucide-react';
import { Button, Card, LoadingSpinner, ErrorAlert } from './common';
import { formatDate, truncateText } from '../utils/fileHelpers';
import { useProjects } from '../hooks/useApi';

export const ProjectCard = ({ project, onView, onDelete, loading }) => {
  const handleDelete = async () => {
    if (window.confirm(`Are you sure you want to delete "${project.product_name}"?`)) {
      await onDelete(project._id);
    }
  };

  return (
    <Card className="hover:shadow-xl transition-shadow">
      <div className="mb-4">
        <h3 className="text-xl font-bold text-gray-800 mb-2">{project.product_name}</h3>
        <div className="flex gap-2 mb-3">
          <span className="badge-primary">{project.category}</span>
          <span className={`badge-${project.risk_level === 'critical' ? 'danger' : project.risk_level === 'high' ? 'warning' : 'success'}`}>
            {project.risk_level.toUpperCase()}
          </span>
        </div>
        <p className="text-gray-600 text-sm mb-3">
          {truncateText(project.specifications, 100)}
        </p>
        <div className="flex items-center gaps-1 text-gray-500 text-sm">
          <Clock className="w-4 h-4 mr-1" />
          {formatDate(project.created_at)}
        </div>
      </div>

      <div className="flex gap-2">
        <Button
          variant="primary"
          size="sm"
          onClick={() => onView(project._id)}
          className="flex-1"
        >
          <Eye className="w-4 h-4" />
          View
        </Button>
        <Button
          variant="danger"
          size="sm"
          onClick={handleDelete}
          loading={loading}
        >
          <Trash2 className="w-4 h-4" />
        </Button>
      </div>
    </Card>
  );
};

export const ProjectList = ({ onView }) => {
  const { projects, loading, error, getAll, deleteProject } = useProjects();
  const [deleting, setDeleting] = React.useState(false);

  React.useEffect(() => {
    getAll();
  }, []);

  const handleDelete = async (projectId) => {
    setDeleting(true);
    try {
      await deleteProject(projectId);
    } finally {
      setDeleting(false);
    }
  };

  if (loading) {
    return <LoadingSpinner message="Loading projects..." />;
  }

  return (
    <div className="space-y-6">
      <div>
        <h2 className="text-3xl font-bold text-gray-800 mb-2">Your Projects</h2>
        <p className="text-gray-600">
          {projects.length} project{projects.length !== 1 ? 's' : ''} found
        </p>
      </div>

      {error && <ErrorAlert message={error} />}

      {projects.length === 0 ? (
        <Card className="text-center py-12">
          <FileText className="w-12 h-12 text-gray-400 mx-auto mb-4" />
          <p className="text-gray-600 mb-4">No projects yet. Create one to get started!</p>
          <Button variant="primary" onClick={() => onView('new')}>
            Create New Project
          </Button>
        </Card>
      ) : (
        <div className="grid-responsive">
          {projects.map((project) => (
            <ProjectCard
              key={project._id}
              project={project}
              onView={onView}
              onDelete={handleDelete}
              loading={deleting}
            />
          ))}
        </div>
      )}
    </div>
  );
};

export default ProjectList;
