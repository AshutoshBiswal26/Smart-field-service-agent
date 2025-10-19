# API Documentation - Smart Field-Service Agent

## Base URL
```
http://localhost:8000
```

## Authentication
Currently no authentication required (demo mode).
For production, implement API keys or OAuth2.

## Endpoints

### 1. Root Endpoint
Get API information and available endpoints.

**Request**
```http
GET /
```

**Response**
```json
{
  "service": "Smart Field-Service Agent",
  "status": "running",
  "mode": "mock",
  "endpoints": {
    "analyze": "POST /analyze",
    "status": "GET /status",
    "docs": "GET /docs"
  }
}
```

---

### 2. System Status
Check if the agent system is running.

**Request**
```http
GET /status
```

**Response**
```json
{
  "status": "Agent system running",
  "mode": "mock",
  "agents": [
    "SupervisorAgent",
    "DiagnosisAgent",
    "InstructionAgent",
    "InventoryAgent",
    "SummaryAgent"
  ]
}
```

---

### 3. Analyze Equipment
Main endpoint for equipment analysis.

**Request**
```http
POST /analyze
Content-Type: multipart/form-data

image: [file] (optional)
sensor_log: [text] (optional)
```

**cURL Example**
```bash
# Using default data
curl -X POST http://localhost:8000/analyze

# With custom sensor log
curl -X POST http://localhost:8000/analyze \
  -F "sensor_log=TEMPERATURE: 95°C [CRITICAL]"

# With image upload
curl -X POST http://localhost:8000/analyze \
  -F "image=@machine_photo.jpg"
```

**Response**
```json
{
  "supervisor": "SupervisorAgent",
  "workflow_status": "completed",
  "diagnosis": {
    "agent": "DiagnosisAgent",
    "primary_fault": "Overheating due to insufficient lubrication",
    "confidence_score": 0.92,
    "severity": "CRITICAL",
    "findings": [
      {
        "issue": "Temperature exceeding safe limits",
        "evidence": "Sensor readings show 99°C (safe limit: 85°C)",
        "criticality": "HIGH"
      }
    ],
    "probable_causes": [
      "Insufficient bearing lubrication causing friction and heat",
      "Potential bearing wear due to extended operation"
    ],
    "immediate_action": "Shutdown equipment immediately",
    "estimated_downtime": "2-4 hours"
  },
  "instructions": {
    "agent": "InstructionAgent",
    "repair_procedure": "Overheating and Lubrication System Repair",
    "estimated_time": "2-3 hours",
    "difficulty": "Intermediate",
    "safety_warnings": [
      "Ensure equipment is completely shut down",
      "Allow pump to cool for minimum 30 minutes"
    ],
    "steps": [
      {
        "step_number": 1,
        "action": "Shutdown and Lockout",
        "details": "Shut down pump system and apply lockout/tagout",
        "duration_minutes": 30,
        "safety_critical": true
      }
    ],
    "verification_checklist": [
      "Temperature reading below 85°C",
      "Oil level between min and max lines"
    ]
  },
  "inventory": {
    "agent": "InventoryAgent",
    "required_parts": [
      {
        "part_number": "XR5000-BRG-02",
        "name": "Deep Groove Ball Bearings",
        "description": "Premium grade bearings, set of 2",
        "price": 89.50,
        "stock_status": "In Stock",
        "lead_time_days": 1,
        "category": "bearings"
      }
    ],
    "total_cost": 461.50,
    "max_lead_time_days": 3,
    "all_in_stock": true
  },
  "summary": {
    "agent": "SummaryAgent",
    "executive_summary": "Equipment diagnosis reveals...",
    "priority": "P1 - Immediate Action Required",
    "estimated_total_time": "2-3 hours",
    "estimated_cost": 461.50,
    "technician_level_required": "Intermediate",
    "parts_availability": "All parts in stock",
    "next_steps": [
      "Order required parts immediately",
      "Schedule maintenance window"
    ]
  }
}
```

---

## Response Codes

| Code | Description |
|------|-------------|
| 200  | Success - Analysis completed |
| 400  | Bad Request - Invalid input |
| 500  | Server Error - Analysis failed |

---

## Data Models

### Diagnosis Object
```typescript
{
  agent: string
  primary_fault: string
  confidence_score: number  // 0.0 to 1.0
  severity: "LOW" | "MEDIUM" | "HIGH" | "CRITICAL"
  findings: Finding[]
  probable_causes: string[]
  immediate_action: string
  estimated_downtime: string
}
```

### Finding Object
```typescript
{
  issue: string
  evidence: string
  criticality: "LOW" | "MEDIUM" | "HIGH"
}
```

### Instruction Object
```typescript
{
  agent: string
  repair_procedure: string
  estimated_time: string
  difficulty: "Beginner" | "Intermediate" | "Advanced" | "Expert"
  safety_warnings: string[]
  steps: Step[]
  verification_checklist: string[]
  manual_reference: string
}
```

### Step Object
```typescript
{
  step_number: number
  action: string
  details: string
  duration_minutes: number
  safety_critical: boolean
}
```

### Inventory Object
```typescript
{
  agent: string
  required_parts: Part[]
  total_cost: number
  max_lead_time_days: number
  all_in_stock: boolean
}
```

### Part Object
```typescript
{
  part_number: string
  name: string
  description: string
  price: number
  stock_status: "In Stock" | "Low Stock" | "Out of Stock"
  lead_time_days: number
  category: string
}
```

### Summary Object
```typescript
{
  agent: string
  executive_summary: string
  priority: string  // P1, P2, P3, P4
  estimated_total_time: string
  estimated_cost: number
  technician_level_required: string
  parts_availability: string
  next_steps: string[]
}
```

---

## Error Responses

### 400 Bad Request
```json
{
  "error": "Invalid input format",
  "status": "failed",
  "details": "Sensor log must be text format"
}
```

### 500 Internal Server Error
```json
{
  "error": "Analysis failed: Connection timeout",
  "status": "failed"
}
```

---

## Rate Limiting
Currently no rate limiting (demo mode).
For production, implement:
- 100 requests per minute per IP
- 1000 requests per hour per API key

---

## Webhooks (Future)
Subscribe to analysis completion events:

```http
POST /webhooks/subscribe
{
  "url": "https://your-server.com/webhook",
  "events": ["analysis.completed", "analysis.failed"]
}
```

---

## SDK Examples

### Python
```python
import requests

response = requests.post(
    "http://localhost:8000/analyze",
    files={"image": open("machine.jpg", "rb")},
    data={"sensor_log": "TEMP: 95°C"}
)

result = response.json()
print(f"Fault: {result['diagnosis']['primary_fault']}")
```

### JavaScript
```javascript
const formData = new FormData();
formData.append('image', imageFile);
formData.append('sensor_log', sensorData);

const response = await fetch('http://localhost:8000/analyze', {
  method: 'POST',
  body: formData
});

const result = await response.json();
console.log(result.diagnosis.primary_fault);
```

### cURL
```bash
curl -X POST http://localhost:8000/analyze \
  -F "image=@machine.jpg" \
  -F "sensor_log=TEMP: 95°C [CRITICAL]" \
  | jq '.diagnosis.primary_fault'
```

---

## Interactive Documentation

Visit http://localhost:8000/docs for:
- Swagger UI interface
- Try-it-out functionality
- Schema exploration
- Example requests/responses

---

## Postman Collection

Import this collection for easy testing:

```json
{
  "info": {
    "name": "Smart Field-Service Agent",
    "schema": "https://schema.getpostman.com/json/collection/v2.1.0/"
  },
  "item": [
    {
      "name": "Get Status",
      "request": {
        "method": "GET",
        "url": "http://localhost:8000/status"
      }
    },
    {
      "name": "Analyze Equipment",
      "request": {
        "method": "POST",
        "url": "http://localhost:8000/analyze",
        "body": {
          "mode": "formdata",
          "formdata": []
        }
      }
    }
  ]
}
```

---

## Support

For API issues or questions:
- Check this documentation
- Review example code in test_api.py
- Visit http://localhost:8000/docs for interactive testing
