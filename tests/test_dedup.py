import pytest
from pipeline.dedup import DedupChecker


class TestDedupChecker:
    def test_first_insert_passes(self):
        checker = DedupChecker()
        assert checker.is_duplicate("https://example.com/1") is False

    def test_second_insert_duplicates(self):
        checker = DedupChecker()
        checker.is_duplicate("https://example.com/1")
        assert checker.is_duplicate("https://example.com/1") is True

    def test_different_urls_not_duplicate(self):
        checker = DedupChecker()
        checker.is_duplicate("https://example.com/1")
        assert checker.is_duplicate("https://example.com/2") is False

    def test_normalizes_query_param_order(self):
        checker = DedupChecker()
        checker.is_duplicate("https://example.com/1?a=1&b=2")
        assert checker.is_duplicate("https://example.com/1?b=2&a=1") is True

    def test_content_based_dedup(self):
        checker = DedupChecker()
        checker.is_duplicate("https://a.com/1", content="相同的内容")
        assert checker.is_duplicate("https://b.com/2", content="相同的内容") is True

    def test_different_content_not_duplicate(self):
        checker = DedupChecker()
        checker.is_duplicate("https://a.com/1", content="内容A")
        assert checker.is_duplicate("https://b.com/2", content="内容B") is False
