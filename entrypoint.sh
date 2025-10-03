#!/bin/sh

# Функция для ожидания подключения к PostgreSQL
wait_for_db() {
    echo "Ожидание готовности базы данных..."

    # Пытаемся подключиться к БД в цикле
    until python manage.py dbshell --command="SELECT 1;" >/dev/null 2>&1; do
        echo "База данных недоступна — ждём 2 секунды..."
        sleep 2
    done

    echo "База данных готова!"
}

# Шаг 1: Ждём, пока PostgreSQL запустится и примет подключения
wait_for_db

# Шаг 2: Применяем миграции (без интерактивного ввода)
echo "Применяем миграции..."
python manage.py migrate --noinput

# Шаг 3: Запускаем основную команду (например, runserver)
echo "Запуск Django-сервера..."
exec "$@"