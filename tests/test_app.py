from fastapi.testclient import TestClient

from app import app, feedbacks

client = TestClient(app)


def setup_function() -> None:
    feedbacks.clear()


def test_get_index_returns_html() -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert "Я ОБОЖАЮ ВСТАВАТЬ К ПЕРВОЙ ПАРЕ :)" in response.text
    assert response.headers["content-type"].startswith("text/html")


def test_get_welcome() -> None:
    response = client.get("/welcome")
    assert response.status_code == 200
    assert response.json() == {"message": "Авторелоад действительно работает"}


def test_calculate_sum() -> None:
    response = client.post("/calculate", json={"num1": 5, "num2": 10})
    assert response.status_code == 200
    assert response.json() == {"result": 15}


def test_get_user() -> None:
    response = client.get("/users")
    assert response.status_code == 200
    assert response.json() == {"name": "Maxim", "id": 1}


def test_post_user_adult() -> None:
    response = client.post("/user", json={"name": "Maxim", "age": 25})
    assert response.status_code == 200
    assert response.json() == {"name": "Maxim", "age": 25, "is_adult": True}


def test_post_user_minor() -> None:
    response = client.post("/user", json={"name": "Maxim", "age": 17})
    assert response.status_code == 200
    assert response.json() == {"name": "Maxim", "age": 17, "is_adult": False}


def test_feedback_valid() -> None:
    payload = {
        "name": "Артур",
        "message": "Это тяжело, но я справлюсь!",
    }
    response = client.post("/feedback", json=payload)
    assert response.status_code == 200
    assert response.json() == {"message": "Спасибо, Артур! Ваш отзыв сохранён."}
    assert len(feedbacks) == 1
    assert feedbacks[0] == payload


def test_feedback_invalid_short_name() -> None:
    payload = {"name": "А", "message": "Это тяжело, но я справлюсь!"}
    response = client.post("/feedback", json=payload)
    assert response.status_code == 422


def test_feedback_invalid_prohibited_word() -> None:
    payload = {"name": "Артур", "message": "Какой-то кринж у вас тут происходит..."}
    response = client.post("/feedback", json=payload)
    assert response.status_code == 422
    detail = response.json()["detail"]
    assert any("Использование недопустимых слов" in item["msg"] for item in detail)
