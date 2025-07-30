"""
Order Extractor Agent Module
============================

Order extraction agent that reads client information from JSON files and
extracts product details from Shein cart links using browser automation.
"""

from .agent import root_agent

# Export for use by other modules above this level
__all__ = [
    "root_agent"
]