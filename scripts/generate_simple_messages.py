#!/usr/bin/env python3
"""
Simple WhatsApp Message Generator
Creates individual message files for easy copying
Input: results/updated_orders.json
Output: results/whatsapp_messages/ (Individual .txt files for each client)
"""

import json
import re
import os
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

def clean_filename(name):
    """Clean client name for filename"""
    return re.sub(r'[^\w\s-]', '', name).strip().replace(' ', '_')

def generate_client_message(client_data):
    """Generate WhatsApp message for a single client"""
    client_name = client_data.get('client', 'Unknown')

    # Calculate totals from updated_orders.json structure
    client_total_usd = Decimal('0')
    products = []

    for product in client_data.get('products', []):
        # Extract price from current_price field (already formatted as $X.XX)
        current_price = extract_price_value(product.get('current_price', '$0'))
        client_total_usd += current_price

        # Format product info (keep full names for individual messages)
        product_name = product.get('name', 'Unknown Product')
        color_variant = product.get('color_variant', 'Not specified')
        quantity = product.get('quantity', 1)
        price_str = product.get('current_price', '$0.00')

        if quantity > 1:
            products.append(f"• {product_name} ({color_variant}) - {price_str} x{quantity}")
        else:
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

def generate_individual_files():
    """Generate individual message files for each client"""

    # Read input file
    try:
        with open('../results/updated_orders.json', 'r', encoding='utf-8') as f:
            data = json.load(f)
    except FileNotFoundError:
        print("Error: ../results/updated_orders.json file not found!")
        return
    except json.JSONDecodeError:
        print("Error: Invalid JSON format in ../results/updated_orders.json!")
        return

    # Create messages directory
    messages_dir = "../results/whatsapp_messages"
    if not os.path.exists(messages_dir):
        os.makedirs(messages_dir)

    # Generate file for each client
    for client_data in data.get('clients', []):
        client_name = client_data.get('client', 'Unknown')
        clean_name = clean_filename(client_name)

        message = generate_client_message(client_data)

        # Write individual file
        filename = f"{messages_dir}/{clean_name}_message.txt"
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(message)
            print(f"✅ Created: {filename}")
        except Exception as e:
            print(f"Error creating {filename}: {e}")

    # Create summary file
    summary_content = []
    summary_content.append("SHEIN ORDER SUMMARY")
    summary_content.append("=" * 50)
    summary_content.append("")

    total_clients = len(data.get('clients', []))
    grand_total_usd = Decimal('0')

    for client_data in data.get('clients', []):
        client_name = client_data.get('client', 'Unknown')
        client_total = Decimal('0')

        # Extract from updated_orders.json structure
        for product in client_data.get('products', []):
            current_price = extract_price_value(product.get('current_price', '$0'))
            client_total += current_price

        grand_total_usd += client_total
        client_total_mur = client_total * USD_TO_MUR_RATE

        summary_content.append(f"{client_name}: {format_currency(client_total, 'USD')} / {format_currency(client_total_mur, 'MUR')}")

    grand_total_mur = grand_total_usd * USD_TO_MUR_RATE
    summary_content.append("")
    summary_content.append("-" * 50)
    summary_content.append(f"TOTAL: {format_currency(grand_total_usd, 'USD')} / {format_currency(grand_total_mur, 'MUR')}")
    summary_content.append(f"Total Clients: {total_clients}")
    summary_content.append(f"Exchange Rate: 1 USD = {USD_TO_MUR_RATE} MUR")

    # Write summary file
    summary_filename = f"{messages_dir}/00_SUMMARY.txt"
    try:
        with open(summary_filename, 'w', encoding='utf-8') as f:
            f.write('\n'.join(summary_content))
        print(f"✅ Created: {summary_filename}")
    except Exception as e:
        print(f"Error creating summary: {e}")

    print(f"\n📱 Generated {total_clients} individual message files")
    print(f"💰 Grand total: {format_currency(grand_total_usd, 'USD')} / {format_currency(grand_total_mur, 'MUR')}")
    print(f"📁 All files saved in: {messages_dir}/")

if __name__ == "__main__":
    generate_individual_files()
