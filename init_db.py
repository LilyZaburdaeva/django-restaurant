import os
import django
import psycopg

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'restaurant_project.settings')
django.setup()

from django.conf import settings

# Получаем параметры подключения из DATABASE_URL
db_url = os.environ.get('DATABASE_URL')
if not db_url:
    print("DATABASE_URL not set")
    exit(1)

print(f"🔗 Connecting to database...")

# Подключаемся к базе данных
try:
    conn = psycopg.connect(db_url)
    cursor = conn.cursor()

    # Создаём таблицу accounts_user
    print("Creating accounts_user table...")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS accounts_user (
            id SERIAL PRIMARY KEY,
            password VARCHAR(128) NOT NULL,
            last_login TIMESTAMP WITH TIME ZONE,
            is_superuser BOOLEAN NOT NULL,
            username VARCHAR(150) UNIQUE NOT NULL,
            first_name VARCHAR(150) NOT NULL,
            last_name VARCHAR(150) NOT NULL,
            email VARCHAR(254) NOT NULL,
            is_staff BOOLEAN NOT NULL,
            is_active BOOLEAN NOT NULL,
            date_joined TIMESTAMP WITH TIME ZONE NOT NULL
        );
    """)

    # Создаём таблицу django_migrations если её нет
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS django_migrations (
            id SERIAL PRIMARY KEY,
            app VARCHAR(255) NOT NULL,
            name VARCHAR(255) NOT NULL,
            applied TIMESTAMP WITH TIME ZONE NOT NULL
        );
    """)

    # Добавляем запись в django_migrations о том, что accounts.0001_initial применена
    print("Adding migration record...")
    cursor.execute("""
        INSERT INTO django_migrations (app, name, applied)
        VALUES ('accounts', '0001_initial', NOW())
        ON CONFLICT DO NOTHING;
    """)

    conn.commit()
    cursor.close()
    conn.close()

    print("Database initialized successfully!")

except Exception as e:
    print(f"Error: {e}")
    exit(1)