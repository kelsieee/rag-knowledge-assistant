from types import SimpleNamespace

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_rejects_too_short_question():
    assert client.post("/ask", json={"question": "hi"}).status_code == 422


def test_rejects_too_long_question():
    assert client.post("/ask", json={"question": "x" * 501}).status_code == 422


def test_ask_returns_answer_and_sources(monkeypatch):
    usage = SimpleNamespace(input_tokens=10, output_tokens=5)
    fake = lambda question: (
        "Use a WHERE clause [1]",
        [{"passage": 1, "title": "11.8. Partial Indexes", "url": "https://example.com/partial", "text": "A partial index covers some rows."}],
        usage,
    )
    monkeypatch.setattr("app.main.answer", fake)

    response = client.post("/ask", json={"question": "How do I create a partial index?"})

    assert response.status_code == 200
    body = response.json()
    assert body["answer"] == "Use a WHERE clause [1]"
    assert body["sources"][0]["title"] == "11.8. Partial Indexes"
    assert body["sources"][0]["text"] == "A partial index covers some rows."
    assert body["input_tokens"] == 10
