import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Response interceptor for error handling
api.interceptors.response.use(
  (response) => response.data,
  (error) => {
    const message = error.response?.data?.detail || 'An error occurred';
    return Promise.reject(new Error(message));
  }
);

export const apiService = {
  // Generate QC Procedures
  generateQCProcedures: (productDetails) =>
    api.post('/generate', productDetails),

  // Get All Projects
  getAllProjects: (skip = 0, limit = 50) =>
    api.get('/projects', { params: { skip, limit } }),

  // Get Single Project
  getProject: (projectId) =>
    api.get(`/project/${projectId}`),

  // Update Project
  updateProject: (projectId, updates) =>
    api.put(`/project/${projectId}`, updates),

  // Delete Project
  deleteProject: (projectId) =>
    api.delete(`/project/${projectId}`),

  // Export PDF
  exportPDF: (projectId) =>
    api.get(`/project/${projectId}/export/pdf`, { responseType: 'blob' }),

  // Export DOCX
  exportDOCX: (projectId) =>
    api.get(`/project/${projectId}/export/docx`, { responseType: 'blob' }),

  // Search Projects
  searchProjects: (query, skip = 0, limit = 20) =>
    api.get('/search', { params: { q: query, skip, limit } }),

  // Health Check
  healthCheck: () =>
    api.get('/health'),
};

export default api;
