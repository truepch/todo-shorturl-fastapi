# Версия Питона
FROM python:3.11-slim

# Рабочая папка внутри контейнера
WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY main.py .

# Том для хранения базы данных
VOLUME /app/data

# Порт
EXPOSE 80

# Команда для запуска
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "80"]
