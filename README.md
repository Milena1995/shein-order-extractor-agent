# Order Extractor Agent

## 🎯 Overview

This is an **Order Extractor Agent** that reads client information from JSON files and extracts product details from Shein cart links using browser automation. Built with Google ADK for automated e-commerce data extraction.

## 🏗️ Project Structure

```
order_extractor_agent/
├── order_extractor_agent/   # Main agent package
│   ├── __init__.py         # Package exports
│   ├── agent.py            # Main order extractor agent
│   ├── prompt.py           # Agent instructions and prompts
│   ├── tools.py            # Filesystem and browser tools
│   └── custom_adk_patches.py # Custom ADK timeout patches
├── orders/                 # Input JSON files with client data
│   └── june.json          # Sample client orders for June
├── carts/                  # Output directory for extracted cart data
│   └── june.json          # Example extracted cart data
├── validate_input.py       # Input validation utility
├── README.md              # This documentation
└── requirements.txt       # Dependencies (google-adk, etc.)
```

## 🚀 Setup & Installation

### 1. Create Virtual Environment
```bash
# Create virtual environment
python -m venv .venv

# Activate virtual environment
# On macOS/Linux:
source .venv/bin/activate
# On Windows:
.venv\Scripts\activate
```

### 2. Install Dependencies
```bash
# Install Google ADK and dependencies
pip install -r requirements.txt
```

### 3. Configure Environment
```bash
# Set your Google API key
export GOOGLE_API_KEY="your_api_key_here"

# Or create a .env file in the project root
echo "GOOGLE_API_KEY=your_api_key_here" > .env
```

### 4. Validate Input Files (Optional)
```bash
# Validate your input JSON files before processing
python validate_input.py orders/june.json
```

### 5. Run the Agent
```bash
# Run the agent directly
python -m order_extractor_agent.agent

# Or import and use programmatically
python -c "from order_extractor_agent import root_agent; print(root_agent)"
```

## 🚀 Quick Start

### 1. Basic Usage
```python
from order_extractor_agent import root_agent

# Access the order extractor agent
extractor_agent = root_agent

# Example input format (JSON string)
input_message = '{"operation": "extract_orders", "input_file": "june.json", "output_directory": "carts", "options": {"detailed_extraction": true}}'

# The agent processes this input automatically when run
# See agent.py for the complete execution example
```

### 2. Input File Format
Create JSON files in the `orders/` directory with client information:
```json
{
  "clients": [
    {
      "name": "Milena Lai Poon",
      "email": "mariemilenalaipoon1995@gmail.com",
      "order_date": "2024-07-05",
      "order_links": [
        "https://m.shein.com/fr/cart/share/landing?group_id=198210634&local_country=FR&utm_campaign=&url_from=GM73978189359"
      ],
      "status": "pending_extraction"
    }
  ]
}
```

### 3. Input Validation
Before processing, validate your input files:
```bash
# Validate input file format
python validate_input.py orders/june.json

# Example output:
# ✅ File is valid!
# 📊 Found 2 clients
```

## 🤖 Agent Architecture

### Order Extractor Agent (root_agent)
- **Type**: `LlmAgent`
- **Model**: `gemini-2.0-flash`
- **Role**: Extract product information from Shein cart links
- **Tools**: Filesystem operations + Browser automation
- **Responsibilities**:
  - Read client data from JSON files
  - Navigate to Shein cart URLs using browser tools
  - Extract product details (name, quantity, color, size, price)
  - Generate structured output files with cart data
  - Handle multiple clients and orders efficiently

### Key Features
- **Sequential processing**: Process each person's links one at a time to avoid conflicts
- **Multi-client support**: Handle multiple clients in a single operation
- **Browser automation**: Use Playwright for cart navigation and extraction
- **Individual link tracking**: Separate status and results for each order link
- **Structured output**: Generate organized JSON files with extracted data
- **Error handling**: Graceful handling of failed extractions with detailed status
- **Input validation**: Built-in validation utility for JSON input files
- **Custom ADK patches**: Enhanced timeout configuration for MCP connections

## 📋 Agent Execution Flow

### 1. Order Extraction Workflow
```
Input → Validate JSON → Read Client Data → Extract Cart Info → Generate Output
```

### 2. Sequential Processing Steps
```
Phase 0: INPUT VALIDATION
   ↓ Parse request and validate input file
Phase 1: CLIENT DATA PROCESSING
   ↓ Read and validate client records
Phase 2: SEQUENTIAL CART EXTRACTION
   ↓ For each client:
     ↓ Process first order_link
     ↓ Extract products and save results
     ↓ Process next order_link
     ↓ Continue until all links processed
   ↓ Move to next client
Phase 3: OUTPUT GENERATION
   ↓ Compile all results and save to carts/ directory
```

## 🛠️ Key Features

### ✅ Modern ADK Architecture
- **Google ADK 1.7.0**: Latest agent framework
- **LlmAgent**: Single-agent architecture for focused task execution
- **MCP Tool Integration**: Filesystem and browser automation
- **Gemini 2.0 Flash**: Latest model support

### ✅ Clean Code Structure
- **Modular Design**: Separate prompt/tool files
- **Package Exports**: Easy import via `__init__.py`
- **MCP Toolsets**: Filesystem and browser automation
- **Custom Patches**: Enhanced timeout configuration

### ✅ Production Features
- **Input Validation**: Comprehensive JSON validation utility
- **Error Handling**: Graceful failure handling with detailed status
- **Sequential Processing**: Conflict-free cart extraction
- **Structured Output**: Organized JSON results with metadata

### ✅ Development Ready
- **Requirements.txt**: All dependencies listed
- **Import Structure**: Clean package organization
- **Validation Tools**: Input file validation utility
- **Real Examples**: Working sample data and outputs

## 🛠️ Available Tools

### MCP Tool Integration
- **`filesystem_tool()`**: File system operations for reading input files and writing output
- **`browser_tool()`**: Playwright browser automation for navigating Shein cart pages

### Core Capabilities
- **File Operations**: Read JSON input files, create output directories, save extraction results
- **Web Automation**: Navigate to cart URLs, extract product information, handle dynamic content
- **Data Processing**: Parse HTML content, structure product data, generate comprehensive reports
- **Input Validation**: Validate JSON structure and client data before processing

## 📊 Agent Input/Output Formats

### Input Format
```json
{
  "operation": "extract_orders",
  "input_file": "june.json",
  "output_directory": "carts",
  "options": {
    "detailed_extraction": true
  }
}
```

### Client Data Format (in input files)
```json
{
  "clients": [
    {
      "name": "Milena Lai Poon",
      "email": "mariemilenalaipoon1995@gmail.com",
      "order_date": "2024-07-05",
      "order_links": [
        "https://m.shein.com/fr/cart/share/landing?group_id=198210634&local_country=FR&utm_campaign=&url_from=GM73978189359"
      ],
      "status": "pending_extraction"
    }
  ]
}
```

### Output Format
```json
{
  "extraction_metadata": {
    "extraction_date": "2024-07-31T10:29:00Z",
    "source_file": "/Users/.../orders/june.json",
    "total_clients": 1,
    "successful_extractions": 1,
    "failed_extractions": 0,
    "total_processing_time": "60.0s"
  },
  "clients": [
    {
      "client_info": {
        "name": "Milena Lai Poon",
        "email": "mariemilenalaipoon1995@gmail.com",
        "order_date": "2024-07-05"
      },
      "orders": [
        {
          "cart_link": "https://m.shein.com/fr/cart/share/landing?group_id=198210634&local_country=FR&utm_campaign=&url_from=GM73978189359",
          "extraction_status": "success",
          "extraction_timestamp": "2024-07-31T10:29:00Z",
          "products": [
            {
              "name": "Breezaya Robe longue de vacances avec épaules dénudées et volants de couleur unie pour femmes, tenue de plage de vacances",
              "quantity": 1,
              "color": "Nude",
              "size": "M",
              "price": "16,99€"
            }
          ],
          "cart_summary": {
            "total_items": 5,
            "total_price": "41,73€",
            "currency": "EUR"
          }
        }
      ],
      "client_status": "completed",
      "total_orders_processed": 1,
      "successful_orders": 1,
      "failed_orders": 0
    }
  ]
}
```

## 🔧 Customization

### Modifying the Agent
1. Edit prompts in `order_extractor_agent/prompt.py`
2. Update agent configuration in `order_extractor_agent/agent.py`
3. Modify tool integrations in `order_extractor_agent/tools.py`
4. Test with sample data

### Adding New Tools
1. Add new MCP tool functions to `order_extractor_agent/tools.py`
2. Include new tools in `get_main_agent_tools()` function
3. Update agent configuration to use new tools
4. Document new tool capabilities

### Extending Input Validation
1. Modify validation rules in `validate_input.py`
2. Add new validation functions for custom fields
3. Update error messages and validation logic
4. Test with various input scenarios

## 🧪 Testing

### Run the Agent
```bash
# Test the agent with sample data
python -m order_extractor_agent.agent

# Validate input files
python validate_input.py orders/june.json
```

### Validation Checklist
- ✅ Agent imports without errors
- ✅ Prompts load correctly via functions
- ✅ Tools are accessible and functional
- ✅ MCP tool integration works
- ✅ Package structure is clean
- ✅ Dependencies are satisfied
- ✅ Input validation works correctly
- ✅ Sample data processes successfully

## 📚 Usage Examples

### Command Line Usage
```bash
# Validate input before processing
python validate_input.py orders/june.json

# Run the agent
python -m order_extractor_agent.agent
```

### Programmatic Usage
```python
from order_extractor_agent import root_agent
import asyncio
from google.adk.runners import InMemoryRunner

async def run_extraction():
    runner = InMemoryRunner(root_agent)
    # Create session and run extraction
    # See agent.py for complete example
```

## 💡 Best Practices

### Agent Design
- Use LlmAgent for focused single-task processing
- Keep prompts in separate functions for maintainability
- Use MCP tools for external service integration
- Handle errors gracefully with detailed status reporting

### Tool Integration
- Use MCPToolset for external service integration
- Combine tools in get_tools() functions
- Document tool capabilities clearly
- Test tool integration thoroughly

### Package Structure
- Export main agents in `__init__.py`
- Use relative imports within packages
- Keep requirements.txt updated
- Follow consistent naming conventions

### Data Validation
- Always validate input files before processing
- Use the provided validation utility
- Handle validation errors gracefully
- Provide clear error messages to users

## 🔄 Next Steps

1. **Set Up Environment** - Configure Google API key and dependencies
2. **Validate Input** - Use the validation utility to check your JSON files
3. **Test with Sample Data** - Run the agent with the provided sample data
4. **Customize for Your Use Case** - Modify prompts and validation rules
5. **Add New Features** - Extend tools and capabilities as needed
6. **Monitor and Debug** - Use the detailed logging and error reporting

## 📖 Related Documentation

- [Google ADK Documentation](https://developers.google.com/adk) - Official ADK docs
- [Playwright Documentation](https://playwright.dev/) - Browser automation
- [MCP Protocol](https://modelcontextprotocol.io/) - Model Context Protocol

---

**Ready to extract Shein cart data?** Start by setting up your environment and validating your input files!