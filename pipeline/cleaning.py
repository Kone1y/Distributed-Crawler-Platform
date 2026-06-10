import re

MAX_CONTENT_LENGTH = 50000
MAX_TITLE_LENGTH = 500
DANGEROUS_TAGS = re.compile(r"<script[^>]*>.*?</script>", re.DOTALL | re.IGNORECASE)
HTML_TAG = re.compile(r"<[^>]+>")
WHITESPACE = re.compile(r"\s+")


def _strip_html(text: str) -> str:
    text = DANGEROUS_TAGS.sub("", text)
    text = HTML_TAG.sub("", text)
    return text.strip()


def clean_article(data: dict) -> dict:
    title = _strip_html(data.get("title", "")).strip()
    content = _strip_html(data.get("content", "")).strip()
    content = WHITESPACE.sub(" ", content)

    title = title[:MAX_TITLE_LENGTH]
    content = content[:MAX_CONTENT_LENGTH]

    status = "clean"
    if not title or not content:
        status = "invalid"

    return {
        **data,
        "title": title,
        "content": content,
        "author": data.get("author", "").strip(),
        "status": status,
    }


def clean_product(data: dict) -> dict:
    name = _strip_html(data.get("name", "")).strip()
    price = float(data.get("price", 0))
    if price < 0:
        price = 0.0

    original_price = data.get("original_price")
    if original_price is not None:
        original_price = float(original_price)
        if original_price <= 0:
            original_price = None

    rating = data.get("rating")
    if rating is not None:
        rating = float(rating)
        rating = max(0.0, min(5.0, rating))

    return {
        **data,
        "name": name[:MAX_TITLE_LENGTH],
        "price": round(price, 2),
        "original_price": round(original_price, 2) if original_price else None,
        "rating": round(rating, 1) if rating else None,
    }
