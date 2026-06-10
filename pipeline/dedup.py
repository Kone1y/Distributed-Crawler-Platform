import hashlib
from urllib.parse import urlparse, parse_qs, urlencode


class DedupChecker:
    def __init__(self):
        self._seen_urls: set[str] = set()
        self._seen_content: set[str] = set()

    def is_duplicate(self, url: str, content: str | None = None) -> bool:
        normalized = self._normalize_url(url)
        if normalized in self._seen_urls:
            return True

        if content:
            content_hash = hashlib.md5(content.encode()).hexdigest()
            if content_hash in self._seen_content:
                return True
            self._seen_content.add(content_hash)

        self._seen_urls.add(normalized)
        return False

    @staticmethod
    def _normalize_url(url: str) -> str:
        parsed = urlparse(url)
        qs = parse_qs(parsed.query, keep_blank_values=True)
        sorted_qs = dict(sorted(qs.items()))
        sorted_query = urlencode(sorted_qs, doseq=True) if sorted_qs else ""
        if sorted_query:
            return f"{parsed.scheme}://{parsed.netloc}{parsed.path}?{sorted_query}"
        return f"{parsed.scheme}://{parsed.netloc}{parsed.path}"
