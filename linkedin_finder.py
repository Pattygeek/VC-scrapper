"""LinkedIn profile finder for VC firms."""
import requests
from bs4 import BeautifulSoup
import time
import logging
from typing import Optional, Dict
import config
from urllib.parse import quote_plus

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class LinkedInFinder:
    """Find LinkedIn company profiles for VC firms."""

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })

    def find_linkedin_profile(self, vc_name: str, country: str = "") -> Optional[str]:
        """
        Find LinkedIn company profile URL for a VC firm.

        Args:
            vc_name: Name of the VC firm
            country: Country where the VC is based (optional)

        Returns:
            LinkedIn company profile URL or None
        """
        try:
            # Method 1: Google search for LinkedIn profile
            linkedin_url = self._search_via_google(vc_name, country)
            if linkedin_url:
                logger.info(f"Found LinkedIn profile for {vc_name}: {linkedin_url}")
                return linkedin_url

            # Method 2: Direct LinkedIn search (fallback)
            linkedin_url = self._construct_linkedin_url(vc_name)
            logger.info(f"Constructed potential LinkedIn URL for {vc_name}: {linkedin_url}")
            return linkedin_url

        except Exception as e:
            logger.error(f"Error finding LinkedIn profile for {vc_name}: {e}")
            return None

    def _search_via_google(self, vc_name: str, country: str) -> Optional[str]:
        """Search for LinkedIn profile via Google."""
        try:
            # Construct Google search query
            search_query = f"{vc_name} {country} venture capital site:linkedin.com/company"
            encoded_query = quote_plus(search_query)
            search_url = f"https://www.google.com/search?q={encoded_query}"

            # Make request
            response = self.session.get(search_url, timeout=config.REQUEST_TIMEOUT)
            time.sleep(config.DELAY_BETWEEN_REQUESTS)

            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')

                # Find LinkedIn URLs in search results
                for link in soup.find_all('a', href=True):
                    href = link['href']
                    if 'linkedin.com/company/' in href and '/url?q=' in href:
                        # Extract actual LinkedIn URL from Google redirect
                        start = href.find('/url?q=') + 7
                        end = href.find('&', start)
                        if end != -1:
                            linkedin_url = href[start:end]
                        else:
                            linkedin_url = href[start:]

                        # Validate and clean URL
                        if 'linkedin.com/company/' in linkedin_url:
                            # Remove any tracking parameters
                            if '&' in linkedin_url:
                                linkedin_url = linkedin_url[:linkedin_url.find('&')]
                            return linkedin_url

        except Exception as e:
            logger.debug(f"Google search failed for {vc_name}: {e}")

        return None

    def _construct_linkedin_url(self, vc_name: str) -> str:
        """
        Construct a potential LinkedIn URL from VC name.
        This creates a URL that might exist based on common LinkedIn URL patterns.
        """
        # Clean and format name for LinkedIn URL
        clean_name = vc_name.lower()
        clean_name = clean_name.replace(' ', '-')
        clean_name = clean_name.replace('&', 'and')
        clean_name = clean_name.replace('.', '')
        clean_name = clean_name.replace(',', '')
        clean_name = clean_name.replace('\'', '')

        # Remove common suffixes
        suffixes_to_remove = ['-ventures', '-capital', '-partners', '-investments', '-vc']
        base_name = clean_name
        for suffix in suffixes_to_remove:
            if clean_name.endswith(suffix):
                base_name = clean_name[:-len(suffix)]
                break

        # Construct URL - try the most common pattern
        linkedin_url = f"https://www.linkedin.com/company/{clean_name}"

        return linkedin_url

    def find_profiles_for_vcs(self, vcs: list) -> list:
        """
        Find LinkedIn profiles for a list of VCs.

        Args:
            vcs: List of VC dictionaries

        Returns:
            Updated list of VCs with LinkedIn profiles
        """
        logger.info(f"Finding LinkedIn profiles for {len(vcs)} VCs...")

        for i, vc in enumerate(vcs):
            logger.info(f"Processing {i+1}/{len(vcs)}: {vc['name']}")

            if 'linkedin' not in vc or not vc.get('linkedin'):
                country = vc.get('country', '')
                linkedin_url = self.find_linkedin_profile(vc['name'], country)
                vc['linkedin'] = linkedin_url if linkedin_url else "Not found"

            # Rate limiting
            time.sleep(config.DELAY_BETWEEN_REQUESTS)

        logger.info("LinkedIn profile search completed")
        return vcs

    def verify_linkedin_url(self, url: str) -> bool:
        """
        Verify if a LinkedIn URL is valid (returns 200).
        Note: This might be blocked by LinkedIn's anti-scraping measures.
        """
        try:
            response = self.session.head(url, timeout=config.REQUEST_TIMEOUT, allow_redirects=True)
            return response.status_code == 200
        except:
            return False
