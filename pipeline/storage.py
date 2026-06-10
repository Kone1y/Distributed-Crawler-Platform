from datetime import datetime, timezone

from sqlalchemy import create_engine, Column, Integer, String, Text, Float, Boolean, func
from sqlalchemy.orm import declarative_base, sessionmaker, Session

from config.settings import POSTGRES_URL

Base = declarative_base()


class ArticleRow(Base):
    __tablename__ = "articles"

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(500), nullable=False)
    url = Column(String(1000), unique=True, nullable=False)
    source = Column(String(200), nullable=False, index=True)
    content = Column(Text, default="")
    author = Column(String(200), default="")
    publish_time = Column(String(100), default="")
    status = Column(String(50), default="pending", index=True)
    is_deleted = Column(Boolean, default=False)
    crawled_at = Column(String(100), default=lambda: datetime.now(timezone.utc).isoformat())


class ProductRow(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(500), nullable=False)
    url = Column(String(1000), unique=True, nullable=False)
    source = Column(String(200), nullable=False, index=True)
    price = Column(Float, default=0.0)
    original_price = Column(Float, nullable=True)
    description = Column(Text, default="")
    category = Column(String(200), default="")
    image_url = Column(String(1000), default="")
    rating = Column(Float, nullable=True)
    review_count = Column(Integer, default=0)
    status = Column(String(50), default="pending", index=True)
    is_deleted = Column(Boolean, default=False)
    crawled_at = Column(String(100), default=lambda: datetime.now(timezone.utc).isoformat())


engine = create_engine(POSTGRES_URL, pool_size=10, max_overflow=20)
SessionLocal = sessionmaker(bind=engine)


def init_db():
    Base.metadata.create_all(bind=engine)


class ArticleStorage:
    def __init__(self, session: Session):
        self._session = session

    def save(self, article) -> "ArticleRow":
        row = ArticleRow(
            title=article.title,
            url=article.url,
            source=article.source,
            content=article.content,
            author=article.author,
            publish_time=article.publish_time,
            status=article.status,
        )
        self._session.add(row)
        self._session.commit()
        article.id = row.id
        return article

    def get_by_id(self, article_id: int) -> ArticleRow | None:
        return self._session.query(ArticleRow).filter(ArticleRow.id == article_id).first()

    def get_by_url(self, url: str) -> ArticleRow | None:
        return self._session.query(ArticleRow).filter(ArticleRow.url == url).first()

    def list_articles(self, page: int = 1, per_page: int = 20) -> list[ArticleRow]:
        offset = (page - 1) * per_page
        return (
            self._session.query(ArticleRow)
            .filter(ArticleRow.is_deleted == False)
            .order_by(ArticleRow.id.desc())
            .offset(offset)
            .limit(per_page)
            .all()
        )

    def count_by_source(self) -> dict[str, int]:
        rows = (
            self._session.query(ArticleRow.source, func.count(ArticleRow.id))
            .filter(ArticleRow.is_deleted == False)
            .group_by(ArticleRow.source)
            .all()
        )
        return {source: count for source, count in rows}
