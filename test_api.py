"""
Quick test script to verify the API is working
"""
import asyncio
from agents.supervisor_agent import SupervisorAgent


async def test_analysis():
    """Test the complete analysis workflow"""
    print("Testing Smart Field-Service Agent...")
    print("=" * 60)
    
    # Initialize supervisor
    supervisor = SupervisorAgent(use_mock=True)
    
    # Run analysis
    result = await supervisor.analyze_equipment(
        image_path="data/sample_image.jpg",
        sensor_log_path="data/sample_sensor_log.txt"
    )
    
    # Print results
    print("\n=== DIAGNOSIS ===")
    print(f"Fault: {result['diagnosis']['primary_fault']}")
    print(f"Severity: {result['diagnosis']['severity']}")
    print(f"Confidence: {result['diagnosis']['confidence_score']}")
    
    print("\n=== REPAIR INSTRUCTIONS ===")
    print(f"Procedure: {result['instructions']['repair_procedure']}")
    print(f"Time: {result['instructions']['estimated_time']}")
    print(f"Steps: {len(result['instructions']['steps'])} steps")
    
    print("\n=== REQUIRED PARTS ===")
    print(f"Total Cost: ${result['inventory']['total_cost']:.2f}")
    print(f"Parts Count: {len(result['inventory']['required_parts'])}")
    for part in result['inventory']['required_parts']:
        print(f"  - {part['name']} (${part['price']:.2f})")
    
    print("\n=== SUMMARY ===")
    print(result['summary']['executive_summary'])
    print(f"Priority: {result['summary']['priority']}")
    
    print("\n" + "=" * 60)
    print("Test completed successfully!")


if __name__ == "__main__":
    asyncio.run(test_analysis())
