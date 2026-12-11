# Микросервисы на FastAPI, ToDo и Short URL

Итоговое домашнее задание по ПИ

Два микросервиса **ToDo** и **Short URL**

## ToDo сервис

```
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```
После запуска открывается по ссылке **http://127.0.0.1:8000**

## Short URL сервис

```
pip install -r requirements.txt
uvicorn main:app --reload --port 8001
```
После запуска открывается по ссылке **http://127.0.0.1:8001**

## Docker

### Создание томов для хранения бд

```
docker volume create todo_data
docker volume create shorturl_data
```

### Сборка образов

```
docker build -t todo-service:latest todo/
docker build -t shorturl-service:latest shorturl/
```

### Запуск контейнеров

```
docker run -d -p 8000:80 -v todo_data:/app/data --name todo-app todo-service:latest
docker run -d -p 8001:80 -v shorturl_data:/app/data --name shorturl-app shorturl-service:latest
```

### Запущенные контейнеры

```
docker ps
```

## Swagger

ToDo сервис: **http://127.0.0.1:8000/docs**

Short URL сервис: **http://127.0.0.1:8001/docs**

## Docker Hub

Сборка, авторизация и отправка образов. Вместо login нужно подставить логин

```
docker build -t login/todo-service:latest todo/
docker build -t login/shorturl-service:latest shorturl/
docker login
docker push login/todo-service:latest
docker push login/shorturl-service:latest
```

Запуск образов из Docker Hub

```
docker run -d -p 8000:80 -v todo_data:/app/data login/todo-service:latest
docker run -d -p 8001:80 -v shorturl_data:/app/data login/shorturl-service:latest
```
