# 🚀 Complete Run Instructions

Step-by-step guide to get the AI Quality Control Procedure Generator up and running on your local machine.

## 📋 Prerequisites

### System Requirements
- **OS**: Windows, macOS, or Linux
- **Python**: 3.9 or higher
- **Node.js**: 16.0 or higher
- **npm**: 8.0 or higher

### Accounts & API Keys
1. **MongoDB Atlas** (Free)
   - Go to: https://www.mongodb.com/cloud/atlas
   - Create free account
   - Create a free cluster
   - Get connection string

2. **Google Gemini API** (Free)
   - Go to: https://ai.google.dev/
   - Generate API key
   - Keep it safe (you'll need it)

### Installation Check
```bash
# Check Python
python --version  # Should be 3.9+

# Check Node.js
node --version    # Should be 16.0+
npm --version     # Should be 8.0+

# Check Git
git --version
```

---

## Part 1: Backend Setup

### Step 1: Navigate to Backend Directory
```bash
cd backend
```

### Step 2: Create Python Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` prefix in your terminal.

### Step 3: Upgrade pip
```bash
pip install --upgrade pip
```

### Step 4: Install Python Dependencies
```bash
pip install -r requirements.txt
```

This will install:
- FastAPI - Web framework
- Motor - Async MongoDB driver
- Google Generative AI - Gemini API
- ReportLab - PDF generation
- python-docx - DOCX generation
- And more...

### Step 5: Configure Environment Variables

**Create .env file:**
```bash
# Copy the template
cp .env.example .env

# Edit the file (use your favorite text editor)
# Windows: notepad .env
# macOS/Linux: nano .env
```

**Edit .env file with your actual values:**
```env
# MongoDB Configuration (from MongoDB Atlas)
MONGODB_URL=mongodb+srv://yourUsername:yourPassword@cluster.mongodb.net/qc_generator

# Gemini API Key
GEMINI_API_KEY=your_actual_gemini_api_key_here

# Application Settings
APP_NAME=AI Quality Control Procedure Generator
APP_VERSION=1.0.0
DEBUG=True

# CORS (allow local frontend)
CORS_ORIGINS=["http://localhost:3000", "http://localhost:5173"]

# JWT (optional)
SECRET_KEY=your-secret-key-here-minimum-32-characters
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Database
DB_NAME=qc_generator
```

### Step 6: Test Backend Setup
```bash
# Check if FastAPI works
python -c "import fastapi; print(fastapi.__version__)"

# Check if Motor works
python -c "import motor; print('Motor OK')"

# Check if Google AI works
python -c "import google.generativeai; print('Gemini OK')"
```

### Step 7: Run Backend Server
```bash
python main.py
```

**Expected output:**
```
✓ Connected to MongoDB
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete
```

### Step 8: Test Backend API

**In a new terminal:**
```bash
# Test health check
curl http://localhost:8000/api/health

# Test API info
curl http://localhost:8000/api/info

# View API documentation
# Open browser: http://localhost:8000/docs
```

**Expected response:**
```json
{
  "success": true,
  "message": "API is healthy",
  "data": null
}
```

✅ **Backend is running!**

---

## Part 2: Frontend Setup

### Step 1: Open New Terminal Window
Keep the backend running! Open a fresh terminal window.

### Step 2: Navigate to Frontend Directory
```bash
cd frontend
```

### Step 3: Install Node Dependencies
```bash
npm install
```

This will install:
- React - UI framework
- Vite - Build tool
- Tailwind CSS - Styling
- Axios - HTTP client
- React Router - Navigation
- And more...

**This may take 2-3 minutes.**

### Step 4: Create Environment File
```bash
# Copy template
cp .env.example .env.local
```

**Edit .env.local (usually not needed for local development):**
```env
VITE_API_URL=http://localhost:8000/api
```

### Step 5: Start Frontend Development Server
```bash
npm run dev
```

**Expected output:**
```
  VITE v5.0.8  ready in 234 ms

  ➜  Local:   http://localhost:5173/
  ➜  press h to show help
```

### Step 6: Open in Browser
```
http://localhost:5173
```

You should see the **AI Quality Control Procedure Generator** homepage!

---

## Part 3: Test the Application

### Test 1: Generate QC Procedures

1. **On homepage**, click **"Generate QC Procedure"**

2. **Fill in the form** with sample data:
   - **Product Name**: Industrial Pump
   - **Category**: Electronics
   - **Specifications**: Heavy-duty industrial centrifugal pump, 5000 RPM, stainless steel
   - **Manufacturing Process**: Precision machining, assembly, pressure testing
   - **Regulations**: ISO 9001, CE Marking
   - **Risk Level**: High

3. **Click "Generate QC Procedures"**

4. **Wait 10-30 seconds** for AI to generate (first call may be slower)

5. **See results** with tabs for:
   - Procedures
   - Checklists
   - Testing
   - Compliance
   - Risk Analysis

### Test 2: Export Generated Procedures

1. **In results page**, click export buttons:
   - **Export as PDF** - Downloads professional PDF
   - **Export as DOCX** - Downloads Word document
   - **Export as JSON** - Downloads raw data

### Test 3: View Project History

1. **Click "Projects"** in navigation
2. **See all generated projects**
3. **Click any project** to view details again
4. **Delete a project** using the delete button

### Test 4: Search Projects

1. **Go to Projects page**
2. **Search** for a product name you created
3. **Results should filter dynamically**

---

## 🧪 Complete Workflow Example

### Scenario: Quality Control for a Medical Device

**Step 1: Generate**
```
Form Data:
- Product: Digital Blood Pressure Monitor
- Category: Medical Devices
- Specs: Automatic arm cuff, Bluetooth enabled
- Process: Electronic assembly, calibration, sterility testing
- Regulations: FDA 21 CFR, ISO 80601-2-61, CE
- Risk: Critical
```

**Step 2: Review Results**
- Check procedures for testing protocol
- Review compliance requirements
- Analyze risks and mitigations

**Step 3: Export**
- Export as PDF for stakeholders
- Export as DOCX for editing
- Share with team

**Step 4: Archive**
- Project saved in database
- Access anytime from Projects page

---

## 🛠️ Troubleshooting

### Backend Won't Start

**Error: `ModuleNotFoundError: No module named 'fastapi'`**
```bash
# Solution: Activate venv first
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate

# Then reinstall
pip install -r requirements.txt
```

**Error: `MongoDB connection failed`**
```bash
# Check 1: MongoDB Atlas IP whitelist
# Go to MongoDB Atlas → Network Access
# Add your IP or 0.0.0.0 (for testing)

# Check 2: Verify connection string
# Format: mongodb+srv://user:password@cluster.mongodb.net/dbname
# Should have no special characters in password (URL encode if needed)

# Test connection:
python
>>> from config import connect_to_mongo
>>> import asyncio
>>> asyncio.run(connect_to_mongo())
```

**Error: `GEMINI_API_KEY not found`**
```bash
# Check .env file exists
ls -la .env  # macOS/Linux
dir .env    # Windows

# Verify it contains the key
cat .env    # macOS/Linux
type .env   # Windows

# Restart backend after adding key
```

### Frontend Won't Load

**Error: `Cannot GET /`**
```bash
# Check 1: Frontend is running
# http://localhost:5173 should show dev server

# Check 2: Clear cache and restart
Ctrl+C (stop dev server)
npm install  (reinstall dependencies)
npm run dev  (restart)
```

**Error: `API 404 errors in browser console`**
```bash
# Check 1: Backend is running (http://localhost:8000/api/health)
# Check 2: Check vite.config.js proxy settings
# Check 3: Check frontend .env.local VITE_API_URL

# In browser console, test:
fetch('http://localhost:8000/api/health').then(r => r.json()).then(console.log)
```

**Error: `Cannot find module 'react'`**
```bash
# Solution: Reinstall dependencies
rm -rf node_modules
rm package-lock.json
npm install
npm run dev
```

### Database Issues

**MongoDB Atlas Password Issues**
- Special characters need URL encoding
- @ becomes %40
- # becomes %23
- Use connection string builder in Atlas

**No Internet?** Use Local MongoDB
```bash
# Install MongoDB community edition
# For testing without Atlas

# Then use: mongodb://localhost:27017
```

### Port Already in Use

**Port 8000 in use (backend)**
```bash
# Windows
netstat -ano | findstr :8000
# Kill process: taskkill /PID <PID> /F

# macOS/Linux
lsof -i :8000
# Kill: kill -9 <PID>
```

**Port 5173 in use (frontend)**
```bash
npm run dev -- --port 5174  # Use different port
```

---

## 📚 Next Steps

### Understand the Code
1. Read [Backend README](./backend/README.md)
2. Review API routes in `backend/routes/projects.py`
3. Explore React components in `frontend/src/components/`

### Customize
1. **Change styling**: `frontend/src/styles/globals.css` and `tailwind.config.js`
2. **Modify AI prompts**: `backend/ai/gemini_service.py`
3. **Add new features**: Follow existing pattern

### Deploy to Production
See [DEPLOYMENT_GUIDE.md](./DEPLOYMENT_GUIDE.md) for:
- Google Cloud Run
- Render
- AWS
- Vercel
- Firebase

---

## 📞 Help & Support

### Need Help?
1. **Check error messages** - They're usually helpful!
2. **Check terminal warnings** - Pay attention!
3. **Restart everything** - Often solves issues
4. **Clear caches**:
   ```bash
   # Python
   rm -rf __pycache__
   
   # Node
   rm -rf node_modules
   npm cache clean --force
   ```

### Important Commands Reference

```bash
# Backend
cd backend
python -m venv venv           # Create environment
venv\Scripts\activate         # Activate (Windows)
source venv/bin/activate      # Activate (Mac/Linux)
pip install -r requirements.txt # Install dependencies
python main.py                # Run server

# Frontend
cd frontend
npm install                   # Install dependencies
npm run dev                   # Start dev server
npm run build                 # Build for production

# Common
git status
git add .
git commit -m "message"
git push
```

---

## ✅ Verification Checklist

- [ ] Python 3.9+ installed
- [ ] Node.js 16+ installed
- [ ] MongoDB Atlas account created
- [ ] Gemini API key obtained
- [ ] Backend virtual environment created
- [ ] Backend dependencies installed
- [ ] .env file configured with keys
- [ ] Backend running on port 8000
- [ ] API health check working
- [ ] Frontend dependencies installed
- [ ] Frontend running on port 5173
- [ ] Homepage loads in browser
- [ ] Can generate QC procedures
- [ ] Can export PDFs/DOCX

---

**You're all set! Happy generating! 🚀**

Last Updated: April 2024
