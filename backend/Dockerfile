FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Обновляем список пакетов и устанавливаем необходимые зависимости:
# build-essential и gcc - для сборки C-расширений
# libpq-dev - для сборки psycopg2
# zlib1g-dev - для поддержки zlib (Pillow)
# libjpeg-dev - для поддержки JPEG (Pillow)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    gcc \
    libpq-dev \
    zlib1g-dev \
    libjpeg-dev \
    && rm -rf /var/lig/apt/lists/*

# Копируем файл зависимостей
COPY requirements.txt .

# Обновляем pip и устанавливаем Python-зависимости
RUN pip install --upgrade pip && pip install --no-cache-dir -r requirements.txt

COPY src .

COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

# Открываем порт 8000
EXPOSE 8000

ENTRYPOINT [ "/entrypoint" ]