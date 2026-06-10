import json
import redis


class RedisQueue:
    def __init__(self, redis_client: redis.Redis, queue_name: str):
        self._redis = redis_client
        self._queue_name = queue_name
        self._seen_set = f"{queue_name}:seen"

    def push(self, task: dict) -> bool:
        task_id = task.get("url") or task.get("id")
        if task_id is None:
            raise ValueError("Task must have 'url' or 'id' field")

        is_member = self._redis.sismember(self._seen_set, task_id)
        if is_member:
            return False

        self._redis.rpush(self._queue_name, json.dumps(task, ensure_ascii=False))
        self._redis.sadd(self._seen_set, task_id)
        return True

    def pop(self, block: bool = True, timeout: int = 0) -> dict | None:
        if block:
            result = self._redis.blpop(self._queue_name, timeout=timeout)
            if result is None:
                return None
            _, data = result
        else:
            data = self._redis.lpop(self._queue_name)
            if data is None:
                return None

        return json.loads(data)

    @property
    def size(self) -> int:
        return self._redis.llen(self._queue_name)

    def clear(self):
        self._redis.delete(self._queue_name, self._seen_set)
