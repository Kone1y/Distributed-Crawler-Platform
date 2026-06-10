import pytest
from unittest.mock import MagicMock


class TestArticlesAPI:
    def test_list_articles_empty(self, client, app):
        mock_session = MagicMock()
        app.extensions["db"] = mock_session
        mock_session.query.return_value.filter.return_value.order_by.return_value.offset.return_value.limit.return_value.all.return_value = []
        mock_session.query.return_value.filter.return_value.scalar.return_value = 0

        resp = client.get("/api/articles?page=1&per_page=10")
        assert resp.status_code == 200
        data = resp.get_json()
        assert data["articles"] == []
        assert data["total"] == 0

    def test_articles_no_db(self, client):
        resp = client.get("/api/articles?page=1&per_page=10")
        assert resp.status_code == 200
        data = resp.get_json()
        assert data["articles"] == []
