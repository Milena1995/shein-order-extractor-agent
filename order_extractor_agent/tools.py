"""
Order Extractor Tools
=====================

The agent uses two MCP servers started with npx:
- @modelcontextprotocol/server-filesystem, limited to this repository;
- @playwright/mcp, a headless isolated browser to open Shein carts.
"""
from typing import List, Union

from google.adk.tools.base_tool import BaseTool
from google.adk.tools.mcp_tool import McpToolset, StdioConnectionParams
from mcp import StdioServerParameters

from .config import MCP_TIMEOUT_SECONDS, PROJECT_ROOT


def _npx_toolset(*args: str) -> McpToolset:
    return McpToolset(
        connection_params=StdioConnectionParams(
            server_params=StdioServerParameters(command="npx", args=["-y", *args]),
            timeout=MCP_TIMEOUT_SECONDS,
        )
    )


def filesystem_tool() -> McpToolset:
    """MCP toolset to read client orders and write extracted carts."""
    return _npx_toolset("@modelcontextprotocol/server-filesystem", str(PROJECT_ROOT))


def browser_tool() -> McpToolset:
    """MCP toolset to open Shein cart links in a headless browser."""
    return _npx_toolset("@playwright/mcp@latest", "--headless", "--isolated")


def get_main_agent_tools() -> List[Union[BaseTool, McpToolset]]:
    """Filesystem and browser tools for the order extractor agent."""
    return [filesystem_tool(), browser_tool()]


__all__ = ["get_main_agent_tools"]
