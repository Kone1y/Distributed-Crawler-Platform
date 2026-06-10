import pytest
import redis


@pytest.fixture
def redis_client():
    client = redis.Redis(host="localhost", port=6379, db=14, decode_responses=True)
    client.flushdb()
    yield client
    client.flushdb()
    client.close()


class TestTaskScheduler:
    def test_enqueue_seed_urls(self, redis_client):
        from scheduler.task_scheduler import TaskScheduler

        scheduler = TaskScheduler(redis_client)
        seeds = [
            {"url": "https://news.example.com", "spider": "news"},
            {"url": "https://news.example.com/tech", "spider": "news"},
        ]
        count = scheduler.enqueue(seeds)
        assert count == 2

    def test_enqueue_dedup_across_schedulers(self, redis_client):
        from scheduler.task_scheduler import TaskScheduler

        s1 = TaskScheduler(redis_client)
        s2 = TaskScheduler(redis_client)
        s1.enqueue([{"url": "https://same.com", "spider": "news"}])
        count = s2.enqueue([{"url": "https://same.com", "spider": "news"}])
        assert count == 0

    def test_get_pending_count(self, redis_client):
        from scheduler.task_scheduler import TaskScheduler

        scheduler = TaskScheduler(redis_client)
        scheduler.enqueue([{"url": f"https://a.com/{i}", "spider": "news"} for i in range(5)])
        assert scheduler.pending_count("news") == 5

    def test_dequeue(self, redis_client):
        from scheduler.task_scheduler import TaskScheduler

        scheduler = TaskScheduler(redis_client)
        scheduler.enqueue([{"url": "https://b.com/1", "spider": "news"}])
        task = scheduler.dequeue("news")
        assert task["url"] == "https://b.com/1"
        assert scheduler.pending_count("news") == 0
