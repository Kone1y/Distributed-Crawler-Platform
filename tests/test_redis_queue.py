import pytest
import redis


@pytest.fixture
def redis_client():
    client = redis.Redis(host="localhost", port=6379, db=15, decode_responses=True)
    client.flushdb()
    yield client
    client.flushdb()
    client.close()


class TestRedisQueue:
    def test_push_and_pop(self, redis_client):
        from scheduler.redis_queue import RedisQueue

        q = RedisQueue(redis_client, "test_queue")
        q.push({"url": "https://example.com/1", "spider": "news"})
        result = q.pop(block=False)
        assert result["url"] == "https://example.com/1"
        assert result["spider"] == "news"

    def test_pop_empty_queue(self, redis_client):
        from scheduler.redis_queue import RedisQueue

        q = RedisQueue(redis_client, "test_empty")
        result = q.pop(block=False)
        assert result is None

    def test_size_tracking(self, redis_client):
        from scheduler.redis_queue import RedisQueue

        q = RedisQueue(redis_client, "test_size")
        q.push({"url": "https://a.com/1"})
        q.push({"url": "https://a.com/2"})
        q.push({"url": "https://a.com/3"})
        assert q.size == 3
        q.pop()
        assert q.size == 2

    def test_dedup_set(self, redis_client):
        from scheduler.redis_queue import RedisQueue

        q = RedisQueue(redis_client, "test_dedup")
        q.push({"url": "https://unique.com/1"})
        dup = q.push({"url": "https://unique.com/1"})
        assert dup is False
        assert q.size == 1
