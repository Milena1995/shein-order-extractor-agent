#!/usr/bin/env python3
"""
WhatsApp Message Generator
Generates personalized WhatsApp messages for each client with their order details
Input: order.json
Output: whatsapp_messages.txt
"""

import json
import re
from decimal import Decimal

# Exchange rate: 1 USD = 47.30 MUR
USD_TO_MUR_RATE = Decimal('47.30')

def extract_price_value(price_string):
    """Extract numeric value from price string like '$10.20'"""
    if not price_string:
        return Decimal('0')
    
    price_match = re.search(r'\$?(\d+\.?\d*)', price_string)
    if price_match:
        return Decimal(price_match.group(1))
    return Decimal('0')

def format_currency(amount, currency='USD'):
    """Format currency with proper decimal places"""
    if currency == 'USD':
        return f"${amount:.2f}"
    elif currency == 'MUR':
        return f"Rs {amount:,.2f}"
    return f"{amount:.2f}"

def truncate_product_name(name, max_length=60):
    """Truncate long product names for better readability"""
    if len(name) <= max_length:
        return name
    return name[:max_length-3] + "..."

def generate_whatsapp_message(client_data):
    """Generate WhatsApp message for a single client"""
    client_name = client_data.get('client_name', 'Unknown')
    
    # Calculate totals
    client_total_usd = Decimal('0')
    products = []
    
    for product in client_data.get('products', []):
        current_price = extract_price_value(product.get('price', {}).get('current', '$0'))
        client_total_usd += current_price
        
        # Format product info
        product_name = truncate_product_name(product.get('name', 'Unknown Product'))
        color_variant = product.get('color_variant', 'Not specified')
        price_str = format_currency(current_price, 'USD')
        
        products.append(f"• {product_name} ({color_variant}) - {price_str}")
    
    client_total_mur = client_total_usd * USD_TO_MUR_RATE
    total_items = len(products)
    
    # Generate message
    message = f"""Hi {client_name}! 👋

Here's your Shein order summary:

🛍️ *Your Products:*
{chr(10).join(products)}

💰 *Order Total:*
USD: {format_currency(client_total_usd, 'USD')}
MUR: {format_currency(client_total_mur, 'MUR')}

📦 Total Items: {total_items} products

Let me know if you have any questions! 😊"""
    
    return message

def generate_all_messages():
    """Generate WhatsApp messages for all clients"""
    
    # Read input file
    try:
        with open('order.json', 'r', encoding='utf-8') as f:
            data = json.load(f)
    except FileNotFoundError:
        print("Error: order.json file not found!")
        return
    except json.JSONDecodeError:
        print("Error: Invalid JSON format in order.json!")
        return
    
    messages = []
    separator = "=" * 60
    
    # Generate header
    messages.append("WHATSAPP MESSAGES FOR SHEIN ORDERS")
    messages.append(separator)
    messages.append("")
    
    # Generate message for each client
    for i, client_data in enumerate(data.get('clients', []), 1):
        client_name = client_data.get('client_name', 'Unknown')
        
        messages.append(f"CLIENT {i}: {client_name.upper()}")
        messages.append("-" * 30)
        messages.append("")
        messages.append(generate_whatsapp_message(client_data))
        messages.append("")
        messages.append(separator)
        messages.append("")
    
    # Add summary
    total_clients = len(data.get('clients', []))
    grand_total_usd = Decimal('0')
    
    for client_data in data.get('clients', []):
        for product in client_data.get('products', []):
            current_price = extract_price_value(product.get('price', {}).get('current', '$0'))
            grand_total_usd += current_price
    
    grand_total_mur = grand_total_usd * USD_TO_MUR_RATE
    
    messages.append("SUMMARY")
    messages.append("-" * 30)
    messages.append(f"Total Clients: {total_clients}")
    messages.append(f"Grand Total USD: {format_currency(grand_total_usd, 'USD')}")
    messages.append(f"Grand Total MUR: {format_currency(grand_total_mur, 'MUR')}")
    messages.append(f"Exchange Rate: 1 USD = {USD_TO_MUR_RATE} MUR")
    
    # Write to file
    try:
        with open('whatsapp_messages.txt', 'w', encoding='utf-8') as f:
            f.write('\n'.join(messages))
        
        print("✅ WhatsApp messages generated successfully!")
        print(f"📱 {total_clients} client messages created")
        print(f"💰 Grand total: {format_currency(grand_total_usd, 'USD')} / {format_currency(grand_total_mur, 'MUR')}")
        print("📄 Messages saved to: whatsapp_messages.txt")
        
    except Exception as e:
        print(f"Error writing messages file: {e}")

if __name__ == "__main__":
    generate_all_messages()
