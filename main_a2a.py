"""
Main entry point for A2A-based customer service system
"""
import asyncio
from a2a_client import call_agent

ROUTER_AGENT_URL = "http://localhost:10020"

async def run_query(query: str):
    """Run a query through the router agent."""
    print(f"\n--- Query: {query} ---")
    try:
        response = await call_agent(ROUTER_AGENT_URL, query)
        print(f"Response: {response}")
    except Exception as e:
        print(f"Error running query: {e}")
        import traceback
        traceback.print_exc()
    print("--- End of Query ---\n")

async def main():
    """Main function to run test scenarios."""
    print("=" * 60)
    print("Multi-Agent Customer Service System (A2A)")
    print("=" * 60)
    print("\nMake sure all agents are running:")
    print("  python3 a2a_server.py")
    print("\nStarting test scenarios...\n")
    
    # Wait a moment for user to see the message
    await asyncio.sleep(1)
    
    # Scenario 1: Simple Query
    await run_query("Get customer information for ID 1")
    await asyncio.sleep(2)
    
    # Scenario 2: Coordinated Query
    await run_query("I'm customer 1 and need help upgrading my account")
    await asyncio.sleep(2)
    
    # Scenario 3: Complex Query
    await run_query("Show me all active customers who have open tickets")
    await asyncio.sleep(2)
    
    # Scenario 4: Escalation
    await run_query("I've been charged twice, please refund immediately!")
    await asyncio.sleep(2)
    
    # Scenario 5: Multi-Intent
    await run_query("Update my email to new@email.com for customer ID 1 and show my ticket history")
    
    print("\n" + "=" * 60)
    print("All test scenarios completed!")
    print("=" * 60)

if __name__ == "__main__":
    asyncio.run(main())

