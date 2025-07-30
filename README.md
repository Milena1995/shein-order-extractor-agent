# Order Extractor Agent

## 🎯 Overview

This is an **Order Extractor Agent** that reads client information from JSON files and extracts product details from Shein cart links using browser automation. Built with Google ADK for automated e-commerce data extraction.

## 🏗️ Architecture

```
order_extractor_agent/
├── main_agent/
│   └── order_extractor_agent/
│       ├── __init__.py      # Package exports
│       ├── agent.py         # Main order extractor agent
│       ├── prompt.py        # Agent instructions and prompts
│       └── tools.py         # Filesystem and browser tools
├── orders/                  # Input JSON files with client data
│   ├── june.json           # Sample client orders for June
│   └── july.json           # Sample client orders for July
├── carts/                   # Output directory for extracted cart data
│   └── sample_output.json  # Example of expected output format
├── README.md               # This documentation
└── requirements.txt        # Dependencies (google-adk, etc.)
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
# Copy environment template
cp main_agent/.env.template main_agent/.env

# Edit .env file with your API keys and settings
```

### 4. Launch ADK Web Interface
```bash
# Start ADK web server
adk web

# Open browser to http://localhost:8080
# Navigate to your agent in the web interface
```

### 5. Launch from Command Line
```bash
# Run agent directly
adk run main_agent
```

## 🚀 Quick Start

### 1. Basic Usage
```python
from main_agent import root_agent

# Access the order extractor agent
extractor_agent = root_agent

# Example input format
input_data = {
    "operation": "extract_orders",
    "input_file": "june.json",
    "output_directory": "carts",
    "options": {
        "include_images": false,
        "detailed_extraction": true,
        "timeout_seconds": 30
    }
}

# Execute via ADK interface
# response = extractor_agent.execute(input_data)
```

### 2. Input File Format
Create JSON files in the `orders/` directory with client information:
```json
{
  "clients": [
    {
      "name": "Sarah Johnson",
      "email": "sarah.johnson@email.com",
      "order_date": "2024-06-15",
      "order_links": [
        "https://us.shein.com/cart",
        "https://us.shein.com/cart?id=example2"
      ],
      "status": "pending_extraction"
    }
  ]
}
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
- **Flexible input**: Support various input formats and options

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
- **Google ADK 0.3.0**: Latest agent framework
- **LlmAgent + SequentialAgent**: Proper agent types
- **AgentTool Integration**: Sub-agent coordination
- **Gemini 2.0 Flash**: Latest model support

### ✅ Clean Code Structure
- **Modular Design**: Separate prompt/tool files
- **Package Exports**: Easy import via `__init__.py`
- **Tool Integration**: FunctionTool + AgentTool
- **Type Hints**: Proper Python typing

### ✅ Template Features
- **Hierarchical Agents**: Main + Sequential sub-agents
- **Step-by-Step Processing**: 3-step workflow
- **Output Keys**: Structured data flow
- **Extensible Design**: Easy to customize

### ✅ Development Ready
- **Requirements.txt**: All dependencies listed
- **Import Structure**: Clean package organization
- **Environment Template**: Easy configuration
- **Testing Ready**: Pytest configuration

## 🛠️ Available Tools

### MCP Toolsets
- **`filesystem_tool()`**: File system operations for reading input files and writing output
- **`browser_tool()`**: Playwright browser automation for navigating Shein cart pages

### Core Capabilities
- **File Operations**: Read JSON input files, create output directories, save extraction results
- **Web Automation**: Navigate to cart URLs, extract product information, handle dynamic content
- **Data Processing**: Parse HTML content, structure product data, generate comprehensive reports

## 📊 Agent Input/Output Formats

### Input Format
```json
{
  "operation": "extract_orders",
  "input_file": "june.json",
  "output_directory": "carts",
  "options": {
    "include_images": false,
    "detailed_extraction": true,
    "timeout_seconds": 30
  }
}
```

### Client Data Format (in input files)
```json
{
  "clients": [
    {
      "name": "Sarah Johnson",
      "email": "sarah.johnson@email.com",
      "order_date": "2024-06-15",
      "order_links": [
        "https://us.shein.com/cart",
        "https://us.shein.com/cart?id=example2"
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
    "extraction_date": "2024-07-30T10:30:00Z",
    "source_file": "june.json",
    "total_clients": 2,
    "successful_extractions": 2,
    "failed_extractions": 0,
    "total_processing_time": "45.2s"
  },
  "clients": [
    {
      "client_info": {
        "name": "Sarah Johnson",
        "email": "sarah.johnson@email.com",
        "order_date": "2024-06-15"
      },
      "orders": [
        {
          "cart_link": "https://us.shein.com/cart",
          "extraction_status": "success",
          "products": [
            {
              "name": "Summer Dress",
              "quantity": 2,
              "color": "Blue",
              "size": "M",
              "price": "$25.99",
              "product_url": "https://...",
              "image_url": "https://..."
            }
          ],
          "cart_summary": {
            "total_items": 2,
            "total_price": "$51.98",
            "currency": "USD"
          }
        }
      ],
      "client_status": "completed"
    }
  ]
}
```

## 🔧 Customization

### Adding New Sub-Agents
1. Create new directory in `main_agent/sub_agents/`
2. Implement `agent.py` with LlmAgent or SequentialAgent
3. Create `prompt.py` with instruction functions
4. Add AgentTool to main agent's tools list
5. Update package exports in `__init__.py` files

### Modifying Sequential Steps
1. Edit step prompts in `main_agent/sub_agents/sequential_agent/prompt.py`
2. Update LlmAgent configurations in `agent.py`
3. Modify output_key names for data flow
4. Test step-by-step execution

### Extending Tools
1. Add new functions to `main_agent/tools.py`
2. Create FunctionTool instances in `get_main_agent_tools()`
3. Import and use in agent configurations
4. Document new tool capabilities

## 🧪 Testing

### Run Basic Tests
```bash
# Test main_agent
python main_agent/tests/main_agent.py
```

### Validation Checklist
- ✅ Agents import without errors
- ✅ Prompts load correctly via functions
- ✅ Tools are accessible and functional
- ✅ AgentTool integration works
- ✅ Package structure is clean
- ✅ Dependencies are satisfied

## 📚 Integration with Worker-QA

This template is designed to integrate seamlessly with the Worker-QA project:

1. **Rename Package** - Change `main_agent` to your agent name
2. **Customize Agents** - Modify prompts and agent configurations
3. **Add Domain Tools** - Integrate with MCP toolsets and databases
4. **Update Dependencies** - Add project-specific requirements
5. **Test Integration** - Validate with Worker-QA workflows

## 💡 Best Practices

### Agent Design
- Use LlmAgent for single-step processing
- Use SequentialAgent for multi-step workflows
- Keep prompts in separate functions for maintainability
- Use AgentTool for sub-agent coordination

### Tool Integration
- Create FunctionTool for simple functions
- Use MCPToolset for external service integration
- Combine tools in get_tools() functions
- Document tool capabilities clearly

### Package Structure
- Export main agents in `__init__.py`
- Use relative imports within packages
- Keep requirements.txt updated
- Follow consistent naming conventions

## 🔄 Next Steps

1. **Clone Template** - Copy this template to your agent name
2. **Customize Prompts** - Update instruction functions for your domain
3. **Add Domain Tools** - Integrate with databases, APIs, browsers
4. **Configure Environment** - Set up API keys and settings
5. **Test Thoroughly** - Validate agent behavior and tool integration
6. **Document Usage** - Update README with your specific use case

## 📖 Related Documentation

- [Google ADK Documentation](https://developers.google.com/adk) - Official ADK docs
---

**Ready to build your multi-agent system?** Start by copying this template and customizing the agents for your specific domain!