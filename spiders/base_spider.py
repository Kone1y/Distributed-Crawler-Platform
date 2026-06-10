import random
from urllib.parse import urlparse

import scrapy


USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2 Safari/605.1.15",
]


class RotateUserAgent:
    def get_ua(self) -> str:
        return random.choice(USER_AGENTS)


class ProxyMiddleware:
    def __init__(self, proxy_list: list[str] | None = None):
        self._proxies = proxy_list or []

    def get_proxy(self) -> str | None:
        if not self._proxies:
            return None
        return random.choice(self._proxies)


class BaseSpider(scrapy.Spider):
    ua_rotator = RotateUserAgent()

    custom_settings = {
        "CONCURRENT_REQUESTS": 16,
        "DOWNLOAD_DELAY": 1.0,
        "RETRY_TIMES": 3,
        "RETRY_HTTP_CODES": [500, 502, 503, 504, 408, 429],
        "COOKIES_ENABLED": False,
        "ROBOTSTXT_OBEY": True,
    }

    def build_headers(self) -> dict:
        return {
            "User-Agent": self.ua_rotator.get_ua(),
            "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        }

    def start_requests(self):
        for url in self.start_urls:
            yield scrapy.Request(
                url=url,
                headers=self.build_headers(),
                callback=self.parse,
                errback=self.errback,
            )

    def errback(self, failure):
        self.logger.warning(f"Request failed: {failure.request.url} - {failure.value}")

    @staticmethod
    def parse_domain(url: str) -> str:
        return urlparse(url).hostname or ""
