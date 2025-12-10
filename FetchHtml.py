import requests
import logging
from Config import Config
import re
import os
from datetime import datetime

class FetchHtml:
    def __init__(self, url:str, cfg:Config):
        self.url = url
        self.logger = cfg.logger
        self.use_cached = cfg.use_cached
        self.save_html = cfg.save_html
        self.cache_path = cfg.cache_path
        self.general_cache_dir = cfg.general_cache_dir
        self.raw_html = None
        self.scrape_errors = None

    @classmethod
    def overloaded_init(cls, url: str, cfg:Config): #should this be named factory or something
        if cfg.use_cached: # TODO have this read in from a specific json date?
            return cls.from_cached(url, cfg)
        else:
            return cls.from_web(url, cfg)

    @classmethod
    def from_web(cls, url:str, cfg:Config):
        fetch_html = cls(url, cfg)
        fetch_succeeded = fetch_html.fetch_html()
        if not fetch_succeeded:
            err = 'Failed to fetch loot page'
            fetch_html.logger.error(err)
            raise ValueError(err)
        if fetch_html.save_html:
            fetch_html.store_html()
        return fetch_html

    @classmethod
    def from_cached(cls, url: str, cfg: Config):
        fetch_html = cls(url, cfg)
        all_cache_dirs = [d for d in os.listdir(fetch_html.general_cache_dir) if os.path.isdir(os.path.join(fetch_html.general_cache_dir, d))]
        if not all_cache_dirs:
            err = f'No cached directories found: {fetch_html.general_cache_dir}'
            fetch_html.logger.error(err)
            raise FileNotFoundError(err)
        all_cache_dirs.sort(reverse=True)
        most_recent_directory = all_cache_dirs[0]
        file_path = f'{fetch_html.general_cache_dir}/{most_recent_directory}/{FetchHtml.get_fname(fetch_html.url)}'
        try:
            with open(file_path, "r",encoding='utf-8') as file:
                fetch_html.raw_html = file.read()
        except FileNotFoundError:
            fetch_html.logger.info(f"Error: The file '{file_path}' was not found.")
            raise FileNotFoundError(f'Cannot locate {file_path}')
        except IOError as e:
            print(f"An IOError occurred while trying to open {file_path}: {e}")

        return fetch_html

    def fetch_html(self) -> bool:
        if self.use_cached: # Do not harass the kind wiki owners! Use your local version
            # TODO Make this take the most recent version saved
            # TODO populate this!
            return True
        else: # Get raw HTML
            try:
                self.logger.info(f"Fetching {self.url}")
                response = requests.get(self.url, timeout=30)
                response.raise_for_status()
                self.raw_html = response.text
                self.logger.info("Page fetched successfully")
                self.store_html()
                return True

            except requests.RequestException as e:
                self.logger.error(f"Failed to fetch page: {e}")
                self.scrape_errors.append(f"Failed to fetch page: {e}")
                return False

    def get_html(self):
        return self.raw_html

    @staticmethod
    def get_fname(url:str) -> str:
        file_name = re.sub(r'.*[.][^/]*/', '', url)
        file_name = re.sub(r'/', '_', file_name) + '.html'
        return file_name

    def store_html(self):
        cache_loc = self.cache_path
        file_loc = f'{cache_loc}/{FetchHtml.get_fname(self.url)}'
        try:
            with open(file_loc,'w+',encoding='utf-8') as f:
                f.write(self.raw_html)
                self.logger.info(f"{file_loc} stored successfully")
        except IOError as e:
            self.logger.error(f"ERROR: Failed to store HTML: {e}")
            raise e
