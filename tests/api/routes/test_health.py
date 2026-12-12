from fastapi.testclient import TestClient

from assistente_faq.main import app

client = TestClient(app)


def test_should_return_ok_status() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
