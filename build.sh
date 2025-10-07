poetry install --no-dev
poetry run python manage.py migrate
poetry run python manage.py collectstatic --noinput
