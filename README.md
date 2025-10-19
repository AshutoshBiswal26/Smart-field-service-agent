# Smart Field-Service Agent for Industrial Equipment

## Overview
A multi-agent AI system powered by AWS Bedrock and Strands Framework that helps technicians diagnose and fix industrial equipment issues using multimodal data (images, text, sensor logs).

## Architecture

### Agents
- **Supervisor Agent**: Routes tasks to specialized sub-agents
- **Diagnosis Agent**: Analyzes machine images and sensor logs to identify faults
- **Instruction Agent**: Generates step-by-step repair instructions from manuals
- **Inventory Agent**: Suggests required parts and tools from catalog
- **Summary Agent**: Combines all outputs into a unified response

### Tech Stack
- Backend: Python + FastAPI
- Framework: AWS Strands (multi-agent orchestration)
- LLM: Amazon Bedrock (Claude/Titan models)
- Frontend: React + Tailwind CSS
- Storage: Local mock data (simulates S3)

## Project Structure
```
.
├── agents/
│   ├── supervisor_agent.py
│   ├── diagnosis_agent.py
│   ├── instruction_agent.py
│   ├── inventory_agent.py
│   └── summary_agent.py
├── data/
│   ├── sample_manual.txt
│   ├── sample_sensor_log.txt
│   └── parts_catalog.json
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   └── index.css
│   ├── package.json
│   └── index.html
├── app.py
├── requirements.txt
├── Dockerfile
└── README.md
```

## Installation

### Backend Setup
```bash
# Install Python dependencies
pip install -r requirements.txt

# Set AWS credentials (for Bedrock access)
export AWS_ACCESS_KEY_ID=your_key
export AWS_SECRET_ACCESS_KEY=your_secret
export AWS_DEFAULT_REGION=us-east-1
```

### Frontend Setup (Optional)
```bash
cd frontend
npm install
npm run dev
```

## Running the Application

### Start Backend Server
```bash
python app.py
```
Server runs on `http://localhost:8000`

### API Endpoints
- `POST /analyze` - Analyze equipment issue
  - Body: `{ "image_path": "path/to/image.jpg", "sensor_log": "log data" }`
  - Returns: Diagnosis, repair steps, and parts list
- `GET /status` - Check system status
- `GET /` - API documentation (Swagger UI)

### Start Frontend (Optional)
```bash
cd frontend
npm run dev
```
Dashboard runs on `http://localhost:5173`

## How It Works

1. **Input**: Technician uploads machine image and sensor log
2. **Supervisor Agent**: Routes request to specialized agents
3. **Diagnosis Agent**: Analyzes image + sensor data via Bedrock Vision API
4. **Instruction Agent**: Retrieves relevant manual and generates repair steps
5. **Inventory Agent**: Matches required parts from catalog
6. **Summary Agent**: Combines all outputs into actionable report
7. **Output**: Dashboard displays diagnosis, steps, and parts list

## Strands + Bedrock Integration

The system uses:
- **Strands Framework**: For agent orchestration, task routing, and workflow management
- **Amazon Bedrock**: For multimodal AI capabilities (Claude 3 for vision + text analysis)
- **Mock Mode**: Demo runs with simulated Bedrock calls (set `USE_MOCK=True` in app.py)

## Demo Mode

By default, the app runs in mock mode (no AWS credentials needed). To use real Bedrock:
1. Set `USE_MOCK=False` in `app.py`
2. Configure AWS credentials
3. Ensure Bedrock model access is enabled in your AWS account

## Docker Deployment (Bonus)

```bash
# Build image
docker build -t field-service-agent .

# Run container
docker run -p 8000:8000 field-service-agent
```

## Future Enhancements
- Real-time sensor data streaming
- Integration with actual S3 buckets
- Multi-language support
- Mobile app for field technicians
- Historical repair analytics

## License
MIT License - Built for AWS AI Agent Global Hackathon
