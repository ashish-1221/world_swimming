import scrapy
from datetime import datetime
import os
import logging
import logging.config


class OlympicSpider(scrapy.Spider):
    name = "olympic"
    allowed_domains = ["www.worldaquatics.com"]
    start_urls = [
        "https://www.worldaquatics.com/competitions/2943/olympic-games-paris-2024/results?disciplines=&event=f4a7ea40-3136-4687-a43b-91344071a74d",
        "https://www.worldaquatics.com/competitions/5/olympic-games-tokyo-2020/results?disciplines=",
        "https://www.worldaquatics.com/competitions/262/olympic-games-rio-2016/results?disciplines=",
    ]

    output_dir = "results_for_olympic"

    run_id: str
    base_log_dir: str
    info_log_dir: str
    err_log_dir: str
    fail_log_dir: str

    @classmethod
    def from_crawler(cls, crawler, *args, **kwargs):
        spider = super().from_crawler(crawler, *args, **kwargs)

        spider.run_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        spider.base_log_dir = f"logs/{spider.name}"
        spider.info_log_dir = f"{spider.base_log_dir}/info_log"
        spider.err_log_dir = f"{spider.base_log_dir}/err_log"
        spider.fail_log_dir = f"{spider.base_log_dir}/fail_log"

        os.makedirs(spider.output_dir, exist_ok=True)
        os.makedirs(spider.info_log_dir, exist_ok=True)
        os.makedirs(spider.err_log_dir, exist_ok=True)
        os.makedirs(spider.fail_log_dir, exist_ok=True)

        logging.config.dictConfig(
            {
                "version": 1,
                "disable_existing_loggers": False,
                "formatters": {
                    "standard": {
                        "format": "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
                    }
                },
                "handlers": {
                    "info_file": {
                        "class": "logging.FileHandler",
                        "filename": f"{spider.info_log_fir}/info_{spider.run_id}.log",
                        "formatter": "standard",
                        "level": "INFO",
                    },
                    "error_file": {
                        "class": "logging.FileHandler",
                        "filename": f"{spider.err_log_fir}/info_{spider.run_id}.log",
                        "formatter": "standard",
                        "level": "ERROR",
                    },
                    "console": {
                        "class": "logging.StreamHandler",
                        "formatter": "standard",
                        "level": "INFO",
                    },
                },
                "root": {
                    "handlers": ["console", "info_file", "error_file"],
                    "level": "INFO",
                },
            }
        )

    def parse(self, response):
        for url in self.start_urls:
            print(f"Scraping URL: {url}")
