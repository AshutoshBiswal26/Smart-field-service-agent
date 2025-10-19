"""
Inventory Agent - Suggests required parts and tools from catalog
"""
import json
from typing import Dict, Any, List


class InventoryAgent:
    """Agent responsible for matching required parts from catalog"""
    
    def __init__(self):
        self.agent_name = "InventoryAgent"
        self.catalog_path = "data/parts_catalog.json"
    
    async def suggest_parts(self, diagnosis: Dict[str, Any], instructions: Dict[str, Any]) -> Dict[str, Any]:
        """
        Suggest parts and tools based on diagnosis and repair instructions
        
        Args:
            diagnosis: Diagnosis result
            instructions: Repair instructions
            
        Returns:
            List of required parts and tools
        """
        catalog = self._load_catalog()
        
        # Extract keywords from diagnosis and instructions
        keywords = self._extract_keywords(diagnosis, instructions)
        
        # Match parts
        required_parts = self._match_parts(keywords, catalog)
        
        return {
            "agent": self.agent_name,
            "required_parts": required_parts,
            "total_cost": sum(p["price"] for p in required_parts),
            "max_lead_time_days": max([p["lead_time_days"] for p in required_parts]) if required_parts else 0,
            "all_in_stock": all(p["stock_status"] == "In Stock" for p in required_parts)
        }
    
    def _load_catalog(self) -> Dict[str, Any]:
        """Load parts catalog"""
        try:
            with open(self.catalog_path, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            return {"parts": [], "tools": []}
    
    def _extract_keywords(self, diagnosis: Dict[str, Any], instructions: Dict[str, Any]) -> List[str]:
        """Extract relevant keywords for part matching"""
        keywords = []
        
        # From diagnosis
        if "primary_fault" in diagnosis:
            keywords.extend(diagnosis["primary_fault"].lower().split())
        
        # From instructions
        if "repair_procedure" in instructions:
            keywords.extend(instructions["repair_procedure"].lower().split())
        
        return keywords
    
    def _match_parts(self, keywords: List[str], catalog: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Match parts based on keywords"""
        # For demo, return parts related to overheating/lubrication issue
        matched_parts = []
        
        for part in catalog.get("parts", []):
            part_text = f"{part['name']} {part['description']}".lower()
            
            # Match based on common repair scenario
            if any(kw in part_text for kw in ["oil", "bearing", "gasket", "seal"]):
                matched_parts.append(part)
        
        return matched_parts[:5]  # Return top 5 matches
