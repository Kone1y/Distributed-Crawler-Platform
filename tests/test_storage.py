from datetime import datetime, timezone
from models.article import Article
from models.product import Product


class TestArticleModel:
    def test_create_article_with_required_fields(self):
        article = Article(
            title="测试标题",
            url="https://example.com/article/1",
            source="test_source",
            content="测试内容正文",
        )
        assert article.title == "测试标题"
        assert article.url == "https://example.com/article/1"
        assert article.source == "test_source"
        assert article.content == "测试内容正文"

    def test_article_defaults(self):
        article = Article(
            title="测试",
            url="https://example.com/1",
            source="test",
            content="内容",
        )
        assert article.status == "pending"
        assert article.is_deleted is False
        assert article.crawled_at is not None

    def test_article_to_dict(self):
        article = Article(
            title="标题",
            url="https://example.com/1",
            source="test",
            content="内容",
        )
        d = article.to_dict()
        assert "title" in d
        assert "url" in d
        assert d["status"] == "pending"


class TestProductModel:
    def test_create_product_with_required_fields(self):
        product = Product(
            name="测试商品",
            url="https://example.com/product/1",
            source="test_source",
            price=99.9,
        )
        assert product.name == "测试商品"
        assert product.price == 99.9

    def test_product_discount(self):
        product = Product(
            name="打折商品",
            url="https://example.com/p/1",
            source="test",
            price=80.0,
            original_price=100.0,
        )
        assert product.discount == 0.2

    def test_product_discount_no_original(self):
        product = Product(
            name="无原价商品",
            url="https://example.com/p/2",
            source="test",
            price=50.0,
        )
        assert product.discount is None

    def test_product_to_dict(self):
        product = Product(
            name="商品",
            url="https://example.com/p/3",
            source="test",
            price=10.0,
            original_price=20.0,
        )
        d = product.to_dict()
        assert "discount" in d
        assert d["discount"] == 0.5
