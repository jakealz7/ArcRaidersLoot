"""
Arc Raiders Wiki Loot Scraper
Fetches loot information from the Arc Raiders Wiki and creates LootItem objects
"""

from bs4 import BeautifulSoup
from typing import Dict, List, Optional, Tuple
from datetime import datetime
import logging
from LootItem import LootItem
import re
from FetchHtml import FetchHtml
from Config import Config

def main():
    use_cached = True # This will use the most recently cached version of your html results
    save_html = True # This will cache the web-gotten version of the html, mutually exclusive w/ use_cached

    # log
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )
    logger = logging.getLogger(__name__)
    cache_date = timestamp = datetime.now().isoformat().replace(':', '-')
    cfg = Config(logger, use_cached, save_html, cache_date)
    loot_page_url = 'https://arcraiders.wiki/wiki/Loot'

    loot_page_html = FetchHtml.overloaded_init(loot_page_url, cfg).get_html()
    #self.soup = BeautifulSoup(self.raw_html, 'html.parser') # use this for your souping

if __name__ == "__main__":
    main()