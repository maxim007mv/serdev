from fastapi import FastAPI
from fastapi.responses import FileResponse

from models import CalculateRequest, Feedback, User, UserAge

app = FastAPI(title="KR1 FastAPI")

stored_user = User(name="Maxim", id=1)
feedbacks: list[dict[str, str]] = []


@app.get("/")
def get_index() -> FileResponse:
    return FileResponse("index.html", media_type="text/html")


@app.get("/welcome")
def get_welcome() -> dict[str, str]:
    return {"message": "Авторелоад действительно работает"}


@app.post("/calculate")
def calculate_sum(payload: CalculateRequest) -> dict[str, float]:
    return {"result": payload.num1 + payload.num2}


@app.get("/users")
def get_user() -> User:
    return stored_user


@app.post("/user")
def check_is_adult(payload: UserAge) -> dict[str, str | int | bool]:
    return {
        "name": payload.name,
        "age": payload.age,
        "is_adult": payload.age >= 18,
    }


@app.post("/feedback")
def create_feedback(payload: Feedback) -> dict[str, str]:
    feedbacks.append(payload.model_dump())
    return {"message": f"Спасибо, {payload.name}! Ваш отзыв сохранён."}
