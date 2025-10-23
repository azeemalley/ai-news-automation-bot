# tools/sheets_logger_tool.py
import os
import json
from datetime import datetime
import requests
from crewai.tools import tool
from google.oauth2 import service_account
from google.auth.transport.requests import Request

@tool("Google Sheets Logger")
def sheets_logger_tool(headline: str, summary: str, url: str) -> str:
    """
    Log a news item to Google Sheet using direct HTTP (no gspread)
    """
    try:
        # Load service account credentials JSON from .env
        creds_json = os.getenv("GOOGLE_SHEETS_CREDENTIALS_JSON")
        if not creds_json:
            return "❌ Error: GOOGLE_SHEETS_CREDENTIALS_JSON not found in environment variables."
        
        creds_dict = json.loads(creds_json)
        credentials = service_account.Credentials.from_service_account_info(
            creds_dict,
            scopes=["https://www.googleapis.com/auth/spreadsheets"]
        )

        # Get access token
        auth_req = Request()
        credentials.refresh(auth_req)
        access_token = credentials.token

        # Spreadsheet ID
        spreadsheet_id = os.getenv("SPREADSHEET_ID")
        if not spreadsheet_id:
            return "❌ Error: SPREADSHEET_ID not found in environment variables."

        # Data to append
        values = [[
            datetime.now().strftime("%Y-%m-%d %H:%M"),
            headline,
            summary,
            url
        ]]

        # Make request to append row
        response = requests.post(
            f"https://sheets.googleapis.com/v4/spreadsheets/{spreadsheet_id}/values/Sheet1:append?valueInputOption=RAW",
            headers={"Authorization": f"Bearer {access_token}"},
            json={"values": values},
        )

        if response.status_code == 200:
            return "✅ Logged to Google Sheets"
        else:
            return f"❌ Error: {response.text}"

    except Exception as e:
        return f"❌ Exception: {str(e)}"
