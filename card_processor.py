import requests
import sys
import json
from openpyxl import Workbook

def get_card_info(card_number):
    """
    Fetches card information from the OPTCG API for a given card number.
    Returns the first card variant (usually the normal art).
    """
    url = f'https://optcgapi.com/api/sets/card/{card_number}'
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an error for bad status codes
        data = response.json()
        if isinstance(data, list) and data:
            return data[0]  # Return the first variant
        return data
    except requests.RequestException as e:
        print(f"Error fetching data for card {card_number}: {e}")
        return None

def main():
    if len(sys.argv) < 2:
        print("Usage: python card_processor.py <input_file.txt> [output_file.xlsx]")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else 'cards.xlsx'
    cards = {}

    # Read the input file and parse card counts
    try:
        with open(input_file, 'r') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                if 'x' in line:
                    parts = line.split('x', 1)
                    if len(parts) == 2:
                        try:
                            count = int(parts[0])
                            card = parts[1].strip()
                            if card in cards:
                                cards[card] += count
                            else:
                                cards[card] = count
                        except ValueError:
                            print(f"Invalid line format: {line}")
                    else:
                        print(f"Invalid line format: {line}")
                else:
                    print(f"Invalid line format (missing 'x'): {line}")
    except FileNotFoundError:
        print(f"Input file '{input_file}' not found.")
        sys.exit(1)

    # Create Excel workbook
    wb = Workbook()
    ws = wb.active
    ws.title = "Cards"

    # Add headers
    headers = ['Count', 'Card Type', 'Card Name', 'Card Image ID', 'Card Text']
    for col_num, header in enumerate(headers, 1):
        ws.cell(row=1, column=col_num, value=header)

    # Process each unique card and add to Excel
    row_num = 2
    for card, count in cards.items():
        info = get_card_info(card)
        if info:
            ws.cell(row=row_num, column=1, value=count)
            ws.cell(row=row_num, column=2, value=info.get('card_type', ''))
            ws.cell(row=row_num, column=3, value=info.get('card_name', ''))
            ws.cell(row=row_num, column=4, value=info.get('card_image_id', ''))
            ws.cell(row=row_num, column=5, value=info.get('card_text', ''))
            row_num += 1
        else:
            print(f"Failed to retrieve information for card: {card}")

    # Save the workbook
    try:
        wb.save(output_file)
        print(f"Excel file saved as '{output_file}'")
    except Exception as e:
        print(f"Error saving Excel file: {e}")

if __name__ == "__main__":
    main()