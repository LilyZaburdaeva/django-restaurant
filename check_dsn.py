import os
import sys

print("=== Системная информация ===")
print(f"Имя компьютера: {os.environ.get('COMPUTERNAME', 'не задано')}")
print(f"Имя пользователя: {os.environ.get('USERNAME', 'не задано')}")
print(f"Домашняя папка: {os.environ.get('USERPROFILE', 'не задано')}")
print()

print("=== Переменные PostgreSQL ===")
for key in ['PGHOST', 'PGPORT', 'PGDATABASE', 'PGUSER', 'PGPASSWORD']:
    val = os.environ.get(key)
    if val:
        print(f"{key} = {repr(val)}")
    else:
        print(f"{key} = (не задана)")
print()

print("=== Проверка .pgpass ===")
pgpass = os.path.join(os.environ.get('USERPROFILE', ''), 'AppData', 'Roaming', 'postgresql', 'pgpass.conf')
if os.path.exists(pgpass):
    print(f"Файл найден: {pgpass}")
    with open(pgpass, 'rb') as f:
        content = f.read()
    print(f"Содержимое (raw bytes): {content[:200]}")
    try:
        print(f"Как UTF-8: {content.decode('utf-8')[:200]}")
    except:
        print(f"Как cp1251: {content.decode('cp1251')[:200]}")
else:
    print("Файл .pgpass не найден")
print()

print("=== Попытка подключения через psycopg v3 ===")
try:
    import psycopg

    conn = psycopg.connect(
        dbname='restaurant_django',  # ← ИСПРАВИТЬ
        user='restaurant_admin',
        password='rest123',
        host='localhost',
        port='5432'
    )
    print("✅ Успешно!")
    conn.close()
except Exception as e:
    print(f"❌ Ошибка: {e}")
    print(f"Тип: {type(e).__name__}")