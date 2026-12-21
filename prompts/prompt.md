# Shein Cart Extraction Agent - Complete Instructions

Key Components of the Prompt:
1. Structured Process Flow
Phase 1: Initial navigation and availability check
Phase 2: Region change if products not available
Phase 3: Product extraction and data parsing
2. Detailed Error Handling
Navigation errors (timeouts, 404s, invalid URLs)
Region change errors (unavailable countries, navigation failures)
Extraction errors (no products, malformed data)
Browser errors (context lost, element not found)
3. Complete JSON Output Formats
Success response with full product details and metadata
Error response with specific error codes and debug information
Structured product data with prices, discounts, variants
4. Technical Implementation Details
Specific browser tool usage patterns
Key selectors and text patterns to look for
Multi-language support (French/English)
Edge cases and special handling scenarios
5. Quality Assurance
Data validation requirements
Performance considerations
Testing scenarios
Success criteria
The prompt is now saved as  shein_cart_extraction_prompt.md and you can use it later to instruct me (or any other AI) on exactly how to extract product information from Shein cart URLs. The prompt ensures:

Consistent extraction process following the exact steps we discovered
Proper error handling for all the issues we encountered
Structured JSON output that's easy to parse and use
Browser stability by avoiding retry loops and multiple operations
Region handling to access products when they're not available in the default region
You can now send me this prompt along with a Shein cart URL, and I'll follow these exact steps to extract the product information and return it in the specified JSON format!