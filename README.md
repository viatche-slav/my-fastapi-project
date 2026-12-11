### Локальный запуск с Python 3.12
Выполнить из корня проекта:
```sh
python3 -m venv .venv
.venv/bin/pip install -r todo_app/requirements.txt -r shorturl_app/requirements.txt
```
Запустить сервисы в отдельных терминалах из корня проекта:
```sh
.venv/bin/uvicorn todo_app.main:app --port 8000
.venv/bin/uvicorn shorturl_app.main:app --port 8001
```

### Запуск через Docker
```sh
docker run -d -p 127.0.0.1:8000:80 -v todo_data:/app/data viatcheslav/todo-service:latest
docker run -d -p 127.0.0.1:8001:80 -v shorturl_data:/app/data viatcheslav/shorturl-service:latest
```

Документация API — [ToDo](http://127.0.0.1:8000/docs) и [Short URL](http://127.0.0.1:8001/docs).
