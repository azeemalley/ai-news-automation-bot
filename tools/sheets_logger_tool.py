# sheets_logger_tool.py
import os
import json
from datetime import datetime
from crewai.tools import tool

 

from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build


@tool("Google Sheets Logger")
def sheets_logger_tool(headline: str, summary: str, url: str) -> str:
    """Log news to Google Sheet with timestamp."""
    creds_info = json.loads(os.getenv("GOOGLE_SHEETS_CREDENTIALS_JSON"))
    creds = Credentials.from_service_account_info(
        creds_info,
        scopes=["https://www.googleapis.com/auth/spreadsheets"]
    )
    service = build("sheets", "v4", credentials=creds)

    sheet_id = os.getenv("SPREADSHEET_ID")
    range_name = "Sheet1!A:D"

    values = [[
        datetime.now().strftime("%Y-%m-%d %H:%M"),
        headline,
        summary,
        url
    ]]

    body = {"values": values}
    service.spreadsheets().values().append(
        spreadsheetId=sheet_id,
        range=range_name,
        valueInputOption="RAW",
        insertDataOption="INSERT_ROWS",
        body=body
    ).execute()

    return "✅ Logged to Google Sheets"
