#!/usr/bin/env python3
"""
African VC Scraper
Main script to scrape African VC firms and export to Google Sheets with LinkedIn profiles.
"""
import logging
import sys
import argparse
from vc_scraper import VCScraper
from linkedin_finder import LinkedInFinder
from sheets_exporter import SheetsExporter
import config

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler('vc_scraper.log')
    ]
)
logger = logging.getLogger(__name__)


def main():
    """Main execution function."""
    parser = argparse.ArgumentParser(description='Scrape African VCs and export to Google Sheets')
    parser.add_argument('--no-linkedin', action='store_true', help='Skip LinkedIn profile search')
    parser.add_argument('--csv-only', action='store_true', help='Export to CSV only, skip Google Sheets')
    parser.add_argument('--output', default='african_vcs.csv', help='CSV output filename')
    args = parser.parse_args()

    logger.info("=" * 80)
    logger.info("African VC Scraper Starting...")
    logger.info("=" * 80)

    try:
        # Step 1: Scrape VC firms
        logger.info("\n[1/3] Collecting African VC firms...")
        scraper = VCScraper()
        vcs = scraper.scrape_all_sources()

        if not vcs:
            logger.error("No VCs found. Exiting.")
            return

        logger.info(f"✓ Collected {len(vcs)} VC firms")

        # Step 2: Find LinkedIn profiles
        if not args.no_linkedin:
            logger.info("\n[2/3] Finding LinkedIn profiles...")
            linkedin_finder = LinkedInFinder()
            vcs = linkedin_finder.find_profiles_for_vcs(vcs)
            logger.info("✓ LinkedIn profile search completed")
        else:
            logger.info("\n[2/3] Skipping LinkedIn profile search (--no-linkedin flag)")
            for vc in vcs:
                if 'linkedin' not in vc:
                    vc['linkedin'] = ''

        # Step 3: Export to Google Sheets
        logger.info("\n[3/3] Exporting data...")

        # Always export to CSV as backup
        exporter = SheetsExporter()
        exporter.export_to_csv(vcs, args.output)

        if not args.csv_only:
            # Try to export to Google Sheets
            logger.info("Attempting to export to Google Sheets...")

            if exporter.authenticate():
                if exporter.create_or_open_spreadsheet():
                    if exporter.export_to_sheet(vcs):
                        logger.info(f"✓ Successfully exported to Google Sheets!")
                        logger.info(f"  Spreadsheet URL: {exporter.get_spreadsheet_url()}")
                    else:
                        logger.warning("Failed to export to Google Sheets, but CSV backup is available")
                else:
                    logger.warning("Failed to create/open spreadsheet, but CSV backup is available")
            else:
                logger.warning("Google Sheets authentication failed")
                logger.warning("Please set up credentials.json to enable Google Sheets export")
                logger.info("For now, you can use the CSV file: " + args.output)
        else:
            logger.info("✓ CSV export completed (--csv-only flag)")

        # Summary
        logger.info("\n" + "=" * 80)
        logger.info("SUMMARY")
        logger.info("=" * 80)
        logger.info(f"Total VCs collected: {len(vcs)}")

        if not args.no_linkedin:
            vcs_with_linkedin = sum(1 for vc in vcs if vc.get('linkedin') and vc['linkedin'] != 'Not found')
            logger.info(f"VCs with LinkedIn profiles: {vcs_with_linkedin}/{len(vcs)}")

        logger.info(f"CSV file: {args.output}")

        if not args.csv_only and exporter.get_spreadsheet_url():
            logger.info(f"Google Sheets: {exporter.get_spreadsheet_url()}")

        logger.info("=" * 80)
        logger.info("✓ Process completed successfully!")

    except KeyboardInterrupt:
        logger.info("\n\nProcess interrupted by user")
        sys.exit(1)
    except Exception as e:
        logger.error(f"An error occurred: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
