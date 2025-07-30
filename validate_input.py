#!/usr/bin/env python3
"""
Input Validation Script for Order Extractor Agent
=================================================

This script validates input JSON files to ensure they have the correct format
for the order extractor agent.
"""

import json
import os
import sys
from datetime import datetime
from typing import Dict, List, Any

def validate_client_data(client: Dict[str, Any], index: int) -> List[str]:
    """Validate a single client record."""
    errors = []
    
    # Required fields
    required_fields = ["name", "email", "order_date", "order_links", "status"]
    for field in required_fields:
        if field not in client:
            errors.append(f"Client {index}: Missing required field '{field}'")
    
    # Validate name
    if "name" in client and not isinstance(client["name"], str):
        errors.append(f"Client {index}: 'name' must be a string")
    
    # Validate email
    if "email" in client:
        if not isinstance(client["email"], str):
            errors.append(f"Client {index}: 'email' must be a string")
        elif "@" not in client["email"]:
            errors.append(f"Client {index}: 'email' appears to be invalid")
    
    # Validate order_date
    if "order_date" in client:
        if not isinstance(client["order_date"], str):
            errors.append(f"Client {index}: 'order_date' must be a string")
        else:
            try:
                datetime.strptime(client["order_date"], "%Y-%m-%d")
            except ValueError:
                errors.append(f"Client {index}: 'order_date' must be in YYYY-MM-DD format")
    
    # Validate order_links
    if "order_links" in client:
        if not isinstance(client["order_links"], list):
            errors.append(f"Client {index}: 'order_links' must be a list")
        elif len(client["order_links"]) == 0:
            errors.append(f"Client {index}: 'order_links' cannot be empty")
        else:
            for i, link in enumerate(client["order_links"]):
                if not isinstance(link, str):
                    errors.append(f"Client {index}: order_links[{i}] must be a string")
                elif not link.startswith("http"):
                    errors.append(f"Client {index}: order_links[{i}] should be a valid URL")
    
    # Validate status
    if "status" in client:
        valid_statuses = ["pending_extraction", "in_progress", "completed", "failed"]
        if client["status"] not in valid_statuses:
            errors.append(f"Client {index}: 'status' must be one of {valid_statuses}")
    
    return errors

def validate_input_file(file_path: str) -> Dict[str, Any]:
    """Validate an input JSON file."""
    result = {
        "valid": True,
        "errors": [],
        "warnings": [],
        "client_count": 0
    }
    
    # Check if file exists
    if not os.path.exists(file_path):
        result["valid"] = False
        result["errors"].append(f"File does not exist: {file_path}")
        return result
    
    # Try to load JSON
    try:
        with open(file_path, 'r') as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        result["valid"] = False
        result["errors"].append(f"Invalid JSON format: {e}")
        return result
    except Exception as e:
        result["valid"] = False
        result["errors"].append(f"Error reading file: {e}")
        return result
    
    # Check root structure
    if not isinstance(data, dict):
        result["valid"] = False
        result["errors"].append("Root element must be an object")
        return result
    
    if "clients" not in data:
        result["valid"] = False
        result["errors"].append("Missing 'clients' field in root object")
        return result
    
    if not isinstance(data["clients"], list):
        result["valid"] = False
        result["errors"].append("'clients' field must be an array")
        return result
    
    if len(data["clients"]) == 0:
        result["warnings"].append("No clients found in file")
        return result
    
    # Validate each client
    result["client_count"] = len(data["clients"])
    for i, client in enumerate(data["clients"]):
        if not isinstance(client, dict):
            result["errors"].append(f"Client {i}: Must be an object")
            continue
        
        client_errors = validate_client_data(client, i)
        result["errors"].extend(client_errors)
    
    # Set overall validity
    result["valid"] = len(result["errors"]) == 0
    
    return result

def main():
    """Main validation function."""
    if len(sys.argv) < 2:
        print("Usage: python validate_input.py <input_file.json>")
        print("\nExample: python validate_input.py orders/june.json")
        
        # Show available files
        if os.path.exists("orders"):
            print("\nAvailable files in orders/:")
            for file in os.listdir("orders"):
                if file.endswith(".json"):
                    print(f"  - {file}")
        return
    
    file_path = sys.argv[1]
    
    print(f"🔍 Validating input file: {file_path}")
    print("=" * 50)
    
    result = validate_input_file(file_path)
    
    if result["valid"]:
        print("✅ File is valid!")
        print(f"📊 Found {result['client_count']} clients")
        
        if result["warnings"]:
            print("\n⚠️  Warnings:")
            for warning in result["warnings"]:
                print(f"   - {warning}")
    else:
        print("❌ File has errors:")
        for error in result["errors"]:
            print(f"   - {error}")
        
        if result["warnings"]:
            print("\n⚠️  Warnings:")
            for warning in result["warnings"]:
                print(f"   - {warning}")
    
    print("\n" + "=" * 50)
    return 0 if result["valid"] else 1

if __name__ == "__main__":
    sys.exit(main())
