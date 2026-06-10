from scheduler.redis_queue import RedisQueue


class TaskScheduler:
    QUEUE_PREFIX = "crawler:queue"

    def __init__(self, redis_client):
        self._redis = redis_client
        self._queues: dict[str, RedisQueue] = {}

    def _get_queue(self, spider_name: str) -> RedisQueue:
        if spider_name not in self._queues:
            name = f"{self.QUEUE_PREFIX}:{spider_name}"
            self._queues[spider_name] = RedisQueue(self._redis, name)
        return self._queues[spider_name]

    def enqueue(self, tasks: list[dict]) -> int:
        count = 0
        for task in tasks:
            spider = task["spider"]
            queue = self._get_queue(spider)
            if queue.push(task):
                count += 1
        return count

    def dequeue(self, spider_name: str) -> dict | None:
        queue = self._get_queue(spider_name)
        return queue.pop(block=False)

    def pending_count(self, spider_name: str) -> int:
        queue = self._get_queue(spider_name)
        return queue.size
