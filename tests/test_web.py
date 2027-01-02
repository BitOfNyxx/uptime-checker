from uptime_checker import web


def test_500_error(monkeypatch):
    def fake_get_latest_checks():
        return [("https://example.com", "2027-01-02", 500, 0.25, None)]

    monkeypatch.setattr(web, "get_latest_checks", fake_get_latest_checks)

    def fake_get_uptime_24h():
        return {"https://example.com": 0}

    monkeypatch.setattr(web, "get_uptime_24h", fake_get_uptime_24h)

    response = web.app.test_client().get("/").text
    assert "Down (HTTP: 500)" in response
    assert "0%" in response
