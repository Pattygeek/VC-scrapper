# African VC Scraper

A Python-based web scraper that collects information about Venture Capital firms operating in Africa, finds their LinkedIn company profiles, and exports the data to Google Sheets.

## Features

- Scrapes information about 50+ prominent African VC firms
- Automatically finds LinkedIn company profiles
- Exports data to Google Sheets with formatting
- CSV export as backup
- Configurable scraping parameters
- Retry logic for robust scraping
- Detailed logging

## Prerequisites

- Python 3.8 or higher
- Google Cloud Platform account (for Google Sheets integration)
- pip (Python package manager)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd VC-scrapper
```

2. Create and activate a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Google Sheets Setup

To export data to Google Sheets, you need to set up Google API credentials:

### Step 1: Create a Google Cloud Project

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select an existing one
3. Enable the Google Sheets API and Google Drive API:
   - Navigate to "APIs & Services" > "Library"
   - Search for "Google Sheets API" and enable it
   - Search for "Google Drive API" and enable it

### Step 2: Create Service Account Credentials

1. Go to "APIs & Services" > "Credentials"
2. Click "Create Credentials" > "Service Account"
3. Fill in the service account details and click "Create"
4. Grant the service account the "Editor" role
5. Click "Done"
6. Click on the created service account
7. Go to "Keys" tab > "Add Key" > "Create New Key"
8. Choose "JSON" format and download the file
9. Rename the downloaded file to `credentials.json` and place it in the project root directory

### Step 3: Share Your Google Sheet (if using existing sheet)

If you want to use an existing Google Sheet:
1. Open the `credentials.json` file
2. Copy the `client_email` value
3. Share your Google Sheet with this email address (give it Editor access)

## Configuration

1. Copy the example environment file:
```bash
cp .env.example .env
```

2. Edit `.env` to configure settings (optional):
```env
GOOGLE_SHEETS_CREDENTIALS_FILE=credentials.json
SPREADSHEET_NAME=African VCs List
MAX_RETRIES=3
REQUEST_TIMEOUT=30
DELAY_BETWEEN_REQUESTS=2
```

## Usage

### Basic Usage

Run the scraper with default settings (scrapes VCs, finds LinkedIn profiles, exports to Google Sheets):

```bash
python main.py
```

### Command-Line Options

- **Skip LinkedIn search** (faster, but won't include LinkedIn profiles):
```bash
python main.py --no-linkedin
```

- **Export to CSV only** (skip Google Sheets):
```bash
python main.py --csv-only
```

- **Specify CSV output filename**:
```bash
python main.py --output my_vcs.csv
```

- **Combine options**:
```bash
python main.py --no-linkedin --csv-only --output african_vcs_2024.csv
```

### Expected Output

The scraper will:
1. Collect VC firm information from curated sources
2. Search for LinkedIn company profiles for each VC
3. Export data to both CSV and Google Sheets (if configured)
4. Display a summary of results

**Output includes:**
- VC Name
- Country
- LinkedIn Profile URL
- Description

## Data Sources

The scraper includes a curated list of 50+ prominent African VC firms, including:

- **East Africa**: TLcom Capital, Novastar Ventures, Savannah Fund, etc.
- **West Africa**: Ventures Platform, EchoVC Partners, Future Africa, etc.
- **South Africa**: 4DX Ventures, Launch Africa Ventures, Knife Capital, etc.
- **North Africa**: Flat6Labs, Sawari Ventures, Algebra Ventures, etc.
- **Pan-African**: Partech Africa, AfricInvest, Kepple Africa Ventures, etc.

## Project Structure

```
VC-scrapper/
├── main.py                 # Main execution script
├── vc_scraper.py          # VC data scraping logic
├── linkedin_finder.py     # LinkedIn profile finder
├── sheets_exporter.py     # Google Sheets export functionality
├── config.py              # Configuration management
├── requirements.txt       # Python dependencies
├── .env.example          # Example environment variables
├── .gitignore            # Git ignore rules
└── README.md             # This file
```

## Troubleshooting

### Google Sheets Authentication Error

If you get an authentication error:
1. Verify `credentials.json` is in the project root directory
2. Make sure the Google Sheets API and Drive API are enabled
3. Check that the service account has the correct permissions

### LinkedIn Profiles Not Found

LinkedIn profile search uses Google search and URL construction:
- Some profiles may not be found automatically
- Rate limiting may affect results
- You can manually verify and update URLs in the spreadsheet

### Rate Limiting / Blocked Requests

If you're getting blocked:
1. Increase `DELAY_BETWEEN_REQUESTS` in `.env` (e.g., to 5 seconds)
2. Reduce the number of VCs being scraped
3. Use a VPN or proxy if necessary

### CSV vs Google Sheets

If Google Sheets export fails, the data will always be saved to CSV as a backup. You can:
1. Fix the Google Sheets configuration
2. Manually import the CSV to Google Sheets
3. Use the CSV file directly

## Extending the Scraper

### Adding More VCs

Edit `vc_scraper.py` and add entries to the `curated_vcs` list in the `get_curated_african_vcs()` method:

```python
{"name": "VC Name", "country": "Country", "description": "Description"},
```

### Adding Custom Scraping Sources

Implement additional scraping methods in `vc_scraper.py`:

```python
def scrape_custom_source(self):
    # Your scraping logic here
    pass
```

Then call it in the `scrape_all_sources()` method.

## Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## Known Limitations

- LinkedIn profile finding is best-effort and may not find all profiles
- Some VCs may have multiple entities or regional offices
- Scraping depends on external websites which may change structure
- Google search-based LinkedIn discovery may be rate-limited

## License

MIT License - feel free to use and modify as needed.

## Disclaimer

This tool is for research and informational purposes. Please:
- Respect website terms of service
- Use reasonable rate limiting
- Don't overload servers with requests
- Verify data accuracy independently
- Comply with data privacy regulations

## Support

For issues, questions, or contributions, please open an issue on GitHub.

---

**Happy Scraping!** 🚀
