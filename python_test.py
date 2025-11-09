def test_function():
    print("Hello, World!")

test_function()
import gspread
from datetime import datetime

def get_rows_with_valid_date(sheet_name, worksheet_index=0):
    # Connect to Google Sheets using default credentials (assumes gspread is already authorized)
    gc = gspread.service_account()  # assumes credentials are set up in environment
    sh = gc.open(sheet_name)
    worksheet = sh.get_worksheet(worksheet_index)
    all_rows = worksheet.get_all_values()
    valid_rows = []

    for row in all_rows[1:]:  # skip header if any; remove if no header row
        if len(row) > 1:
            value = row[1]
            try:
                # Try to parse date in column B with multiple formats
                # Modify the formats as per your need
                date_obj = None
                for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%m/%d/%Y"):
                    try:
                        date_obj = datetime.strptime(value, fmt)
                        break
                    except ValueError:
                        continue
                if date_obj:
                    valid_rows.append(row)
            except Exception:
                continue
    return valid_rows

# Example use: replace "Your Google Sheet Name" as needed
# rows = get_rows_with_valid_date("Your Google Sheet Name")
# print(rows)
