import { useState, useCallback } from 'react';
import { apiService } from '../services/api';

// Hook for managing API calls
export const useApi = () => {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const executeApi = useCallback(async (apiCall) => {
    try {
      setLoading(true);
      setError(null);
      const response = await apiCall();
      return response;
    } catch (err) {
      setError(err.message);
      throw err;
    } finally {
      setLoading(false);
    }
  }, []);

  return { loading, error, executeApi };
};

// Hook for generating QC procedures
export const useGenerateQC = () => {
  const { loading, error, executeApi } = useApi();

  const generate = useCallback(async (productDetails) => {
    return executeApi(() => apiService.generateQCProcedures(productDetails));
  }, [executeApi]);

  return { generate, loading, error };
};

// Hook for managing projects
export const useProjects = () => {
  const [projects, setProjects] = useState([]);
  const [currentProject, setCurrentProject] = useState(null);
  const { loading, error, executeApi } = useApi();

  const getAll = useCallback(async (skip = 0, limit = 50) => {
    const response = await executeApi(() => apiService.getAllProjects(skip, limit));
    setProjects(response.data?.projects || []);
    return response;
  }, [executeApi]);

  const getById = useCallback(async (projectId) => {
    const response = await executeApi(() => apiService.getProject(projectId));
    setCurrentProject(response.data?.project);
    return response;
  }, [executeApi]);

  const deleteProject = useCallback(async (projectId) => {
    await executeApi(() => apiService.deleteProject(projectId));
    setProjects(projects.filter(p => p._id !== projectId));
  }, [executeApi, projects]);

  const search = useCallback(async (query) => {
    const response = await executeApi(() => apiService.searchProjects(query));
    setProjects(response.data?.projects || []);
    return response;
  }, [executeApi]);

  return {
    projects,
    currentProject,
    getAll,
    getById,
    deleteProject,
    search,
    loading,
    error,
  };
};

// Hook for modifying projects
export const useUpdateProject = () => {
  const { loading, error, executeApi } = useApi();

  const update = useCallback(async (projectId, updates) => {
    return executeApi(() => apiService.updateProject(projectId, updates));
  }, [executeApi]);

  return { update, loading, error };
};

// Hook for exporting
export const useExport = () => {
  const { loading, error, executeApi } = useApi();

  const exportPDF = useCallback(async (projectId) => {
    return executeApi(() => apiService.exportPDF(projectId));
  }, [executeApi]);

  const exportDOCX = useCallback(async (projectId) => {
    return executeApi(() => apiService.exportDOCX(projectId));
  }, [executeApi]);

  return { exportPDF, exportDOCX, loading, error };
};
