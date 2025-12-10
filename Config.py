import os
class Config:
    def __init__(self, logger, use_cached:bool, save_html:bool, cache_date:str):
        self.logger =  logger
        self.use_cached = use_cached
        self.save_html = save_html
        self.general_cache_dir = './cached_html'
        self.cache_path = self.general_cache_dir+'cache_'+cache_date

        if save_html and use_cached:
            logger.info(f'WARNING: save_html was disabled since it is mutually exclusive with use_cached')
            self.save_html = False

        if self.save_html:  # no need to create a dir if you arent saving anything
            try:
                os.mkdir(self.cache_path)
                logger.info(f'Created cache directory at {self.cache_path}')
            except OSError as e:
                logger.info(f'ERROR: Failed to create cache directory at {self.cache_path}: {e}')
                raise e

            #TODO many your logger.info should be logger.error
            # 3 hr 5 min on 20251209