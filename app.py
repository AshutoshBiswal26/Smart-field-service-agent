"""
FastAPI Backend for Smart Field-Service Agent
"""
from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn
import os
from agents.supervisor_agent import SupervisorAgent

# Configuration
USE_MOCK = True  # Set to False to use real Bedrock API
PORT = 8000

# Initialize FastAPI app
app = FastAPI(
    title="Smart Field-Service Agent API",
    description="Multi-agent system for industrial equipment diagnosis",
    version="1.0.0"
)

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize supervisor agent
supervisor = SupervisorAgent(use_mock=USE_MOCK)


@app.get("/")
async def root():
    """API root endpoint"""
    return {
        "service": "Smart Field-Service Agent",
        "status": "running",
        "mode": "mock" if USE_MOCK else "production",
        "endpoints": {
            "analyze": "POST /analyze",
            "status": "GET /status",
            "docs": "GET /docs"
        }
    }


@app.get("/status")
async def status():
    """Check system status"""
    return {
        "status": "Agent system running",
        "mode": "mock" if USE_MOCK else "production",
        "agents": [
            "SupervisorAgent",
            "DiagnosisAgent",
            "InstructionAgent",
            "InventoryAgent",
            "SummaryAgent"
        ]
    }


@app.post("/analyze")
async def analyze_equipment(
    image: UploadFile = File(None),
    sensor_log: str = Form(None)
):
    """
    Analyze equipment issue using image and sensor log
    
    Args:
        image: Machine image file (optional, uses default if not provided)
        sensor_log: Sensor log text (optional, uses default if not provided)
        
    Returns:
        Complete analysis with diagnosis, repair steps, and parts list
    """
    try:
        # Use default data if not provided
        image_path = "data/sample_image.jpg"  # Mock image path
        sensor_log_path = "data/sample_sensor_log.txt"
        
        # Save uploaded image if provided
        if image:
            os.makedirs("uploads", exist_ok=True)
            image_path = f"uploads/{image.filename}"
            with open(image_path, "wb") as f:
                f.write(await image.read())
        
        # Save sensor log if provided
        if sensor_log:
            os.makedirs("uploads", exist_ok=True)
            sensor_log_path = "uploads/sensor_log.txt"
            with open(sensor_log_path, "w") as f:
                f.write(sensor_log)
        
        # Run analysis through supervisor agent
        result = await supervisor.analyze_equipment(image_path, sensor_log_path)
        
        return JSONResponse(content=result, status_code=200)
        
    except Exception as e:
        return JSONResponse(
            content={"error": str(e), "status": "failed"},
            status_code=500
        )


if __name__ == "__main__":
    print(f"Starting Smart Field-Service Agent API...")
    print(f"Mode: {'MOCK (Demo)' if USE_MOCK else 'PRODUCTION (Bedrock)'}")
    print(f"Server: http://localhost:{PORT}")
    print(f"Docs: http://localhost:{PORT}/docs")
    
    uvicorn.run(app, host="0.0.0.0", port=PORT)
