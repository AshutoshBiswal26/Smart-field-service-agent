"""
Instruction Agent - Generates step-by-step repair instructions from manuals
"""
import json
from typing import Dict, Any, List


class InstructionAgent:
    """Agent responsible for generating repair instructions from manual knowledge"""
    
    def __init__(self, use_mock: bool = True):
        self.use_mock = use_mock
        self.agent_name = "InstructionAgent"
        self.manual_path = "data/sample_manual.txt"
    
    async def generate_instructions(self, diagnosis: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate repair instructions based on diagnosis
        
        Args:
            diagnosis: Diagnosis result from DiagnosisAgent
            
        Returns:
            Step-by-step repair instructions
        """
        # Load manual content
        manual_content = self._load_manual()
        
        if self.use_mock:
            return await self._mock_instruction_generation(diagnosis, manual_content)
        else:
            return await self._bedrock_instruction_generation(diagnosis, manual_content)
    
    def _load_manual(self) -> str:
        """Load maintenance manual content"""
        try:
            with open(self.manual_path, 'r') as f:
                return f.read()
        except FileNotFoundError:
            return "Manual not found. Using general repair guidelines."
    
    async def _mock_instruction_generation(self, diagnosis: Dict[str, Any], manual: str) -> Dict[str, Any]:
        """Mock instruction generation for demo"""
        
        instructions = {
            "agent": self.agent_name,
            "repair_procedure": "Overheating and Lubrication System Repair",
            "estimated_time": "2-3 hours",
            "difficulty": "Intermediate",
            "safety_warnings": [
                "Ensure equipment is completely shut down and locked out",
                "Allow pump to cool for minimum 30 minutes before starting work",
                "Wear heat-resistant gloves and safety glasses",
                "Relieve all pressure from system before disassembly"
            ],
            "steps": [
                {
                    "step_number": 1,
                    "action": "Shutdown and Lockout",
                    "details": "Shut down pump system and apply lockout/tagout procedures. Allow equipment to cool for 30 minutes.",
                    "duration_minutes": 30,
                    "safety_critical": True
                },
                {
                    "step_number": 2,
                    "action": "Initial Inspection",
                    "details": "Inspect cooling vents for debris or blockage. Clean with compressed air if needed.",
                    "duration_minutes": 10,
                    "safety_critical": False
                },
                {
                    "step_number": 3,
                    "action": "Check Oil Level",
                    "details": "Locate bearing housing sight glass. Check oil level - should be between min and max lines. Current level is 45% (below minimum).",
                    "duration_minutes": 5,
                    "safety_critical": False
                },
                {
                    "step_number": 4,
                    "action": "Refill Bearing Oil",
                    "details": "Add ISO VG 68 bearing oil through fill port until level reaches maximum line. Use approximately 2 liters.",
                    "duration_minutes": 10,
                    "safety_critical": False
                },
                {
                    "step_number": 5,
                    "action": "Remove Impeller Cover",
                    "details": "Remove 4x M8 bolts from impeller cover using 13mm socket. Carefully lift cover and set aside with gasket.",
                    "duration_minutes": 15,
                    "safety_critical": False
                },
                {
                    "step_number": 6,
                    "action": "Inspect Impeller",
                    "details": "Visually inspect impeller for wear, cracks, or damage. Measure clearance with feeler gauge - replace if exceeds 2mm.",
                    "duration_minutes": 15,
                    "safety_critical": False
                },
                {
                    "step_number": 7,
                    "action": "Check Bearings",
                    "details": "Check bearing play by hand. If radial play exceeds 0.5mm or bearings feel rough, replacement is required.",
                    "duration_minutes": 10,
                    "safety_critical": False
                },
                {
                    "step_number": 8,
                    "action": "Replace Gasket and Reassemble",
                    "details": "Install new gasket on impeller cover. Reinstall cover and torque bolts to 45 Nm in cross pattern.",
                    "duration_minutes": 20,
                    "safety_critical": False
                },
                {
                    "step_number": 9,
                    "action": "Test Run",
                    "details": "Remove lockout, start pump, and monitor for 10 minutes. Check temperature, vibration, and oil level. Temperature should stabilize below 85°C.",
                    "duration_minutes": 15,
                    "safety_critical": True
                },
                {
                    "step_number": 10,
                    "action": "Documentation",
                    "details": "Record maintenance in equipment log. Update next maintenance due date. Reset sensor alerts.",
                    "duration_minutes": 5,
                    "safety_critical": False
                }
            ],
            "verification_checklist": [
                "Temperature reading below 85°C after 10-minute run",
                "Oil level between min and max lines",
                "No unusual vibration or noise",
                "No visible leaks from cover gasket",
                "All bolts torqued to specification"
            ],
            "manual_reference": "Section 1.1 - Overheating Issues (Page 3)"
        }
        
        return instructions
    
    async def _bedrock_instruction_generation(self, diagnosis: Dict[str, Any], manual: str) -> Dict[str, Any]:
        """Real Bedrock API call for instruction generation"""
        import boto3
        
        bedrock = boto3.client('bedrock-runtime', region_name='us-east-1')
        
        prompt = f"""You are an expert maintenance technician. Based on the diagnosis and equipment manual, generate detailed step-by-step repair instructions.

Diagnosis:
{json.dumps(diagnosis, indent=2)}

Equipment Manual:
{manual}

Generate comprehensive repair instructions including:
1. Repair procedure name
2. Estimated time and difficulty level
3. Safety warnings
4. Detailed step-by-step instructions with timing
5. Verification checklist
6. Manual references

Return response as JSON."""

        response = bedrock.invoke_model(
            modelId='anthropic.claude-3-sonnet-20240229-v1:0',
            body=json.dumps({
                "anthropic_version": "bedrock-2023-05-31",
                "max_tokens": 3000,
                "messages": [
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            })
        )
        
        result = json.loads(response['body'].read())
        instructions_text = result['content'][0]['text']
        
        try:
            instructions = json.loads(instructions_text)
            instructions["agent"] = self.agent_name
            return instructions
        except json.JSONDecodeError:
            return {
                "agent": self.agent_name,
                "raw_response": instructions_text
            }
