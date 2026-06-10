"""填充测试数据到数据库，用于前端看板展示"""
import random
import sys
from faker import Faker
from pipeline.storage import init_db, ArticleStorage, SessionLocal
from models.article import Article

fake = Faker("zh_CN")
SOURCES = ["新浪", "网易", "腾讯", "搜狐", "澎湃", "36氪", "虎嗅", "知乎"]


def seed_articles(count: int = 200):
    init_db()
    session = SessionLocal()
    storage = ArticleStorage(session)

    for i in range(count):
        article = Article(
            title=fake.sentence(nb_words=20),
            url=fake.url(),
            source=random.choice(SOURCES),
            content=fake.paragraph(nb_sentences=10),
            author=fake.name(),
            status=random.choice(["clean", "pending", "invalid"]),
        )
        try:
            storage.save(article)
        except Exception:
            session.rollback()

    print(f"[Seed] 填充 {count} 条文章数据完成")
    session.close()


if __name__ == "__main__":
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    seed_articles(count)
