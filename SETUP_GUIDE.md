# Setup Guide - Smart Field-Service Agent

## Prerequisites

### Required
- Python 3.9 or higher
- pip (Python package manager)

### Optional (for frontend)
- Node.js 18+ and npm

## Installation Steps

### Step 1: Clone/Download Project
Ensure all project files are in your working directory.

### Step 2: Install Python Dependencies
```bash
pip install -r requirements.txt
```

This installs:
- fastapi - Web framework
- uvicorn - ASGI server
- boto3 - AWS SDK (for Bedrock)
- pillow - Image processing
- pydantic - Data validation

### Step 3: Verify Installation
```bash
python test_api.py
```

Expected output:
```
Testing Smart Field-Service Agent...
============================================================
[SupervisorAgent] Starting equipment analysis workflow...
[SupervisorAgent] Routing to DiagnosisAgent...
[SupervisorAgent] Routing to InstructionAgent...
[SupervisorAgent] Routing to InventoryAgent...
[SupervisorAgent] Routing to SummaryAgent...
[SupervisorAgent] Analysis complete!

=== DIAGNOSIS ===
Fault: Overheating due to insufficient lubrication
Severity: CRITICAL
Confidence: 0.92
...
```

### Step 4: Start Backend Server
```bash
python app.py
```

Server starts on: http://localhost:8000

### Step 5: Test API
Open browser to: http://localhost:8000/docs

Or use curl:
```bash
curl http://localhost:8000/status
```

### Step 6: Install Frontend (Optional)
```bash
cd frontend
npm install
npm run dev
```

Frontend runs on: http://localhost:5173

## Configuration

### Mock Mode (Default)
The system runs in mock mode by default - no AWS credentials needed.

### Production Mode (Real Bedrock)
1. Edit `app.py`:
```python
USE_MOCK = False  # Change from True to False
```

2. Set AWS credentials:
```bash
# Windows CMD
set AWS_ACCESS_KEY_ID=your_key
set AWS_SECRET_ACCESS_KEY=your_secret
set AWS_DEFAULT_REGION=us-east-1

# Windows PowerShell
$env:AWS_ACCESS_KEY_ID="your_key"
$env:AWS_SECRET_ACCESS_KEY="your_secret"
$env:AWS_DEFAULT_REGION="us-east-1"
```

3. Enable Bedrock model access in AWS Console:
   - Go to AWS Bedrock console
   - Request access to Claude 3 Sonnet model
   - Wait for approval (usually instant)

## Troubleshooting

### Issue: "Module not found"
**Solution**: Install requirements
```bash
pip install -r requirements.txt
```

### Issue: "Port 8000 already in use"
**Solution**: Change port in app.py
```python
PORT = 8001  # Change from 8000
```

### Issue: Frontend can't connect to backend
**Solution**: Check CORS settings in app.py and ensure backend is running

### Issue: AWS credentials error
**Solution**: Either use mock mode or verify AWS credentials are set correctly

## Testing the System

### Test 1: API Status
```bash
curl http://localhost:8000/status
```

Expected: `{"status": "Agent system running", ...}`

### Test 2: Run Analysis
```bash
curl -X POST http://localhost:8000/analyze
```

Expected: JSON with diagnosis, instructions, inventory, and summary

### Test 3: Frontend Dashboard
1. Open http://localhost:5173
2. Click "Run Demo Analysis"
3. View results in dashboard

## Docker Deployment

### Build Image
```bash
docker build -t field-service-agent .
```

### Run Container
```bash
docker run -p 8000:8000 field-service-agent
```

### With AWS Credentials
```bash
docker run -p 8000:8000 \
  -e AWS_ACCESS_KEY_ID=your_key \
  -e AWS_SECRET_ACCESS_KEY=your_secret \
  -e AWS_DEFAULT_REGION=us-east-1 \
  field-service-agent
```

## Project Structure Verification

Ensure you have these files:
```
✓ agents/supervisor_agent.py
✓ agents/diagnosis_agent.py
✓ agents/instruction_agent.py
✓ agents/inventory_agent.py
✓ agents/summary_agent.py
✓ data/sample_manual.txt
✓ data/sample_sensor_log.txt
✓ data/parts_catalog.json
✓ app.py
✓ requirements.txt
✓ test_api.py
```

## Next Steps

1. Run `python test_api.py` to verify setup
2. Start backend with `python app.py`
3. Test API at http://localhost:8000/docs
4. (Optional) Start frontend with `cd frontend && npm run dev`
5. Explore the code and customize for your use case

## Support

For issues or questions:
1. Check this guide first
2. Review PROJECT_OVERVIEW.md for architecture details
3. Check README.md for feature documentation

## Quick Commands Reference

```bash
# Install dependencies
pip install -r requirements.txt

# Test system
python test_api.py

# Start backend
python app.py

# Start frontend (in separate terminal)
cd frontend
npm install
npm run dev

# Docker build
docker build -t field-service-agent .

# Docker run
docker run -p 8000:8000 field-service-agent
```

Happy hacking! 🚀
