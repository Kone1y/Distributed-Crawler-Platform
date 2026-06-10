import pytest
from unittest.mock import MagicMock


class TestStatsAPI:
    def test_stats_no_db(self, client):
        resp = client.get("/api/stats")
        assert resp.status_code == 200
        data = resp.get_json()
        assert data["total_articles"] == 0
        assert data["total_products"] == 0
        assert data["source_breakdown"] == {}

    def test_stats_with_data(self, client, app):
        mock_session = MagicMock()
        app.extensions["db"] = mock_session
        mock_session.query.return_value.filter.return_value.scalar.return_value = 30
        mock_session.query.return_value.filter.return_value.group_by.return_value.all.return_value = [
            ("source_a", 10),
            ("source_b", 20),
        ]

        resp = client.get("/api/stats")
        assert resp.status_code == 200
        data = resp.get_json()
        assert data["total_articles"] == 30
