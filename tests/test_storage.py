import pytest
from datetime import datetime, timezone
from models.article import Article
from models.product import Product
from pipeline.storage import init_db, ArticleStorage, SessionLocal


@pytest.fixture(scope="module", autouse=True)
def setup_db():
    init_db()
    yield
    session = SessionLocal()
    from pipeline.storage import Base, engine
    with engine.connect() as conn:
        for table in reversed(Base.metadata.sorted_tables):
            conn.execute(table.delete())
        conn.commit()
    session.close()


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


class TestArticleStorage:
    def test_insert_and_get_article(self):
        session = SessionLocal()
        storage = ArticleStorage(session)
        article = Article(
            title="存储测试",
            url="https://example.com/store/1",
            source="test",
            content="存储测试内容",
        )
        saved = storage.save(article)
        assert saved.id is not None

        fetched = storage.get_by_id(saved.id)
        assert fetched.title == "存储测试"
        assert fetched.url == "https://example.com/store/1"
        session.close()

    def test_get_by_url(self):
        session = SessionLocal()
        storage = ArticleStorage(session)
        article = Article(
            title="URL查询测试", url="https://unique.com/abc", source="test", content="内容"
        )
        storage.save(article)
        result = storage.get_by_url("https://unique.com/abc")
        assert result is not None
        assert result.title == "URL查询测试"
        session.close()

    def test_list_with_pagination(self):
        session = SessionLocal()
        storage = ArticleStorage(session)
        for i in range(15):
            storage.save(
                Article(
                    title=f"文章 {i}",
                    url=f"https://example.com/p/{i}",
                    source="test",
                    content=f"内容 {i}",
                )
            )
        page = storage.list_articles(page=1, per_page=10)
        assert len(page) == 10
        session.close()

    def test_count_by_source(self):
        session = SessionLocal()
        storage = ArticleStorage(session)
        for i in range(3):
            storage.save(
                Article(title=f"A{i}", url=f"https://a.com/{i}", source="source_a", content="c")
            )
        for i in range(5):
            storage.save(
                Article(title=f"B{i}", url=f"https://b.com/{i}", source="source_b", content="c")
            )
        stats = storage.count_by_source()
        assert stats["source_a"] == 3
        assert stats["source_b"] == 5
        session.close()
