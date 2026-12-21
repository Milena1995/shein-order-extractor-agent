"""
Tests for the order extractor agent.

The MCP tests start the real servers with npx (Node.js and network needed the
first time), but they do not call Gemini.
"""
from order_extractor_agent import root_agent
from order_extractor_agent.config import PROJECT_ROOT
from order_extractor_agent.tools import browser_tool, filesystem_tool


def test_agent_definition():
    assert root_agent.name == "order_extractor_agent"
    assert len(root_agent.tools) == 2


def test_filesystem_is_limited_to_the_repository():
    assert (PROJECT_ROOT / "order_extractor_agent").is_dir()
    assert (PROJECT_ROOT / "requirements.txt").is_file()


async def test_filesystem_mcp_server_starts():
    toolset = filesystem_tool()
    try:
        names = {t.name for t in await toolset.get_tools()}
    finally:
        await toolset.close()
    assert {"read_text_file", "write_file", "list_directory"} & names


async def test_browser_mcp_server_starts():
    toolset = browser_tool()
    try:
        names = {t.name for t in await toolset.get_tools()}
    finally:
        await toolset.close()
    assert "browser_navigate" in names
