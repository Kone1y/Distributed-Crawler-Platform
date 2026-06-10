import pytest
from pipeline.cleaning import clean_article, clean_product


class TestCleanArticle:
    def test_strips_whitespace(self):
        data = {"title": "  标题  ", "content": "  正文内容  "}
        result = clean_article(data)
        assert result["title"] == "标题"
        assert result["content"] == "正文内容"

    def test_normalizes_empty_content(self):
        data = {"title": "标题", "content": "   ", "url": "https://example.com/1"}
        result = clean_article(data)
        assert result["content"] == ""
        assert result["status"] == "invalid"

    def test_removes_html_tags(self):
        data = {"title": "<b>加粗标题</b>", "content": "<p>段落</p><script>alert(1)</script>"}
        result = clean_article(data)
        assert "加粗标题" in result["title"]
        assert "<script>" not in result["content"]
        assert "alert(1)" not in result["content"]

    def test_truncates_long_content(self):
        long_text = "测试" * 50000
        data = {"title": "标题", "content": long_text}
        result = clean_article(data)
        assert len(result["content"]) <= 50000


class TestCleanProduct:
    def test_normalizes_price(self):
        data = {"price": 99.9, "name": "商品"}
        result = clean_product(data)
        assert result["price"] == 99.9

    def test_negative_price_to_zero(self):
        data = {"price": -10.0, "name": "异常商品"}
        result = clean_product(data)
        assert result["price"] == 0.0

    def test_clamps_rating(self):
        data = {"price": 10.0, "name": "商品", "rating": 8.0}
        result = clean_product(data)
        assert result["rating"] == 5.0

    def test_rounds_price(self):
        data = {"price": 99.999, "name": "商品"}
        result = clean_product(data)
        assert result["price"] == 100.0

    def test_discount_calculation(self):
        data = {"price": 80.0, "name": "商品", "original_price": 100.0}
        result = clean_product(data)
        assert result["original_price"] == 100.0
