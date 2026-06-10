import pytest


@pytest.fixture(autouse=True)
def clear_tasks():
    import api.routes.tasks as tasks_mod
    tasks_mod._task_store.clear()
    yield
    tasks_mod._task_store.clear()


class TestTasksAPI:
    def test_create_task(self, client):
        resp = client.post(
            "/api/tasks",
            json={"spider": "news", "seed_urls": ["https://example.com"]},
        )
        assert resp.status_code == 200
        data = resp.get_json()
        assert data["task"]["spider"] == "news"
        assert len(data["task"]["seed_urls"]) == 1

    def test_list_tasks_empty(self, client):
        resp = client.get("/api/tasks")
        assert resp.status_code == 200
        data = resp.get_json()
        assert data["tasks"] == []

    def test_create_and_list(self, client):
        client.post("/api/tasks", json={"spider": "product", "seed_urls": ["https://shop.com"]})
        resp = client.get("/api/tasks")
        data = resp.get_json()
        assert len(data["tasks"]) == 1
        assert data["tasks"][0]["spider"] == "product"
