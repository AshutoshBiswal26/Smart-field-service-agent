"""
Supervisor Agent - Routes tasks to specialized sub-agents
"""
from typing import Dict, Any
from agents.diagnosis_agent import DiagnosisAgent
from agents.instruction_agent import InstructionAgent
from agents.inventory_agent import InventoryAgent
from agents.summary_agent import SummaryAgent


class SupervisorAgent:
    """Main orchestrator that coordinates all sub-agents"""
    
    def __init__(self, use_mock: bool = True):
        self.agent_name = "SupervisorAgent"
        self.use_mock = use_mock
        
        # Initialize sub-agents
        self.diagnosis_agent = DiagnosisAgent(use_mock=use_mock)
        self.instruction_agent = InstructionAgent(use_mock=use_mock)
        self.inventory_agent = InventoryAgent()
        self.summary_agent = SummaryAgent()
    
    async def analyze_equipment(self, image_path: str, sensor_log_path: str) -> Dict[str, Any]:
        """
        Main workflow: orchestrate all agents to analyze equipment issue
        
        Args:
            image_path: Path to machine image
            sensor_log_path: Path to sensor log file
            
        Returns:
            Complete analysis with diagnosis, instructions, and parts list
        """
        print(f"[{self.agent_name}] Starting equipment analysis workflow...")
        
        # Load sensor log
        with open(sensor_log_path, 'r') as f:
            sensor_log = f.read()
        
        # Step 1: Diagnosis
        print(f"[{self.agent_name}] Routing to DiagnosisAgent...")
        diagnosis = await self.diagnosis_agent.analyze(image_path, sensor_log)
        
        # Step 2: Generate repair instructions
        print(f"[{self.agent_name}] Routing to InstructionAgent...")
        instructions = await self.instruction_agent.generate_instructions(diagnosis)
        
        # Step 3: Suggest parts and tools
        print(f"[{self.agent_name}] Routing to InventoryAgent...")
        inventory = await self.inventory_agent.suggest_parts(diagnosis, instructions)
        
        # Step 4: Create executive summary
        print(f"[{self.agent_name}] Routing to SummaryAgent...")
        summary = await self.summary_agent.create_summary(diagnosis, instructions, inventory)
        
        # Combine all results
        result = {
            "supervisor": self.agent_name,
            "workflow_status": "completed",
            "diagnosis": diagnosis,
            "instructions": instructions,
            "inventory": inventory,
            "summary": summary
        }
        
        print(f"[{self.agent_name}] Analysis complete!")
        return result
