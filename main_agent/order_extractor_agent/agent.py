"""
Main Agent - Order Extractor
============================
"""
import os
import asyncio
import uuid

from google.adk.agents import LlmAgent
from .prompt import get_instruction
from .tools import get_main_agent_tools

from google.adk.runners import InMemoryRunner
from google.genai import types


root_agent = LlmAgent(
        name="order_extractor_agent",
        model="gemini-2.0-flash",
        description="Order extractor agent that reads client information from JSON files and extracts product details from Shein cart links using browser automation",
        instruction=get_instruction(),
        tools= get_main_agent_tools()
    )

# --- Step 2: Main Execution Logic ---
async def main():
    """Main function to run the app tester agent"""

    print(f"🔑 API Key present: {bool(os.getenv('GOOGLE_API_KEY'))}")

    # Create agent and runner
    runner = InMemoryRunner(root_agent)

    # Create session for MCP compatibility
    SESSION_ID = str(uuid.uuid4())
    session = await runner.session_service.create_session(
        app_name="order_extractor_agent",
        user_id="test_user",
        session_id=SESSION_ID
    )
    session.state["mcp_session_id"] = SESSION_ID

    print(f"✅ Session created: {SESSION_ID}")

    # Test message for order extraction
    test_message = types.Content(
        role="user",
        parts=[types.Part(text='{"operation": "extract_orders", "input_file": "june.json", "output_directory": "carts", "options": {"detailed_extraction": true}}')]
    )

    print("🚀 Starting order extraction...")

    for event in runner.run(
        user_id="test_user",
        session_id=SESSION_ID,
        new_message=test_message,
    ):
        print(f"\n--- Event from {event.author} ---")

        function_calls = event.get_function_calls()
        if function_calls:
            print("🔧 Tools being called:")
            for call in function_calls:
                print(f"{event.author} is calling: {call.name}")

        if event.is_final_response():
            if event.content and event.content.parts:
                print(f"Final Response from {event.author}: {event.content.parts[0].text}")

    print("\n✅ Order extraction completed!")

if __name__ == '__main__':
  try:
    asyncio.run(main())
  except Exception as e:
    print(f"An error occurred: {e}")