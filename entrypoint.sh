#!/bin/sh

wait_for_db() {
    echo "Ожидание готовности базы данных..."

    if ! command -v pg_isready >/dev/null; then
        apt-get update && apt-get install -y postgresql-client
    fi

    until pg_isready -h "$DB_HOST" -p "$DB_PORT" -U "$DB_USER"; do
        echo "PostgreSQL не готов — ждём 2 секунды..."
        sleep 2
    done

    echo "PostgreSQL готов!"
}

export DB_HOST DB_PORT DB_USER DB_NAME

wait_for_db

echo "Применяем миграции..."
python manage.py migrate --noinput

echo "Запуск Django-сервера..."
exec "$@"