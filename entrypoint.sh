#!/bin/sh
set -e

echo "Generando archivos de migración..."
python manage.py makemigrations --noinput

echo "Esperando conexión con MySQL 8.4 y aplicando migraciones..."
python manage.py migrate --noinput

echo "Recolectando archivos estáticos..."
python manage.py collectstatic --noinput

echo "Iniciando servidor Gunicorn en puerto 8000..."
exec gunicorn --bind 0.0.0.0:8000 --workers 3 ferrostock_core.wsgi:application
