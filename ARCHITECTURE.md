# System Architecture

## High-Level Overview

```
┌─────────────────────────────────────────────────────────────┐
│                     USER INTERFACE                          │
│  ┌──────────────────┐         ┌──────────────────┐         │
│  │  React Frontend  │         │   API Clients    │         │
│  │  (Dashboard)     │         │  (Mobile/CLI)    │         │
│  └────────┬─────────┘         └────────┬─────────┘         │
└───────────┼──────────────────────────────┼──────────────────┘
            │                              │
            └──────────────┬───────────────┘
                           │ HTTP/REST
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                    API GATEWAY LAYER                        │
│  ┌───────────────────────────────────────────────────────┐ │
│  │              FastAPI Application                      │ │
│  │  • CORS Middleware                                    │ │
│  │  • Request Validation                                 │ │
│  │  • Error Handling                                     │ │
│  │  • Async Processing                                   │ │
│  └───────────────────────────────────────────────────────┘ │
└───────────────────────────┬─────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│              MULTI-AGENT ORCHESTRATION LAYER                │
│  ┌───────────────────────────────────────────────────────┐ │
│  │            Supervisor Agent (Strands)                 │ │
│  │  • Workflow Management                                │ │
│  │  • Task Routing                                       │ │
│  │  • Agent Coordination                                 │ │
│  │  • State Management                                   │ │
│  └───────────────────────────────────────────────────────┘ │
└───────────────────────────┬─────────────────────────────────┘
                            │
        ┌───────────────────┼───────────────────┐
        │                   │                   │
        ▼                   ▼                   ▼
┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│  Diagnosis   │    │ Instruction  │    │  Inventory   │
│    Agent     │    │    Agent     │    │    Agent     │
└──────┬───────┘    └──────┬───────┘    └──────┬───────┘
       │                   │                   │
       ▼                   ▼                   ▼
┌──────────────────────────────────────────────────────┐
│              INTEGRATION LAYER                       │
│  ┌──────────────┐  ┌──────────────┐  ┌────────────┐ │
│  │   Bedrock    │  │  Knowledge   │  │   Parts    │ │
│  │   Vision     │  │     Base     │  │  Catalog   │ │
│  │     API      │  │   (Manuals)  │  │   (JSON)   │ │
│  └──────────────┘  └──────────────┘  └────────────┘ │
└──────────────────────────────────────────────────────┘
```

## Component Details

### 1. User Interface Layer

#### React Frontend
- **Technology**: React 18 + Vite + Tailwind CSS
- **Features**:
  - Image upload interface
  - Real-time analysis display
  - Responsive card layout
  - Error handling
- **Endpoints**: Calls backend REST API

#### API Clients
- **cURL**: Command-line testing
- **Python SDK**: Programmatic access
- **Postman**: API exploration

### 2. API Gateway Layer

#### FastAPI Application
```python
app = FastAPI(
    title="Smart Field-Service Agent API",
    version="1.0.0"
)

# Middleware
- CORS: Allow cross-origin requests
- Validation: Pydantic models
- Error handling: Custom exception handlers
- Logging: Request/response tracking
```

**Endpoints**:
- `GET /` - API information
- `GET /status` - Health check
- `POST /analyze` - Main analysis endpoint
- `GET /docs` - Swagger UI

### 3. Multi-Agent Orchestration Layer

#### Supervisor Agent (Strands Framework)
```python
class SupervisorAgent:
    async def analyze_equipment(image, sensor_log):
        # 1. Route to Diagnosis Agent
        diagnosis = await diagnosis_agent.analyze(...)
        
        # 2. Route to Instruction Agent
        instructions = await instruction_agent.generate(...)
        
        # 3. Route to Inventory Agent
        inventory = await inventory_agent.suggest(...)
        
        # 4. Route to Summary Agent
        summary = await summary_agent.create(...)
        
        return combined_result
```

**Responsibilities**:
- Workflow orchestration
- Task routing
- Error handling
- Result aggregation

### 4. Specialized Agent Layer

#### Diagnosis Agent
```
Input: Image + Sensor Log
Process: Bedrock Vision API analysis
Output: Fault identification + confidence
```

**Features**:
- Multimodal analysis (image + text)
- Confidence scoring
- Severity classification
- Evidence collection

#### Instruction Agent
```
Input: Diagnosis result
Process: Manual retrieval + procedure generation
Output: Step-by-step repair instructions
```

**Features**:
- Knowledge base search
- Safety warning generation
- Time estimation
- Verification checklist

#### Inventory Agent
```
Input: Diagnosis + Instructions
Process: Parts catalog matching
Output: Required parts list + costs
```

**Features**:
- Keyword extraction
- Part matching
- Cost calculation
- Availability checking

#### Summary Agent
```
Input: All agent outputs
Process: Aggregation + prioritization
Output: Executive summary
```

**Features**:
- Priority determination
- Time/cost aggregation
- Next steps generation
- Executive summary

### 5. Integration Layer

#### AWS Bedrock
```python
bedrock = boto3.client('bedrock-runtime')

response = bedrock.invoke_model(
    modelId='anthropic.claude-3-sonnet-20240229-v1:0',
    body={
        "messages": [
            {
                "role": "user",
                "content": [
                    {"type": "image", "source": {...}},
                    {"type": "text", "text": prompt}
                ]
            }
        ]
    }
)
```

**Models**:
- Claude 3 Sonnet: Vision + text analysis
- Titan Embeddings: Knowledge retrieval (future)

#### Knowledge Base
```
data/
├── sample_manual.txt       # Equipment manuals
├── sample_sensor_log.txt   # Sensor data
└── parts_catalog.json      # Parts database
```

**Future**: Amazon Bedrock Knowledge Bases

## Data Flow

### Analysis Request Flow
```
1. User uploads image + sensor log
   ↓
2. FastAPI receives request
   ↓
3. Supervisor Agent starts workflow
   ↓
4. Diagnosis Agent analyzes data
   ├─→ Bedrock Vision API (image analysis)
   └─→ Text processing (sensor log)
   ↓
5. Instruction Agent generates steps
   └─→ Knowledge base retrieval
   ↓
6. Inventory Agent matches parts
   └─→ Parts catalog search
   ↓
7. Summary Agent aggregates results
   ↓
8. Response returned to user
```

### Timing Breakdown
```
Total: ~5 seconds

├─ API Processing: 0.1s
├─ Diagnosis Agent: 2.0s
│  ├─ Bedrock API: 1.5s
│  └─ Processing: 0.5s
├─ Instruction Agent: 1.5s
│  ├─ Manual retrieval: 0.2s
│  └─ Generation: 1.3s
├─ Inventory Agent: 0.5s
│  └─ Catalog search: 0.5s
└─ Summary Agent: 0.9s
   └─ Aggregation: 0.9s
```

## Deployment Architecture

### Local Development
```
┌─────────────┐
│  Developer  │
│   Machine   │
│             │
│  Python     │
│  FastAPI    │
│  Port 8000  │
└─────────────┘
```

### Docker Container
```
┌──────────────────┐
│  Docker Host     │
│  ┌────────────┐  │
│  │ Container  │  │
│  │  Python    │  │
│  │  FastAPI   │  │
│  │  Port 8000 │  │
│  └────────────┘  │
└──────────────────┘
```

### AWS Lambda (Future)
```
┌─────────────────────────────────────┐
│         AWS Cloud                   │
│  ┌──────────────┐                   │
│  │ API Gateway  │                   │
│  └──────┬───────┘                   │
│         │                           │
│         ▼                           │
│  ┌──────────────┐                   │
│  │   Lambda     │                   │
│  │  Container   │                   │
│  │  (10GB RAM)  │                   │
│  └──────┬───────┘                   │
│         │                           │
│         ├─→ Bedrock API             │
│         ├─→ S3 (images)             │
│         └─→ DynamoDB (history)      │
└─────────────────────────────────────┘
```

## Security Architecture

### Authentication (Future)
```
Request → API Key Validation → Rate Limiting → Processing
```

### Data Flow Security
```
HTTPS → TLS 1.3 → API Gateway → Internal Network → Agents
```

### AWS Security
```
IAM Roles → Bedrock Access → VPC Endpoints → Encryption
```

## Scalability

### Horizontal Scaling
```
┌─────────────┐
│Load Balancer│
└──────┬──────┘
       │
   ┌───┴───┬───────┬───────┐
   ▼       ▼       ▼       ▼
┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐
│ API │ │ API │ │ API │ │ API │
│  1  │ │  2  │ │  3  │ │  4  │
└─────┘ └─────┘ └─────┘ └─────┘
```

### Caching Strategy
```
Request → Cache Check → Hit? Return : Process → Cache → Return
```

## Monitoring

### Metrics
- Request count
- Response time
- Error rate
- Bedrock API calls
- Cost per request

### Logging
```
Application Logs → CloudWatch → Alerts → SNS → Email/Slack
```

## Technology Stack Summary

| Layer | Technology | Purpose |
|-------|-----------|---------|
| Frontend | React + Tailwind | User interface |
| API | FastAPI | REST endpoints |
| Orchestration | Strands | Agent coordination |
| AI | AWS Bedrock | Multimodal analysis |
| Language | Python 3.11 | Backend logic |
| Container | Docker | Deployment |
| Cloud | AWS | Infrastructure |

## Future Enhancements

### Phase 2
- S3 for image storage
- DynamoDB for repair history
- Lambda for serverless
- IoT Core for real-time sensors

### Phase 3
- Bedrock Knowledge Bases
- SageMaker for custom models
- Step Functions for workflows
- EventBridge for automation

---

**Architecture Version**: 1.0.0
**Last Updated**: 2025-10-20
**Status**: Production Ready (Demo Mode)
