"""Configuration management for VC scraper."""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Google Sheets Configuration
GOOGLE_SHEETS_CREDENTIALS_FILE = os.getenv('GOOGLE_SHEETS_CREDENTIALS_FILE', 'credentials.json')
SPREADSHEET_NAME = os.getenv('SPREADSHEET_NAME', 'African VCs List')

# LinkedIn Configuration
LINKEDIN_EMAIL = os.getenv('LINKEDIN_EMAIL', '')
LINKEDIN_PASSWORD = os.getenv('LINKEDIN_PASSWORD', '')

# Scraping Configuration
MAX_RETRIES = int(os.getenv('MAX_RETRIES', '3'))
REQUEST_TIMEOUT = int(os.getenv('REQUEST_TIMEOUT', '30'))
DELAY_BETWEEN_REQUESTS = int(os.getenv('DELAY_BETWEEN_REQUESTS', '2'))

# African countries for filtering
AFRICAN_COUNTRIES = [
    'Nigeria', 'South Africa', 'Kenya', 'Egypt', 'Ghana', 'Morocco',
    'Tunisia', 'Rwanda', 'Uganda', 'Tanzania', 'Ethiopia', 'Senegal',
    'Côte d\'Ivoire', 'Ivory Coast', 'Botswana', 'Mauritius', 'Zimbabwe',
    'Zambia', 'Angola', 'Mozambique', 'Cameroon', 'Algeria', 'Namibia',
    'Malawi', 'Madagascar', 'Mali', 'Burkina Faso', 'Benin', 'Togo',
    'Niger', 'Chad', 'Sudan', 'Libya', 'Gabon', 'Equatorial Guinea',
    'Congo', 'Democratic Republic of Congo', 'DRC', 'Somalia', 'Eritrea',
    'Djibouti', 'Burundi', 'Lesotho', 'Eswatini', 'Swaziland',
    'Sierra Leone', 'Liberia', 'Guinea', 'Gambia', 'Cape Verde',
    'São Tomé and Príncipe', 'Seychelles', 'Comoros', 'Mauritania',
    'Western Sahara', 'South Sudan'
]

# Data sources for VC information
DATA_SOURCES = {
    'crunchbase': 'https://www.crunchbase.com',
    'dealroom': 'https://dealroom.co',
    'africa_vcs': 'https://africanvc.com',
}
