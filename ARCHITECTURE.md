# Architecture & Design Documentation

## 🏗️ System Architecture

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                         User Browser                                  │
│                     (React Frontend - Vite)                           │
└────────────────────────────┬────────────────────────────────────────┘
                             │ HTTPS/HTTP
                             │
┌────────────────────────────┴────────────────────────────────────────┐
│                      API Gateway / Reverse Proxy                      │
│                  (Optional: Nginx, Cloudflare)                        │
└────────────────────────────┬────────────────────────────────────────┘
                             │
┌────────────────────────────┴────────────────────────────────────────┐
│                        Backend Server                                 │
│                      (FastAPI - Python)                              │
│  ┌──────────────────────────────────────────────────────────────┐   │
│  │ Routes                 Services              AI Integration   │   │
│  │ ├─ /api/generate       ├─ ProjectService     ├─ Gemini API   │   │
│  │ ├─ /api/projects       ├─ ExportService      └─ Prompt Eng.  │   │
│  │ ├─ /api/project/{id}   └─ Import Service                     │   │
│  │ ├─ /api/export/pdf                                           │   │
│  │ └─ /api/search                                               │   │
│  └──────────────────────────────────────────────────────────────┘   │
└────────────────────────────┬────────────────────────────────────────┘
             ┌───────────────┼───────────────┐
             │               │               │
        Database         External APIs     Logging
        (MongoDB)      (Google Gemini)   (Optional)
```

---

## 📊 Data Flow Diagram

### Generate QC Procedure Flow

```
User Form Input
      │
      ▼
┌─────────────────────────────────┐
│ Input Validation                │
│ - Required fields               │
│ - Length constraints            │
└─────────────────────────────────┘
      │
      ▼
┌─────────────────────────────────┐
│ Build Prompt                    │
│ - Format specifications         │
│ - Add context                   │
│ - Include regulations           │
└─────────────────────────────────┘
      │
      ▼
┌─────────────────────────────────┐
│ Call Gemini API                 │
│ (Send entire product context)   │
└─────────────────────────────────┘
      │
      ▼
┌─────────────────────────────────┐
│ Parse Response                  │
│ - Extract JSON                  │
│ - Validate structure            │
│ - Handle errors gracefully      │
└─────────────────────────────────┘
      │
      ▼
┌─────────────────────────────────┐
│ Store in MongoDB                │
│ - Save project document         │
│ - Save generated output         │
│ - Record timestamp              │
└─────────────────────────────────┘
      │
      ▼
Return to Frontend
(Project ID + Generated Output)
```

---

## 🗄️ Database Schema

### Projects Collection

```javascript
{
  _id: ObjectId,                    // MongoDB auto-generated ID
  product_name: String,             // e.g., "Industrial Pump"
  category: String,                 // e.g., "electronics", "pharmaceuticals"
  specifications: String,           // Detailed product specs
  manufacturing_process: String,    // Step-by-step manufacturing
  regulations: String,              // Applicable standards (ISO, FDA, etc.)
  risk_level: String,               // "low", "medium", "high", "critical"
  generated_output: {
    quality_control_procedures: [{
      step: String,
      description: String,
      tools_required: String
    }],
    inspection_checklists: [{
      item: String,
      criteria: String,
      method: String
    }],
    testing_protocols: [{
      test_name: String,
      procedure: String,
      expected_result: String
    }],
    compliance_requirements: [{
      standard: String,
      requirement: String,
      status: String
    }],
    risk_analysis: [{
      risk: String,
      impact: String,
      mitigation: String
    }]
  },
  created_at: DateTime,             // Creation timestamp
  updated_at: DateTime              // Last update timestamp
}
```

### Database Indexes

```javascript
// For optimal query performance
db.projects.createIndex({ product_name: 1 });              // Exact match
db.projects.createIndex({ category: 1 });                  // Category filter
db.projects.createIndex({ created_at: -1 });              // Sort by date
db.projects.createIndex({ 
  product_name: "text", 
  category: "text"                                         // Full-text search
});
```

---

## 🔄 API Endpoints & Data Flow

### 1. Generate QC Procedures

```
POST /api/generate

Request Body:
{
  "product_name": "string",
  "category": "string",
  "specifications": "string",
  "manufacturing_process": "string",
  "regulations": "string",
  "risk_level": "string"
}

Response:
{
  "success": true,
  "message": "QC procedures generated successfully",
  "data": {
    "project_id": "507f1f77bcf86cd799439011",
    "generated_output": {
      "quality_control_procedures": [...],
      "inspection_checklists": [...],
      ...
    }
  }
}
```

### 2. Get All Projects

```
GET /api/projects?skip=0&limit=50

Response:
{
  "success": true,
  "message": "Projects retrieved successfully",
  "data": {
    "projects": [...],
    "total": 25,
    "skip": 0,
    "limit": 50
  }
}
```

### 3. Get Project By ID

```
GET /api/project/{project_id}

Response:
{
  "success": true,
  "message": "Project retrieved successfully",
  "data": {
    "project": {
      "_id": "507f1f77bcf86cd799439011",
      "product_name": "...",
      ...
    }
  }
}
```

### 4. Update Project

```
PUT /api/project/{project_id}

Request Body:
{
  "product_name": "string (optional)",
  "generated_output": {...} (optional)
}

Response:
{
  "success": true,
  "message": "Project updated successfully",
  "data": {...}
}
```

### 5. Delete Project

```
DELETE /api/project/{project_id}

Response:
{
  "success": true,
  "message": "Project deleted successfully",
  "data": null
}
```

### 6. Export to PDF

```
GET /api/project/{project_id}/export/pdf

Response: Binary PDF file
```

### 7. Export to DOCX

```
GET /api/project/{project_id}/export/docx

Response: Binary DOCX file
```

### 8. Search Projects

```
GET /api/search?q=pump

Response:
{
  "success": true,
  "message": "Search completed successfully",
  "data": {
    "projects": [...]
  }
}
```

---

## 🤖 AI Integration Details

### Gemini API Integration

```python
# Gemini Service Architecture
GeminiService
├── __init__()
│   └── Initialize API client with key
│
├── _build_prompt()
│   ├── Format product details
│   ├── Add context about QA/compliance
│   └── Define output structure
│
└── generate_qc_procedures()
    ├── Send prompt to Gemini
    ├── Parse JSON response
    ├── Validate structure
    └── Return formatted data
```

### Prompt Engineering Strategy

```python
SYSTEM_PROMPT:
"You are a senior quality assurance engineer and regulatory expert. 
Based on the given product details, generate a complete and 
industry-standard quality control system."

STRUCTURED_OUTPUT_REQUEST:
"Return ONLY valid JSON in this exact format with these sections:
- quality_control_procedures
- inspection_checklists
- testing_protocols
- compliance_requirements
- risk_analysis"
```

### Error Handling

```
If Gemini API fails:
1. Retry with exponential backoff (3 attempts)
2. Check API key validity
3. Log error with context
4. Return user-friendly error message
5. Do not expose raw API errors
```

---

## 🎨 Frontend Architecture

### React Component Hierarchy

```
App
├── Router
│   ├── Dashboard (/)
│   │   ├── Hero Section
│   │   ├── Features Grid
│   │   ├── CTA Section
│   │   └── Stats Section
│   │
│   ├── Generate (/generate)
│   │   └── GenerateForm
│   │       ├── Input Components
│   │       └── useGenerateQC Hook
│   │
│   ├── Projects (/projects)
│   │   └── ProjectList
│   │       └── ProjectCard (array)
│   │           ├── Project Info
│   │           └── Action Buttons
│   │
│   └── Project (/project/:id)
│       └── ResultsDisplay
│           ├── Project Header
│           ├── Export Buttons
│           ├── Tab Navigation
│           └── Data Tables
│
└── Navigation (Header)
```

### State Management

```javascript
// Custom Hooks Pattern (No Redux needed)
useGenerateQC()          // Manage generation state
useProjects()            // Manage projects list
useUpdateProject()       // Update operations
useExport()              // Export operations
useApi()                 // Generic API wrapper
```

### Component Communication

```
Parent (Dashboard/Projects)
    ↓ props
    └─ Children (Form/Card/Display)
        ↑ callbacks
        └─ Event Handlers
            ↓ API calls
            └─ Server
                ↑ responses
                └─ State Update (React) → Re-render
```

---

## 🔐 Security Architecture

### Authentication (Optional)

```python
# JWT Token Flow
1. User Login → Backend generates JWT token
2. Token stored in localStorage
3. Include in API headers: Authorization: Bearer {token}
4. Backend validates token
5. Generate new token before expiration
```

### API Security

```python
# CORS Configuration
- Whitelist specific origins
- Allow credentials for same-site requests
- Restrict methods to necessary ones
- Validate all inputs server-side

# Rate Limiting (Optional)
from fastapi_slowapi import Limiter
- Limit generate endpoint to 10 requests/minute
- Limit search to 30 requests/minute

# Input Validation
- Use Pydantic for request validation
- Sanitize all user inputs
- Reject oversized payloads
```

### Database Security

```python
# MongoDB Security
- Use connection string with credentials
- IP whitelist in MongoDB Atlas
- Create specific user with limited permissions
- Never log connection strings
- Use SSL/TLS for all connections

# Secrets Management
- Store API keys in environment variables
- Never commit .env file
- Use secrets management service in production (AWS Secrets Manager, etc.)
```

---

## 🚀 Performance Optimization

### Backend

```python
# Async Operations
- Use async/await for all I/O
- Motor for async MongoDB
- Aiofiles for file operations

# Caching (Optional)
- Cache project counts
- Cache frequently accessed projects
- Redis for session storage

# Database Optimization
- Create indexes on frequently queried fields
- Pagination for large result sets
- Connection pooling
```

### Frontend

```javascript
// Code Splitting
- Lazy load routes with React.lazy()
- Separate bundle for heavy libraries

// Image Optimization
- Compress images
- Use WebP format with fallbacks

// State Management
- Keep state as local as possible
- Use useCallback to prevent re-renders

// Build Optimization
- Tree-shaking unused code
- Minification and compression
```

---

## 📈 Scalability Architecture

### Horizontal Scaling

```
Load Balancer
    ├── Backend Instance 1
    ├── Backend Instance 2
    └── Backend Instance 3
        └── Shared Database (MongoDB Atlas)
        └── Shared File Storage (Cloud Storage)
```

### Caching Layer

```
Client Browser
    ↓ (with cache headers)
CDN (Cloudflare, Fastly)
    ↓ (if cached, serve from CDN)
Backend Server
    ↓ (with response caching)
Caching Layer (Redis)
    ↓
Database (MongoDB)
```

### Asynchronous Task Processing

```python
# For long-running operations
from celery import Celery

# Generate PDF in background
@app.post("/api/project/{id}/generate-report")
async def generate_report(id):
    task = generate_report_task.delay(id)
    return {"task_id": task.id}

@app.get("/api/task/{task_id}")
def get_task_status(task_id):
    return {"status": get_task(task_id).status}
```

---

## 🔄 Deployment Topology

### Production Architecture

```
Internet
    ↓
CDN (Static Assets)
    ↓
API Gateway / Load Balancer
    ├─→ API Server 1 (Cloud Run / EC2)
    ├─→ API Server 2
    └─→ API Server 3
        └─→ MongoDB Atlas (Replica Set)
            └─→ Automatic Backups
```

---

## 📊 Monitoring & Observability

### Logging

```
Frontend        Backend        Database
    ↓              ↓               ↓
Error Tracking  Application Log  Query Log
(Sentry)        (Console/File)   (MongoDB Logs)
    └──────────────┬──────────────┘
                   ↓
            Centralized Logging
            (ELK Stack / CloudLogging)
```

### Metrics

```
- API Response Time
- Error Rate
- Database Query Time
- AI API Latency
- User Engagement
- PDF/DOCX Export Success Rate
```

---

## 🎯 Design Patterns Used

### Backend Patterns

1. **Service Layer Pattern**
   - Business logic separated from routes
   - Reusable, testable services

2. **Dependency Injection**
   - FastAPI dependencies
   - Loose coupling between components

3. **Repository Pattern**
   - ProjectService acts as repository
   - Abstraction over database

4. **Singleton Pattern**
   - GeminiService instance (single API client)
   - DatabaseService connection

### Frontend Patterns

1. **Component Composition**
   - Reusable component library (common.jsx)
   - Composition over inheritance

2. **Custom Hooks**
   - Business logic in hooks
   - Reusable across components

3. **Controlled Components**
   - React state controls form inputs
   - Two-way data binding

4. **Presentation/Container Pattern**
   - Pages = Container components
   - Components = Presentation

---

## 🔍 Testing Strategy

### Backend Testing

```python
import pytest
from fastapi.testclient import TestClient

@pytest.fixture
def client():
    return TestClient(app)

def test_generate_qc(client):
    response = client.post("/api/generate", json={...})
    assert response.status_code == 200
    assert "generated_output" in response.json()["data"]
```

### Frontend Testing

```javascript
import { render, screen } from '@testing-library/react';
import { GenerateForm } from './GenerateForm';

test('renders generate form', () => {
  render(<GenerateForm />);
  expect(screen.getByText(/Generate QC Procedures/)).toBeInTheDocument();
});
```

---

## 📚 Code Organization Principles

1. **Separation of Concerns**
   - Routes handle HTTP
   - Services handle business logic
   - Models define data structures

2. **DRY (Don't Repeat Yourself)**
   - Reusable components and utilities
   - Shared styles and configurations

3. **SOLID Principles**
   - Single Responsibility
   - Open/Closed
   - Liskov Substitution
   - Interface Segregation
   - Dependency Inversion

4. **Clean Code**
   - Meaningful names
   - Small functions
   - Comments for why, not what
   - Consistent formatting

---

**This architecture is designed for scalability, maintainability, and performance.**

Last Updated: April 2024
