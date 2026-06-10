from dataclasses import dataclass, field
from datetime import datetime, timezone


@dataclass
class Article:
    title: str
    url: str
    source: str
    content: str
    author: str = ""
    publish_time: str | None = None
    status: str = "pending"
    is_deleted: bool = False
    crawled_at: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )
    id: int | None = None

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "url": self.url,
            "source": self.source,
            "content": self.content,
            "author": self.author,
            "publish_time": self.publish_time,
            "status": self.status,
            "is_deleted": self.is_deleted,
            "crawled_at": self.crawled_at,
        }
