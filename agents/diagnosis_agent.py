"""
Diagnosis Agent - Analyzes machine images and sensor logs to identify faults
"""
import json
from typing import Dict, Any


class DiagnosisAgent:
    """Agent responsible for diagnosing equipment issues from multimodal data"""
    
    def __init__(self, use_mock: bool = True):
        self.use_mock = use_mock
        self.agent_name = "DiagnosisAgent"
    
    async def analyze(self, image_path: str, sensor_log: str) -> Dict[str, Any]:
        """
        Analyze equipment issue using image and sensor data
        
        Args:
            image_path: Path to machine image
            sensor_log: Sensor log text data
            
        Returns:
            Diagnosis result with fault identification and confidence
        """
        if self.use_mock:
            return await self._mock_bedrock_vision_analysis(image_path, sensor_log)
        else:
            return await self._bedrock_vision_analysis(image_path, sensor_log)
    
    async def _mock_bedrock_vision_analysis(self, image_path: str, sensor_log: str) -> Dict[str, Any]:
        """Mock Bedrock API call for demo purposes"""
        
        # Parse sensor log for key indicators
        temperature_critical = "CRITICAL" in sensor_log and "°C" in sensor_log
        oil_low = "OIL LEVEL: 45%" in sensor_log or "LOW" in sensor_log
        vibration_elevated = "VIBRATION" in sensor_log and "WARNING" in sensor_log
        
        # Simulate AI analysis
        diagnosis = {
            "agent": self.agent_name,
            "primary_fault": "Overheating due to insufficient lubrication",
            "confidence_score": 0.92,
            "severity": "CRITICAL",
            "findings": [
                {
                    "issue": "Temperature exceeding safe limits",
                    "evidence": "Sensor readings show 99°C (safe limit: 85°C)",
                    "criticality": "HIGH"
                },
                {
                    "issue": "Low oil level in bearing housing",
                    "evidence": "Oil level at 45% (minimum: 50%)",
                    "criticality": "HIGH"
                },
                {
                    "issue": "Elevated vibration levels",
                    "evidence": "Vibration trending upward to 5.3 mm/s",
                    "criticality": "MEDIUM"
                }
            ],
            "probable_causes": [
                "Insufficient bearing lubrication causing friction and heat",
                "Potential bearing wear due to extended operation",
                "Blocked cooling vents (requires visual inspection)"
            ],
            "immediate_action": "Shutdown equipment immediately to prevent catastrophic failure",
            "estimated_downtime": "2-4 hours for inspection and repair"
        }
        
        return diagnosis
    
    async def _bedrock_vision_analysis(self, image_path: str, sensor_log: str) -> Dict[str, Any]:
        """Real Bedrock API call using Claude 3 with vision capabilities"""
        import boto3
        import base64
        
        # Initialize Bedrock client
        bedrock = boto3.client('bedrock-runtime', region_name='us-east-1')
        
        # Read and encode image
        with open(image_path, 'rb') as img_file:
            image_bytes = base64.b64encode(img_file.read()).decode('utf-8')
        
        # Construct prompt
        prompt = f"""You are an expert industrial equipment diagnostician. Analyze the provided machine image and sensor log data.

Sensor Log:
{sensor_log}

Provide a detailed diagnosis including:
1. Primary fault identification
2. Confidence score (0-1)
3. Severity level (LOW/MEDIUM/HIGH/CRITICAL)
4. Specific findings with evidence
5. Probable root causes
6. Immediate action required
7. Estimated repair time

Return response as JSON."""

        # Call Bedrock API
        response = bedrock.invoke_model(
            modelId='anthropic.claude-3-sonnet-20240229-v1:0',
            body=json.dumps({
                "anthropic_version": "bedrock-2023-05-31",
                "max_tokens": 2000,
                "messages": [
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "image",
                                "source": {
                                    "type": "base64",
                                    "media_type": "image/jpeg",
                                    "data": image_bytes
                                }
                            },
                            {
                                "type": "text",
                                "text": prompt
                            }
                        ]
                    }
                ]
            })
        )
        
        result = json.loads(response['body'].read())
        diagnosis_text = result['content'][0]['text']
        
        # Parse JSON response
        try:
            diagnosis = json.loads(diagnosis_text)
            diagnosis["agent"] = self.agent_name
            return diagnosis
        except json.JSONDecodeError:
            # Fallback if response isn't valid JSON
            return {
                "agent": self.agent_name,
                "primary_fault": "Analysis completed",
                "raw_response": diagnosis_text,
                "confidence_score": 0.85
            }
