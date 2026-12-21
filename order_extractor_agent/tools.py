"""
Order Extractor Tools
====================
"""

from typing import List, Union
from google.adk.tools.mcp_tool.mcp_toolset import MCPToolset,  StdioServerParameters
from google.adk.tools.base_tool import BaseTool
# from .custom_adk_patches import CustomMCPToolset as MCPToolset
import os

def filesystem_tool() -> MCPToolset:
    """Create MCP toolset for filesystem operations."""
    # Fix the path construction - use the current directory as base
    current_dir = os.path.dirname(os.path.abspath(__file__))
    root_dir = os.path.abspath(os.path.join(current_dir, "..", ".."))


    return MCPToolset(
        connection_params=StdioServerParameters(
            command='npx',
            args=[
                "-y",  # Argument for npx to auto-confirm install
                "@modelcontextprotocol/server-filesystem",
                root_dir,
            ],
        )
    )

def browser_tool() -> MCPToolset:
    """Create MCP toolset for browser operations."""
    return MCPToolset(
                connection_params=StdioServerParameters(
                    command='npx',
                    args=[
                    '@playwright/mcp@latest',
                    '--headless',
                    '--isolated'
                    ],
                )
    )

def get_main_agent_tools() -> List[Union[BaseTool, MCPToolset]]:
    """
    Get useful tools for order extractor agent.

    Returns:
        List of tools including filesystem operations and browser automation for cart extraction
    """

    return [
        filesystem_tool(),
        browser_tool()
    ]


# Export tools
__all__ = [
    "get_main_agent_tools",
]
