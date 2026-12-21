"""
Main Agent - Order Extractor
============================

Usage:
    python -m order_extractor_agent.agent orders/clients.json carts/clients.json
"""
import argparse
import asyncio
import json
import os
import uuid

from google.adk.agents import LlmAgent
from google.adk.runners import InMemoryRunner
from google.genai import types

from .config import MODEL
from .prompt import get_instruction
from .tools import get_main_agent_tools

root_agent = LlmAgent(
    name="order_extractor_agent",
    model=MODEL,
    description="Order extractor agent that reads client information from JSON files and extracts product details from Shein cart links using browser automation",
    instruction=get_instruction(),
    tools=get_main_agent_tools(),
)


async def extract_orders(input_path: str, output_path: str) -> str | None:
    """Ask the agent to process one input file and return its final answer."""
    runner = InMemoryRunner(agent=root_agent, app_name="order_extractor_agent")
    session = await runner.session_service.create_session(
        app_name=runner.app_name,
        user_id="local_user",
        session_id=str(uuid.uuid4()),
    )

    # Same request format as the one described in prompt.py
    request = {"operation": "extract_orders", "input_path": input_path, "output_path": output_path}

    final_text = None
    async for event in runner.run_async(
        user_id=session.user_id,
        session_id=session.id,
        new_message=types.Content(role="user", parts=[types.Part(text=json.dumps(request))]),
    ):
        for call in event.get_function_calls():
            print(f"🔧 {event.author} is calling: {call.name}")
        if event.is_final_response() and event.content and event.content.parts:
            final_text = event.content.parts[0].text
            print(f"\n✅ Final response:\n{final_text}")

    await runner.close()
    return final_text


def main():
    parser = argparse.ArgumentParser(description="Extract Shein cart contents for each client.")
    parser.add_argument("input_path", help="JSON file with the clients and their cart links, e.g. orders/clients.json")
    parser.add_argument("output_path", help="Where to write the extracted carts, e.g. carts/clients.json")
    args = parser.parse_args()

    print(f"🔑 API key present: {bool(os.getenv('GOOGLE_API_KEY'))} | model: {MODEL}")
    asyncio.run(extract_orders(args.input_path, args.output_path))


if __name__ == "__main__":
    main()
