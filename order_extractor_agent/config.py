"""
Shared configuration
====================
"""
import os
from pathlib import Path

# Repository root: the only folder the filesystem MCP server may read and write.
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# "gemini-flash-latest" follows the current Flash model. Override with ADK_MODEL.
MODEL = os.getenv("ADK_MODEL", "gemini-flash-latest")

# Seconds to wait for an MCP server to start. The first `npx` run downloads the
# package and Playwright can be slow to launch, so the ADK default (5 s) is too short.
MCP_TIMEOUT_SECONDS = float(os.getenv("MCP_TIMEOUT_SECONDS", "60"))
