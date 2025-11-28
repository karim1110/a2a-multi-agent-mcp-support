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
    
    scenario_queries = [
        "Get customer information for ID 5",
        "I'm customer 12345 and need help upgrading my account",
        "I want to cancel my subscription but I'm having billing issues",
        "Show me all active customers who have open tickets",
        "I've been charged twice, please refund immediately!",
        "Update my email to new@email.com and show my ticket history",
    ]

    for query in scenario_queries:
        await run_query(query)
        await asyncio.sleep(2)
    
    print("\n" + "=" * 60)
    print("All test scenarios completed!")
    print("=" * 60)

if __name__ == "__main__":
    asyncio.run(main())

