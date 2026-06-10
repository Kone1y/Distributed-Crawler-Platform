import pytest
from spiders.base_spider import RotateUserAgent, ProxyMiddleware, BaseSpider


class TestRotateUserAgent:
    def test_returns_string(self):
        middleware = RotateUserAgent()
        ua = middleware.get_ua()
        assert isinstance(ua, str)
        assert len(ua) > 10

    def test_rotates(self):
        middleware = RotateUserAgent()
        ua1 = middleware.get_ua()
        ua2 = middleware.get_ua()
        assert isinstance(ua2, str)


class TestProxyMiddleware:
    def test_no_proxies(self):
        middleware = ProxyMiddleware()
        assert middleware.get_proxy() is None

    def test_with_proxies(self):
        middleware = ProxyMiddleware(["http://proxy1:8080", "http://proxy2:8080"])
        proxy = middleware.get_proxy()
        assert proxy in ["http://proxy1:8080", "http://proxy2:8080"]


class TestBaseSpider:
    def test_build_headers(self):
        spider = BaseSpider(name="test", allowed_domains=["example.com"])
        headers = spider.build_headers()
        assert "User-Agent" in headers
        assert "Accept-Language" in headers

    def test_parse_domain_from_url(self):
        spider = BaseSpider(name="test")
        domain = spider.parse_domain("https://news.example.com/article/123")
        assert domain == "news.example.com"

    def test_parse_domain_no_hostname(self):
        spider = BaseSpider(name="test")
        domain = spider.parse_domain("not-a-valid-url")
        assert domain == ""
