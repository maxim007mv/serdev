# KR1 FastAPI

Решение контрольной работы №1 по дисциплине "Технологии разработки серверных приложений".

## Что реализовано

- `GET /` — возвращает `index.html`.
- `GET /welcome` — JSON из задания 1.1.
- `POST /calculate` — сумма двух чисел.
- `GET /users` — данные пользователя `{"name": "Maxim", "id": 1}`.
- `POST /user` — добавляет `is_adult` по возрасту.
- `POST /feedback` — валидация и сохранение отзывов в памяти.

## Установка и запуск

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app:app --reload
```

Открыть в браузере:

- `http://127.0.0.1:8000/`
- `http://127.0.0.1:8000/docs`

## Проверка autoreload

1. Запустить `uvicorn app:app --reload`.
2. Открыть `GET /welcome`.
3. Изменить текст в `app.py` в ответе `get_welcome`.
4. Обновить страницу и убедиться, что ответ изменился без ручного перезапуска.

## Проверка смены имени переменной приложения

Если переименовать переменную `app` в `my_app`, запуск нужно делать так:

```bash
uvicorn app:my_app --reload
```

## Примеры запросов

### `GET /welcome`

```bash
curl http://127.0.0.1:8000/welcome
```

### `POST /calculate`

```bash
curl -X POST http://127.0.0.1:8000/calculate \
  -H "Content-Type: application/json" \
  -d '{"num1": 5, "num2": 10}'
```

### `GET /users`

```bash
curl http://127.0.0.1:8000/users
```

### `POST /user`

```bash
curl -X POST http://127.0.0.1:8000/user \
  -H "Content-Type: application/json" \
  -d '{"name": "Maxim", "age": 25}'
```

### `POST /feedback` (валидный)

```bash
curl -X POST http://127.0.0.1:8000/feedback \
  -H "Content-Type: application/json" \
  -d '{"name": "Артур", "message": "Это тяжело, но я справлюсь!"}'
```

### `POST /feedback` (невалидный)

```bash
curl -X POST http://127.0.0.1:8000/feedback \
  -H "Content-Type: application/json" \
  -d '{"name": "А", "message": "Какой-то кринж у вас тут происходит..."}'
```

## Тесты

```bash
pytest -q
```

## Сдача

```bash
git init
git add .
git commit -m "Implement KR1 FastAPI tasks 1.1-2.2"
git branch -M main
git remote add origin <YOUR_REPO_URL>
git push -u origin main
```

В СДО прикрепить ссылку на репозиторий.
