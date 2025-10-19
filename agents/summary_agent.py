"""
Summary Agent - Combines all agent outputs into unified response
"""
from typing import Dict, Any


class SummaryAgent:
    """Agent responsible for creating executive summary"""
    
    def __init__(self):
        self.agent_name = "SummaryAgent"
    
    async def create_summary(self, diagnosis: Dict[str, Any], 
                            instructions: Dict[str, Any], 
                            inventory: Dict[str, Any]) -> Dict[str, Any]:
        """
        Create executive summary combining all agent outputs
        
        Args:
            diagnosis: Diagnosis results
            instructions: Repair instructions
            inventory: Parts and tools list
            
        Returns:
            Unified summary report
        """
        summary = {
            "agent": self.agent_name,
            "executive_summary": self._generate_executive_summary(diagnosis, instructions, inventory),
            "priority": self._determine_priority(diagnosis),
            "estimated_total_time": self._calculate_total_time(instructions, inventory),
            "estimated_cost": inventory.get("total_cost", 0),
            "technician_level_required": instructions.get("difficulty", "Intermediate"),
            "parts_availability": "All parts in stock" if inventory.get("all_in_stock") else "Some parts on backorder",
            "next_steps": [
                "Order required parts immediately",
                "Schedule maintenance window",
                "Assign qualified technician",
                "Prepare safety equipment",
                "Review repair procedure"
            ]
        }
        
        return summary
    
    def _generate_executive_summary(self, diagnosis: Dict, instructions: Dict, inventory: Dict) -> str:
        """Generate human-readable executive summary"""
        fault = diagnosis.get("primary_fault", "Unknown issue")
        severity = diagnosis.get("severity", "MEDIUM")
        repair_time = instructions.get("estimated_time", "Unknown")
        cost = inventory.get("total_cost", 0)
        
        summary = f"Equipment diagnosis reveals {fault} with {severity} severity. "
        summary += f"Repair procedure will take approximately {repair_time} "
        summary += f"with estimated parts cost of ${cost:.2f}. "
        
        if inventory.get("all_in_stock"):
            summary += "All required parts are in stock and repair can begin immediately."
        else:
            lead_time = inventory.get("max_lead_time_days", 0)
            summary += f"Parts procurement will require {lead_time} days lead time."
        
        return summary
    
    def _determine_priority(self, diagnosis: Dict) -> str:
        """Determine repair priority based on severity"""
        severity = diagnosis.get("severity", "MEDIUM")
        
        priority_map = {
            "CRITICAL": "P1 - Immediate Action Required",
            "HIGH": "P2 - Schedule Within 24 Hours",
            "MEDIUM": "P3 - Schedule Within Week",
            "LOW": "P4 - Routine Maintenance"
        }
        
        return priority_map.get(severity, "P3 - Schedule Within Week")
    
    def _calculate_total_time(self, instructions: Dict, inventory: Dict) -> str:
        """Calculate total time including parts procurement"""
        repair_time = instructions.get("estimated_time", "2-3 hours")
        lead_time = inventory.get("max_lead_time_days", 0)
        
        if lead_time > 0:
            return f"{lead_time} days (parts) + {repair_time} (repair)"
        else:
            return repair_time
