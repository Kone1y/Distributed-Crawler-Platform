from dataclasses import dataclass, field
from datetime import datetime, timezone


@dataclass
class Product:
    name: str
    url: str
    source: str
    price: float
    original_price: float | None = None
    description: str = ""
    category: str = ""
    image_url: str = ""
    rating: float | None = None
    review_count: int = 0
    status: str = "pending"
    is_deleted: bool = False
    crawled_at: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )
    id: int | None = None

    @property
    def discount(self) -> float | None:
        if self.original_price and self.original_price > 0:
            return round(1 - self.price / self.original_price, 2)
        return None

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "url": self.url,
            "source": self.source,
            "price": self.price,
            "original_price": self.original_price,
            "discount": self.discount,
            "description": self.description,
            "category": self.category,
            "image_url": self.image_url,
            "rating": self.rating,
            "review_count": self.review_count,
            "status": self.status,
            "is_deleted": self.is_deleted,
            "crawled_at": self.crawled_at,
        }
