import os
import gspread
from oauth2client.service_account import ServiceAccountCredentials

def add_to_google_sheet(data):
    scope = [
        "https://spreadsheets.google.com/feeds",
        "https://www.googleapis.com/auth/drive"
    ]

    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    creds_path = os.path.join(BASE_DIR, 'credentials.json')

    creds = ServiceAccountCredentials.from_json_keyfile_name(creds_path, scope)
    client = gspread.authorize(creds)

    sheet = client.open("PortfolioLeads").sheet1
    sheet.append_row([data['name'], data['email'], data['message']])
