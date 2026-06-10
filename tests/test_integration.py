class TestEndToEnd:
    def test_full_pipeline(self):
        from pipeline.cleaning import clean_article
        from pipeline.dedup import DedupChecker

        checker = DedupChecker()

        raw_data = {
            "title": "  <b>集成测试文章</b>  ",
            "url": "https://example.com/integration/1?utm_source=test",
            "source": "test_source",
            "content": "<p>这是集成测试的内容段落</p><script>evil()</script>",
            "author": "测试作者",
        }

        cleaned = clean_article(raw_data)
        assert cleaned["title"] == "集成测试文章"
        assert "<script>" not in cleaned["content"]
        assert cleaned["status"] == "clean"

        is_dup = checker.is_duplicate(cleaned["url"], cleaned["content"])
        assert is_dup is False

        is_dup_again = checker.is_duplicate(cleaned["url"])
        assert is_dup_again is True

    def test_multiple_articles_dedup(self):
        from pipeline.cleaning import clean_article
        from pipeline.dedup import DedupChecker

        checker = DedupChecker()
        articles = [
            {"title": f"文章 {i}", "url": f"https://example.com/a/{i}", "source": "test", "content": f"内容 {i}"}
            for i in range(100)
        ]

        unique_count = 0
        for a in articles:
            cleaned = clean_article(a)
            if not checker.is_duplicate(cleaned["url"], cleaned["content"]):
                unique_count += 1

        assert unique_count == 100

    def test_clean_then_store(self):
        from pipeline.cleaning import clean_article
        from pipeline.storage import ArticleStorage, SessionLocal
        from models.article import Article

        raw = {
            "title": "  清洗后入库测试  ",
            "url": "https://example.com/integration/store/1",
            "source": "test",
            "content": "   <p>测试内容入库</p>   ",
            "author": "  测试者  ",
        }

        cleaned = clean_article(raw)
        assert cleaned["status"] == "clean"

        session = SessionLocal()
        storage = ArticleStorage(session)
        article = Article(**{k: v for k, v in cleaned.items() if k in Article.__dataclass_fields__})
        saved = storage.save(article)
        assert saved.id is not None

        fetched = storage.get_by_url("https://example.com/integration/store/1")
        assert fetched is not None
        assert fetched.title == "清洗后入库测试"
        session.close()
