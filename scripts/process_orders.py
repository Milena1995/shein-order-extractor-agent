#!/usr/bin/env python3
"""
Order Processing Script
Converts extracted Shein cart data to simplified client order format
Input: orders/order.json (cleaned, without cart_summary)
Output: results/updated_orders.json
Calculates totals directly from product prices
"""

import json
import re
from decimal import Decimal, ROUND_HALF_UP

# Exchange rate: 1 USD = 47.30 MUR
USD_TO_MUR_RATE = Decimal('47.30')

def extract_price_value(price_string):
    """Extract numeric value from price string like '$10.20'"""
    if not price_string:
        return Decimal('0')

    # Remove $ symbol and convert to Decimal for precise calculations
    price_match = re.search(r'\$?(\d+\.?\d*)', price_string)
    if price_match:
        return Decimal(price_match.group(1))
    return Decimal('0')

def format_currency(amount, currency='USD'):
    """Format currency with proper decimal places"""
    if currency == 'USD':
        return f"${amount:.2f}"
    elif currency == 'MUR':
        return f"Rs {amount:.2f}"
    return f"{amount:.2f}"

def generate_email(client_name):
    """Generate a placeholder email based on client name"""
    # Convert to lowercase and remove spaces
    clean_name = client_name.lower().replace(' ', '')
    return f"{clean_name}@email.com"

def process_orders():
    """Main function to process orders from order.json"""

    # Read input file
    try:
        with open('../orders/order.json', 'r', encoding='utf-8') as f:
            data = json.load(f)
    except FileNotFoundError:
        print("Error: ../orders/order.json file not found!")
        return
    except json.JSONDecodeError:
        print("Error: Invalid JSON format in ../orders/order.json!")
        return

    # Initialize output structure
    output = {
        "clients": [],
        "summary": {
            "total_clients": 0,
            "grand_total_usd": "$0.00",
            "grand_total_mur": "Rs 0.00"
        }
    }

    grand_total_usd = Decimal('0')

    # Process each client
    for client_data in data.get('clients', []):
        client_name = client_data.get('client_name', 'Unknown')
        client_email = generate_email(client_name)
        cart_url = client_data.get('cart_url', 'No URL provided')

        # Process products
        products = []
        client_total_usd = Decimal('0')

        for product in client_data.get('products', []):
            # Extract price value
            current_price = extract_price_value(product.get('price', {}).get('current', '$0'))
            client_total_usd += current_price

            # Create simplified product entry
            product_entry = {
                "name": product.get('name', 'Unknown Product'),
                "current_price": format_currency(current_price, 'USD'),
                "color_variant": product.get('color_variant', 'Not specified'),
                "quantity": 1  # Default quantity as requested
            }
            products.append(product_entry)

        # Calculate totals in both currencies
        client_total_mur = client_total_usd * USD_TO_MUR_RATE
        grand_total_usd += client_total_usd

        # Create client entry
        client_entry = {
            "client": client_name,
            "name": client_name,  # Added for clarity
            "email": client_email,
            "cart_link": cart_url,
            "products": products,
            "order_total": {
                "usd": format_currency(client_total_usd, 'USD'),
                "mur": format_currency(client_total_mur, 'MUR')
            }
        }

        output["clients"].append(client_entry)

    # Calculate grand total in MUR
    grand_total_mur = grand_total_usd * USD_TO_MUR_RATE

    # Update summary
    output["summary"] = {
        "total_clients": len(output["clients"]),
        "grand_total_usd": format_currency(grand_total_usd, 'USD'),
        "grand_total_mur": format_currency(grand_total_mur, 'MUR'),
        "exchange_rate": f"1 USD = {USD_TO_MUR_RATE} MUR"
    }

    # Write output file
    try:
        with open('../results/updated_orders.json', 'w', encoding='utf-8') as f:
            json.dump(output, f, indent=2, ensure_ascii=False)

        print("✅ Successfully processed orders!")
        print(f"📊 Total clients: {output['summary']['total_clients']}")
        print(f"💰 Grand total: {output['summary']['grand_total_usd']} / {output['summary']['grand_total_mur']}")
        print("📄 Output saved to: ../results/updated_orders.json")

    except Exception as e:
        print(f"Error writing output file: {e}")

if __name__ == "__main__":
    process_orders()
