# AI Quality Control Procedure Generator

A complete end-to-end web application that uses Google Gemini AI to automatically generate quality control procedures, inspection checklists, testing protocols, and compliance documentation for industrial products.

## 🎯 Features

- **AI-Powered Generation**: Generate comprehensive QC procedures in seconds
- **Multiple Export Formats**: Export as PDF, DOCX, or JSON
- **Risk Analysis**: Automatic identification and mitigation strategies
- **Professional Documentation**: Industry-standard formatted outputs
- **Project History**: Save and manage multiple projects
- **Responsive Design**: Works on desktop, tablet, and mobile devices

## 📋 Tech Stack

### Backend
- **Framework**: FastAPI (Python)
- **Database**: MongoDB with Motor (async)
- **AI**: Google Gemini API
- **Export**: ReportLab (PDF), python-docx (DOCX)
- **Server**: Uvicorn

### Frontend
- **Framework**: React 18
- **Build Tool**: Vite
- **Styling**: Tailwind CSS
- **HTTP Client**: Axios
- **Icons**: Lucide React
- **Routing**: React Router v6

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- Node.js 16+
- MongoDB (local or MongoDB Atlas)
- Google Gemini API key

### Backend Setup

1. **Clone and navigate to backend**
```bash
cd backend
```

2. **Create virtual environment**
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment**
```bash
cp .env.example .env
# Edit .env with your configuration:
# - MONGODB_URL: Your MongoDB connection string
# - GEMINI_API_KEY: Your Google Gemini API key
```

5. **Run the backend**
```bash
python main.py
```

The API will be available at `http://localhost:8000`

### Frontend Setup

1. **Navigate to frontend**
```bash
cd frontend
```

2. **Install dependencies**
```bash
npm install
```

3. **Configure environment (optional)**
```bash
cp .env.example .env.local
# Edit .env.local if your API is on a different port
```

4. **Run the development server**
```bash
npm run dev
```

The frontend will be available at `http://localhost:5173`

## 📚 API Endpoints

### Generate QC Procedures
```
POST /api/generate
Content-Type: application/json

{
  "product_name": "Industrial Pump",
  "category": "electronics",
  "specifications": "...",
  "manufacturing_process": "...",
  "regulations": "ISO 9001, CE Marking",
  "risk_level": "high"
}
```

### Projects Management
```
GET    /api/projects                    # Get all projects
GET    /api/project/{id}                # Get specific project
PUT    /api/project/{id}                # Update project
DELETE /api/project/{id}                # Delete project
```

### Export
```
GET /api/project/{id}/export/pdf        # Export as PDF
GET /api/project/{id}/export/docx       # Export as DOCX
```

### Search
```
GET /api/search?q=query                 # Search projects
```

## 📦 Project Structure

```
├── backend/
│   ├── main.py                 # FastAPI application entry point
│   ├── config.py               # Database configuration
│   ├── requirements.txt         # Python dependencies
│   ├── models/
│   │   └── schemas.py          # Pydantic models and MongoDB schemas
│   ├── routes/
│   │   └── projects.py         # API routes
│   ├── services/
│   │   ├── project_service.py  # Database operations
│   │   └── export_service.py   # PDF/DOCX generation
│   └── ai/
│       └── gemini_service.py   # Google Gemini integration
│
├── frontend/
│   ├── package.json            # Node.js dependencies
│   ├── vite.config.js          # Vite configuration
│   ├── tailwind.config.js       # Tailwind CSS configuration
│   ├── index.html              # HTML template
│   └── src/
│       ├── main.jsx            # React entry point
│       ├── App.jsx             # Main App component
│       ├── pages/
│       │   ├── Dashboard.jsx   # Home page
│       │   ├── Generate.jsx    # Generate procedure page
│       │   ├── Projects.jsx    # Projects list page
│       │   └── Project.jsx     # Project details page
│       ├── components/
│       │   ├── common.jsx      # Reusable UI components
│       │   ├── GenerateForm.jsx # QC generation form
│       │   ├── ResultsDisplay.jsx # Results display component
│       │   └── ProjectList.jsx # Projects list component
│       ├── services/
│       │   └── api.js          # API client
│       ├── hooks/
│       │   └── useApi.js       # Custom React hooks
│       ├── utils/
│       │   └── fileHelpers.js  # Utility functions
│       └── styles/
│           └── globals.css     # Global styles
```

## 🔧 Configuration

### Backend (.env)
```
MONGODB_URL=mongodb+srv://user:pass@cluster.mongodb.net/qc_generator
GEMINI_API_KEY=your_api_key_here
APP_NAME=AI Quality Control Procedure Generator
DEBUG=True
CORS_ORIGINS=["http://localhost:3000", "http://localhost:5173"]
SECRET_KEY=your-secret-key-min-32-chars
```

### Frontend (.env.local)
```
VITE_API_URL=http://localhost:8000/api
```

## 📊 Database Schema

### Projects Collection
```javascript
{
  _id: ObjectId,
  product_name: String,
  category: String,
  specifications: String,
  manufacturing_process: String,
  regulations: String,
  risk_level: String,
  generated_output: {
    quality_control_procedures: Array,
    inspection_checklists: Array,
    testing_protocols: Array,
    compliance_requirements: Array,
    risk_analysis: Array
  },
  created_at: DateTime,
  updated_at: DateTime
}
```

## 🧪 Testing

### Using Postman/cURL

**Generate QC Procedures:**
```bash
curl -X POST http://localhost:8000/api/generate \
  -H "Content-Type: application/json" \
  -d '{
    "product_name": "Test Product",
    "category": "electronics",
    "specifications": "Industrial control unit",
    "manufacturing_process": "PCB assembly",
    "regulations": "ISO 9001",
    "risk_level": "high"
  }'
```

## 🚢 Deployment

### Backend Deployment (Google Cloud Run / Render)

1. **Create Dockerfile**
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "main.py"]
```

2. **Deploy**
```bash
# Google Cloud Run
gcloud run deploy qc-generator-api --source . --platform managed

# Render
render deploy
```

### Frontend Deployment (Vercel / Firebase)

1. **Build**
```bash
npm run build
```

2. **Deploy**
```bash
# Vercel
vercel

# Firebase
firebase deploy --only hosting
```

### Database Deployment (MongoDB Atlas)

1. Go to [MongoDB Atlas](https://www.mongodb.com/cloud/atlas)
2. Create a free cluster
3. Get connection string
4. Update MONGODB_URL in backend .env

## 📝 API Response Format

All API responses follow this format:

```json
{
  "success": true,
  "message": "Operation successful",
  "data": {
    // Response data
  },
  "error": null
}
```

## 🔐 Security Considerations

- API keys stored in environment variables
- CORS configured for specific origins
- Input validation on all endpoints
- Error handling without exposing sensitive info
- Database operations use async/await with proper error handling

## 🐛 Troubleshooting

### MongoDB Connection Error
- Ensure MongoDB is running
- Check connection string in .env
- Verify IP whitelist in MongoDB Atlas

### Gemini API Error
- Verify API key is valid
- Check rate limits on Gemini API
- Ensure account has sufficient quota

### Frontend Won't Load
- Check if backend is running on port 8000
- Verify proxy configuration in vite.config.js
- Clear browser cache and restart dev server

## 📚 Documentation

- API Documentation: Available at `http://localhost:8000/docs`
- OpenAPI Schema: Available at `http://localhost:8000/openapi.json`

## 📄 License

MIT License - feel free to use for personal and commercial projects

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests.

## 📞 Support

For issues and questions:
1. Check the documentation
2. Review existing issues
3. Create a new issue with details

---

**Last Updated**: April 2024
