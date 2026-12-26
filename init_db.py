import os
import psycopg

# Подключаемся к базе через DATABASE_URL
db_url = os.environ.get('DATABASE_URL')
if not db_url:
    print("❌ DATABASE_URL not set")
    exit(1)

print(f"🔗 Connecting to database...")

try:
    conn = psycopg.connect(db_url, autocommit=True)
    cursor = conn.cursor()

    # 1. Создаём таблицу accounts_user со ВСЕМИ полями AbstractUser + registered_at
    print("📊 Creating accounts_user table...")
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
            date_joined TIMESTAMP WITH TIME ZONE NOT NULL,
            registered_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW()
        );
    """)

    # 2. Создаём m2m таблицу для групп пользователя
    print("📊 Creating accounts_user_groups table...")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS accounts_user_groups (
            id SERIAL PRIMARY KEY,
            user_id INTEGER NOT NULL REFERENCES accounts_user(id) ON DELETE CASCADE,
            group_id INTEGER NOT NULL
        );
    """)

    # 3. Создаём m2m таблицу для прав пользователя
    print("📊 Creating accounts_user_user_permissions table...")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS accounts_user_user_permissions (
            id SERIAL PRIMARY KEY,
            user_id INTEGER NOT NULL REFERENCES accounts_user(id) ON DELETE CASCADE,
            permission_id INTEGER NOT NULL
        );
    """)

    # 4. Создаём таблицу django_migrations (если её нет)
    print("📊 Creating django_migrations table...")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS django_migrations (
            id SERIAL PRIMARY KEY,
            app VARCHAR(255) NOT NULL,
            name VARCHAR(255) NOT NULL,
            applied TIMESTAMP WITH TIME ZONE NOT NULL
        );
    """)

    # 5. Добавляем запись о том, что accounts.0001_initial уже применена
    print("📝 Adding migration record for accounts.0001_initial...")
    cursor.execute("""
        INSERT INTO django_migrations (app, name, applied)
        VALUES ('accounts', '0001_initial', NOW())
        ON CONFLICT DO NOTHING;
    """)

    # 6. Добавляем запись о accounts.0002 (если есть)
    cursor.execute("""
        INSERT INTO django_migrations (app, name, applied)
        VALUES ('accounts', '0002_alter_user_managers_alter_user_groups_and_more', NOW())
        ON CONFLICT DO NOTHING;
    """)

    cursor.close()
    conn.close()

    print("✅ Database initialized successfully!")

except Exception as e:
    print(f"❌ Error: {e}")
    exit(1)