"""Google Sheets exporter for VC data."""
import gspread
from google.oauth2.service_account import Credentials
import logging
from typing import List, Dict
import config
import pandas as pd
from datetime import datetime

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class SheetsExporter:
    """Export VC data to Google Sheets."""

    def __init__(self, credentials_file: str = None):
        """
        Initialize Google Sheets exporter.

        Args:
            credentials_file: Path to Google service account credentials JSON
        """
        self.credentials_file = credentials_file or config.GOOGLE_SHEETS_CREDENTIALS_FILE
        self.client = None
        self.spreadsheet = None

    def authenticate(self):
        """Authenticate with Google Sheets API."""
        try:
            logger.info("Authenticating with Google Sheets API...")
            scopes = [
                'https://www.googleapis.com/auth/spreadsheets',
                'https://www.googleapis.com/auth/drive'
            ]

            credentials = Credentials.from_service_account_file(
                self.credentials_file,
                scopes=scopes
            )

            self.client = gspread.authorize(credentials)
            logger.info("Successfully authenticated with Google Sheets API")
            return True

        except FileNotFoundError:
            logger.error(f"Credentials file not found: {self.credentials_file}")
            logger.error("Please download your Google Service Account credentials and save as credentials.json")
            return False
        except Exception as e:
            logger.error(f"Authentication failed: {e}")
            return False

    def create_or_open_spreadsheet(self, spreadsheet_name: str = None) -> bool:
        """
        Create a new spreadsheet or open existing one.

        Args:
            spreadsheet_name: Name of the spreadsheet

        Returns:
            True if successful, False otherwise
        """
        if not self.client:
            logger.error("Not authenticated. Call authenticate() first.")
            return False

        spreadsheet_name = spreadsheet_name or config.SPREADSHEET_NAME

        try:
            # Try to open existing spreadsheet
            self.spreadsheet = self.client.open(spreadsheet_name)
            logger.info(f"Opened existing spreadsheet: {spreadsheet_name}")
        except gspread.SpreadsheetNotFound:
            # Create new spreadsheet
            logger.info(f"Creating new spreadsheet: {spreadsheet_name}")
            self.spreadsheet = self.client.create(spreadsheet_name)
            logger.info(f"Created spreadsheet: {self.spreadsheet.url}")

        return True

    def export_to_sheet(self, vcs: List[Dict[str, str]], worksheet_name: str = None) -> bool:
        """
        Export VC data to Google Sheets.

        Args:
            vcs: List of VC dictionaries
            worksheet_name: Name of the worksheet (defaults to current date)

        Returns:
            True if successful, False otherwise
        """
        if not self.spreadsheet:
            logger.error("No spreadsheet opened. Call create_or_open_spreadsheet() first.")
            return False

        try:
            # Create worksheet name with timestamp if not provided
            if not worksheet_name:
                worksheet_name = f"VCs_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

            logger.info(f"Exporting {len(vcs)} VCs to worksheet: {worksheet_name}")

            # Convert to DataFrame for easier manipulation
            df = pd.DataFrame(vcs)

            # Ensure all required columns exist
            required_columns = ['name', 'country', 'description', 'linkedin']
            for col in required_columns:
                if col not in df.columns:
                    df[col] = ''

            # Reorder columns
            column_order = ['name', 'country', 'linkedin', 'description']
            df = df[column_order]

            # Create or update worksheet
            try:
                worksheet = self.spreadsheet.worksheet(worksheet_name)
                logger.info(f"Worksheet '{worksheet_name}' already exists, updating...")
            except gspread.WorksheetNotFound:
                worksheet = self.spreadsheet.add_worksheet(
                    title=worksheet_name,
                    rows=len(vcs) + 100,
                    cols=len(column_order)
                )
                logger.info(f"Created new worksheet: {worksheet_name}")

            # Clear existing content
            worksheet.clear()

            # Add headers with formatting
            headers = ['VC Name', 'Country', 'LinkedIn Profile', 'Description']
            worksheet.update('A1:D1', [headers])

            # Format headers
            worksheet.format('A1:D1', {
                'backgroundColor': {'red': 0.2, 'green': 0.2, 'blue': 0.8},
                'textFormat': {'bold': True, 'foregroundColor': {'red': 1, 'green': 1, 'blue': 1}},
                'horizontalAlignment': 'CENTER'
            })

            # Add data
            data = df.values.tolist()
            if data:
                worksheet.update(f'A2:D{len(data) + 1}', data)

            # Auto-resize columns
            worksheet.columns_auto_resize(0, len(column_order) - 1)

            # Freeze header row
            worksheet.freeze(rows=1)

            logger.info(f"Successfully exported {len(vcs)} VCs to Google Sheets")
            logger.info(f"Spreadsheet URL: {self.spreadsheet.url}")

            return True

        except Exception as e:
            logger.error(f"Failed to export to Google Sheets: {e}")
            return False

    def get_spreadsheet_url(self) -> str:
        """Get the URL of the current spreadsheet."""
        if self.spreadsheet:
            return self.spreadsheet.url
        return None

    def export_to_csv(self, vcs: List[Dict[str, str]], filename: str = "african_vcs.csv"):
        """
        Export VC data to CSV file as backup.

        Args:
            vcs: List of VC dictionaries
            filename: Output CSV filename
        """
        try:
            df = pd.DataFrame(vcs)

            # Ensure all required columns exist
            required_columns = ['name', 'country', 'description', 'linkedin']
            for col in required_columns:
                if col not in df.columns:
                    df[col] = ''

            # Reorder columns
            column_order = ['name', 'country', 'linkedin', 'description']
            df = df[column_order]

            # Rename columns for better readability
            df.columns = ['VC Name', 'Country', 'LinkedIn Profile', 'Description']

            # Save to CSV
            df.to_csv(filename, index=False, encoding='utf-8')
            logger.info(f"Exported data to CSV: {filename}")

        except Exception as e:
            logger.error(f"Failed to export to CSV: {e}")
