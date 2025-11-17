"""Main VC scraper module for collecting African VC firms."""
import requests
from bs4 import BeautifulSoup
import time
import logging
from typing import List, Dict, Optional
import config

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class VCScraper:
    """Scraper for collecting African VC information."""

    def __init__(self):
        self.vcs = []
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })

    def scrape_all_sources(self) -> List[Dict[str, str]]:
        """Scrape VCs from all available sources."""
        logger.info("Starting VC scraping from multiple sources...")

        # Add manual curated list of known African VCs
        self.vcs.extend(self.get_curated_african_vcs())

        # Try scraping from various sources
        try:
            self.scrape_african_vc_website()
        except Exception as e:
            logger.error(f"Error scraping African VC website: {e}")

        # Remove duplicates based on name
        unique_vcs = {vc['name']: vc for vc in self.vcs}
        self.vcs = list(unique_vcs.values())

        logger.info(f"Total VCs collected: {len(self.vcs)}")
        return self.vcs

    def get_curated_african_vcs(self) -> List[Dict[str, str]]:
        """Return a curated list of prominent African VCs."""
        logger.info("Loading curated list of African VCs...")

        curated_vcs = [
            {"name": "TLcom Capital", "country": "Kenya", "description": "Early-stage VC focused on Sub-Saharan Africa"},
            {"name": "Partech Africa", "country": "Kenya", "description": "Pan-African VC fund"},
            {"name": "4DX Ventures", "country": "South Africa", "description": "Early-stage VC in Africa"},
            {"name": "Alitheia Capital", "country": "Nigeria", "description": "Private equity and VC firm"},
            {"name": "Launch Africa Ventures", "country": "South Africa", "description": "Pan-African VC fund"},
            {"name": "Ventures Platform", "country": "Nigeria", "description": "Early-stage VC firm"},
            {"name": "Novastar Ventures", "country": "Kenya", "description": "Early-stage VC for East Africa"},
            {"name": "E3 Capital", "country": "Egypt", "description": "Early-stage VC in MENA"},
            {"name": "Flat6Labs", "country": "Egypt", "description": "MENA-focused seed and early stage VC"},
            {"name": "Sawari Ventures", "country": "Egypt", "description": "North Africa VC fund"},
            {"name": "Algebra Ventures", "country": "Egypt", "description": "Egypt-focused VC"},
            {"name": "Kepple Africa Ventures", "country": "South Africa", "description": "Pan-African early-stage VC"},
            {"name": "Consonance Investment Managers", "country": "South Africa", "description": "Private equity firm"},
            {"name": "Knife Capital", "country": "South Africa", "description": "Early-stage VC"},
            {"name": "Savannah Fund", "country": "Kenya", "description": "Pan-African seed fund"},
            {"name": "CRE Venture Capital", "country": "South Africa", "description": "Early-stage technology VC"},
            {"name": "Enza Capital", "country": "Kenya", "description": "Pan-African tech VC"},
            {"name": "Lateral Capital", "country": "Kenya", "description": "Nairobi-based VC"},
            {"name": "Olduvai Gorge Ventures", "country": "Kenya", "description": "Early-stage African VC"},
            {"name": "Verod Capital Management", "country": "Nigeria", "description": "West African PE/VC firm"},
            {"name": "EchoVC Partners", "country": "Nigeria", "description": "Pan-African VC"},
            {"name": "Future Africa", "country": "Nigeria", "description": "Community of investors backing African startups"},
            {"name": "LoftyInc Capital Management", "country": "Nigeria", "description": "Early-stage VC"},
            {"name": "GreenHouse Capital", "country": "Nigeria", "description": "Early-stage VC"},
            {"name": "Microtraction", "country": "Nigeria", "description": "Pre-seed fund"},
            {"name": "Omidyar Network", "country": "South Africa", "description": "Impact investment firm"},
            {"name": "Atlantica Ventures", "country": "Morocco", "description": "Morocco-focused VC"},
            {"name": "AfricInvest", "country": "Tunisia", "description": "Pan-African PE/VC"},
            {"name": "Capria Ventures", "country": "Kenya", "description": "Emerging markets VC"},
            {"name": "DOB Equity", "country": "Kenya", "description": "Pan-African PE firm"},
            {"name": "Goodwell Investments", "country": "Kenya", "description": "Impact investor in Africa"},
            {"name": "Injaro Investments", "country": "Nigeria", "description": "Agriculture-focused VC"},
            {"name": "LeapFrog Investments", "country": "Kenya", "description": "Emerging markets VC"},
            {"name": "Newtown Partners", "country": "South Africa", "description": "Growth equity firm"},
            {"name": "Vantage Capital", "country": "South Africa", "description": "Mezzanine finance provider"},
            {"name": "HAVAÍC", "country": "Rwanda", "description": "Rwanda-based VC"},
            {"name": "Katapult", "country": "Rwanda", "description": "Impact VC"},
            {"name": "Norrsken22", "country": "Rwanda", "description": "East Africa-focused VC"},
            {"name": "Accion Venture Lab", "country": "Nigeria", "description": "Fintech-focused VC"},
            {"name": "Golden Palm Investments", "country": "Ghana", "description": "West Africa PE/VC"},
            {"name": "Oui Capital", "country": "Nigeria", "description": "Pre-seed and seed fund"},
            {"name": "Jaza Rift Ventures", "country": "Kenya", "description": "East Africa early-stage VC"},
            {"name": "P1 Ventures", "country": "South Africa", "description": "South Africa-based VC"},
            {"name": "Cliff Capital", "country": "Ghana", "description": "West Africa-focused VC"},
            {"name": "AAIC Investment", "country": "Ethiopia", "description": "Ethiopia-based investment firm"},
            {"name": "Blue Haven Initiative", "country": "Kenya", "description": "Impact investment fund"},
            {"name": "Chandaria Capital", "country": "Kenya", "description": "Kenya-based VC"},
            {"name": "Seedstars Africa Ventures", "country": "Kenya", "description": "Emerging markets VC"},
            {"name": "Breyer Capital", "country": "Nigeria", "description": "Global VC with Africa focus"},
            {"name": "MacroHealth Capital Partners", "country": "South Africa", "description": "Healthcare-focused VC"},
        ]

        return curated_vcs

    def scrape_african_vc_website(self):
        """Scrape African VC directories and listings."""
        logger.info("Attempting to scrape additional VC sources...")

        # This is a placeholder for actual web scraping
        # You can add specific scraping logic for various VC directories
        # For now, we'll rely on the curated list
        pass

    def make_request(self, url: str, retries: int = None) -> Optional[BeautifulSoup]:
        """Make HTTP request with retry logic."""
        if retries is None:
            retries = config.MAX_RETRIES

        for attempt in range(retries):
            try:
                response = self.session.get(url, timeout=config.REQUEST_TIMEOUT)
                response.raise_for_status()
                time.sleep(config.DELAY_BETWEEN_REQUESTS)
                return BeautifulSoup(response.content, 'html.parser')
            except Exception as e:
                logger.warning(f"Attempt {attempt + 1}/{retries} failed for {url}: {e}")
                if attempt < retries - 1:
                    time.sleep(2 ** attempt)
                else:
                    logger.error(f"Failed to fetch {url} after {retries} attempts")
                    return None

    def get_vcs(self) -> List[Dict[str, str]]:
        """Return collected VCs."""
        return self.vcs
