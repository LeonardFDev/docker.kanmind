#!/bin/sh

set -e

DB_HOST="${DB_HOST:-db}"
DB_PORT="${DB_PORT:-5432}"

echo "Warte auf PostgreSQL auf $DB_HOST:$DB_PORT..."

# -q für "quiet" (keine Ausgabe außer Fehlern)
# Die Schleife läuft, solange pg_isready *nicht* erfolgreich ist (Exit-Code != 0)
while ! pg_isready -h "$DB_HOST" -p "$DB_PORT" -q; do
  echo "PostgreSQL ist nicht erreichbar - schlafe 1 Sekunde"
  sleep 1
done

echo "PostgreSQL ist bereit - fahre fort..."

# Deine originalen Befehle (ohne wait_for_db)
python manage.py collectstatic --noinput
python manage.py makemigrations --noinput
python manage.py migrate --noinput

# Create a superuser using environment variables
python manage.py shell <<EOF
import os
from django.contrib.auth import get_user_model
from auth_app.models import KanMindUser

User = get_user_model()
username = os.environ.get('DJANGO_SUPERUSER_USERNAME', 'admin')
email = os.environ.get('DJANGO_SUPERUSER_EMAIL', 'admin@example.com')
password = os.environ.get('DJANGO_SUPERUSER_PASSWORD', 'adminpassword')
guest_email = os.environ.get('GUEST_USERNAME', 'guest@example.de')
guest_password = os.environ.get('GUEST_PASSWORD', 'guest_password')

if not User.objects.filter(username=username).exists():
    print(f"Creating superuser '{username}'...")
    # Korrekter Aufruf: username hier übergeben
    User.objects.create_superuser(username=username, email=email, password=password)
    print(f"Superuser '{username}' created.")
else:
    print(f"Superuser '{username}' already exists.")

if not User.objects.filter(username=guest_email).exists():
    print(f"Creating guest user '{guest_email}'...")
    guest_user = User.objects.create_user(username=guest_email, password=guest_password)
    KanMindUser.objects.create(user=guest_user, fullname="Guest User", email=guest_email)
    print(f"Guest user '{guest_email}' created.")
else:
    print(f"Guest user '{guest_email}' already exists.")
EOF

exec gunicorn core.wsgi:application --bind 0.0.0.0:${PORT:-8000}