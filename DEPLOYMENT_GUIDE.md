# Deployment Guide - AI Quality Control Procedure Generator

Complete step-by-step guide for deploying the application to production.

## 📋 Table of Contents

1. [Prerequisites](#prerequisites)
2. [Backend Deployment](#backend-deployment)
3. [Frontend Deployment](#frontend-deployment)
4. [Database Setup](#database-setup)
5. [Environment Configuration](#environment-configuration)
6. [Monitoring & Maintenance](#monitoring--maintenance)

---

## Prerequisites

- Git account
- Google Cloud / AWS / Render account
- MongoDB Atlas account
- Google Gemini API account with API key
- Domain name (optional, for custom URL)

---

## Backend Deployment

### Option 1: Google Cloud Run (Recommended)

**Step 1: Create Google Cloud Project**
```bash
gcloud projects create qc-generator
gcloud config set project qc-generator
```

**Step 2: Enable Required APIs**
```bash
gcloud services enable run.googleapis.com
gcloud services enable container.googleapis.com
gcloud services enable artifactregistry.googleapis.com
```

**Step 3: Create Dockerfile**
```dockerfile
FROM python:3.9-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Expose port
EXPOSE 8000

# Set environment
ENV PORT=8000

# Start application
CMD ["python", "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

**Step 4: Create .dockerignore**
```
__pycache__
*.py[cod]
venv/
.env
.git
.gitignore
```

**Step 5: Build and Deploy**
```bash
# Navigate to backend directory
cd backend

# Build Docker image
gcloud builds submit --region=us-central1 --tag gcr.io/qc-generator/qc-api

# Deploy to Cloud Run
gcloud run deploy qc-generator-api \
  --image gcr.io/qc-generator/qc-api \
  --region us-central1 \
  --memory 1Gi \
  --cpu 1 \
  --allow-unauthenticated \
  --set-env-vars MONGODB_URL=<your-mongodb-url>,GEMINI_API_KEY=<your-api-key>
```

### Option 2: Render

**Step 1: Connect Repository**
- Go to [Render Dashboard](https://dashboard.render.com)
- Click "New" → "Web Service"
- Connect your GitHub repository

**Step 2: Configure Service**
- **Name**: qc-generator-api
- **Runtime**: Python 3
- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `python main.py`
- **Environment**: Production

**Step 3: Set Environment Variables**
```
MONGODB_URL=<your-mongodb-url>
GEMINI_API_KEY=<your-api-key>
DEBUG=False
```

**Step 4: Deploy**
- Click "Create Web Service"
- Render will automatically deploy on push

### Option 3: AWS EC2

**Step 1: Launch EC2 Instance**
```bash
# Using AWS CLI
aws ec2 run-instances \
  --image-ids ami-0c55b159cbfafe1f0 \
  --instance-type t2.micro \
  --key-name my-key-pair \
  --security-groups ssh-access
```

**Step 2: Connect and Setup**
```bash
ssh -i my-key.pem ec2-user@your-instance-ip

# Update system
sudo yum update -y

# Install Python and dependencies
sudo yum install python3 python3-pip -y
pip3 install --upgrade pip

# Clone repository
git clone <your-repo-url>
cd backend

# Install Python packages
pip install -r requirements.txt

# Set environment variables
export MONGODB_URL=<your-url>
export GEMINI_API_KEY=<your-key>

# Run with Gunicorn
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 main:app
```

**Step 3: Setup Systemd Service**
```bash
sudo nano /etc/systemd/system/qc-api.service

[Unit]
Description=QC Generator API
After=network.target

[Service]
User=ec2-user
WorkingDirectory=/home/ec2-user/backend
EnvironmentFile=/home/ec2-user/backend/.env
ExecStart=/usr/local/bin/gunicorn -w 4 -b 0.0.0.0:8000 main:app
Restart=always

[Install]
WantedBy=multi-user.target

# Enable and start
sudo systemctl enable qc-api
sudo systemctl start qc-api
```

---

## Frontend Deployment

### Option 1: Vercel (Easiest)

**Step 1: Login and Import Project**
```bash
npm install -g vercel
vercel login
```

**Step 2: Deploy**
```bash
cd frontend
vercel
```

**Step 3: Configure Environment**
- In Vercel Dashboard → Project Settings → Environment Variables
- Add: `VITE_API_URL=https://your-backend-url/api`

### Option 2: Firebase Hosting

**Step 1: Setup Firebase**
```bash
npm install -g firebase-tools
firebase login
firebase init hosting
```

**Step 2: Configure firebase.json**
```json
{
  "hosting": {
    "public": "dist",
    "ignore": ["firebase.json", "**/.*", "**/node_modules/**"],
    "rewrites": [
      {
        "source": "**",
        "destination": "/index.html"
      }
    ]
  }
}
```

**Step 3: Build and Deploy**
```bash
npm run build
firebase deploy
```

### Option 3: GitHub Pages

**Step 1: Create Workflow File**
```yaml
# .github/workflows/deploy.yml
name: Deploy to GitHub Pages

on:
  push:
    branches: [main]

jobs:
  build-and-deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-node@v2
        with:
          node-version: '18'
      
      - run: cd frontend && npm ci && npm run build
      
      - uses: peaceiris/actions-gh-pages@v3
        with:
          github_token: ${{ secrets.GITHUB_TOKEN }}
          publish_dir: ./frontend/dist
```

---

## Database Setup

### MongoDB Atlas

**Step 1: Create Account**
- Go to [MongoDB Atlas](https://www.mongodb.com/cloud/atlas)
- Sign up for free account

**Step 2: Create Cluster**
1. Click "Create" → "Build a Cluster"
2. Choose free tier
3. Select region (closest to your users)
4. Click "Create Cluster"

**Step 3: Setup User and Whitelist**
1. Go to "Database Access" → "Add New Database User"
2. Create username and password
3. Go to "Network Access" → "Add IP Address"
4. Add your application's IP (or 0.0.0.0 for testing)

**Step 4: Get Connection String**
1. Click "Clusters" → "Connect" → "Connect your application"
2. Copy connection string
3. Replace `<username>`, `<password>`, and `<dbname>`

**Step 5: Create Collections**
```javascript
// MongoDB Compass or Atlas UI
use qc_generator

db.createCollection("projects")

db.projects.createIndex({ product_name: 1 })
db.projects.createIndex({ category: 1 })
db.projects.createIndex({ created_at: -1 })
```

---

## Environment Configuration

### Backend Production .env

```
# Database
MONGODB_URL=mongodb+srv://user:pass@cluster.mongodb.net/qc_generator

# AI API
GEMINI_API_KEY=your_production_api_key

# Application
APP_NAME=AI Quality Control Procedure Generator
APP_VERSION=1.0.0
DEBUG=False
PORT=8000

# CORS
CORS_ORIGINS=["https://your-frontend-domain.com"]

# JWT (if implementing authentication)
SECRET_KEY=your-very-secure-secret-key-min-32-characters
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Database
DB_NAME=qc_generator
```

### Frontend Production .env.production

```
VITE_API_URL=https://your-backend-api.com/api
```

---

## Monitoring & Maintenance

### Health Checks

**Setup Backend Health Check**
```bash
# Add to your deployment configuration
curl -f http://localhost:8000/api/health || exit 1
```

**Setup Frontend Monitoring**
- Use Sentry or similar for error tracking
- Monitor API response times

### Logging

**Backend Logging Setup**
```python
# Add to main.py
import logging
from logging.handlers import RotatingFileHandler

handler = RotatingFileHandler('app.log', maxBytes=10485760, backupCount=5)
logging.getLogger().addHandler(handler)
```

**View Logs**
```bash
# Google Cloud Run
gcloud run logs read qc-generator-api --region us-central1

# Render
# View in dashboard

# AWS EC2
journalctl -u qc-api -f
```

### Automated Backups

**MongoDB Atlas Backups**
- Automatic daily backups enabled by default
- Keep 7 days of backups minimum

**Database Export**
```bash
mongodump --uri "mongodb+srv://user:pass@cluster.mongodb.net/qc_generator" \
  --out ./backup
```

### Performance Optimization

1. **Enable Caching**
```python
from fastapi_cache import FastAPICache
from fastapi_cache.backends.redis import RedisBackend
from redis import asyncio as aioredis
```

2. **Database Indexing**
```javascript
db.projects.createIndex({ created_at: -1 })
db.projects.createIndex({ product_name: "text", category: "text" })
```

3. **Frontend Optimization**
```bash
# Analyze bundle
npm run build -- --analyze

# Enable compression
gzip -9
```

### Update & Maintenance

**Backend Updates**
```bash
# Update dependencies
pip install --upgrade -r requirements.txt

# Test updates locally
python -m pytest

# Deploy
gcloud run deploy qc-generator-api ...
```

**Frontend Updates**
```bash
# Update dependencies
npm update

# Test
npm run dev

# Deploy
npm run build
vercel deploy --prod
```

---

## Troubleshooting

### Backend Issues

**CORS Errors**
- Check CORS_ORIGINS in .env
- Ensure frontend domain is whitelisted
- Check with browser console for exact error

**Database Connection Failed**
- Verify MONGODB_URL is correct
- Check IP whitelist in MongoDB Atlas
- Test connection locally first

**API Timeouts**
- Increase timeout in Cloud Run settings
- Optimize Gemini API calls
- Add caching layer (Redis)

### Frontend Issues

**API 404 Errors**
- Verify VITE_API_URL matches deployed backend
- Check backend is running and accessible
- Test with curl/Postman

**Build Failures**
- Clear node_modules: `rm -rf node_modules && npm install`
- Check Node.js version compatibility
- Review build logs for specific errors

### Database Issues

**Connection Pool Exhausted**
- Increase pool size in MongoDB Atlas
- Optimize queries
- Add connection pooling (PgBouncer for PostgreSQL)

---

## Checklist

- [ ] Backend deployed and running
- [ ] Frontend deployed and running
- [ ] Database configured and accessible
- [ ] Environment variables set correctly
- [ ] SSL/HTTPS enabled
- [ ] Custom domain configured
- [ ] Email notifications setup
- [ ] Monitoring and logging active
- [ ] Backups scheduled
- [ ] Security headers configured
- [ ] CORS properly configured
- [ ] Rate limiting implemented
- [ ] API documentation accessible
- [ ] Performance baseline established

---

**Last Updated**: April 2024
