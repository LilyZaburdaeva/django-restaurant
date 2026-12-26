import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'restaurant_project.settings')
django.setup()

from main.models import Category, MenuItem, FeedbackCategory
from accounts.models import User

print("Seeding database...")

# Создаём категории блюд
categories_data = [
    {"name": "Горячие блюда", "description": "Основные блюда ресторана"},
    {"name": "Салаты", "description": "Свежие салаты"},
    {"name": "Напитки", "description": "Холодные и горячие напитки"},
    {"name": "Десерты", "description": "Сладкие блюда"},
    {"name": "Закуски", "description": "Лёгкие закуски"},
]

for cat_data in categories_data:
    cat, created = Category.objects.get_or_create(
        name=cat_data["name"],
        defaults={"description": cat_data["description"]}
    )
    if created:
        print(f"Категория создана: {cat.name}")
    else:
        print(f"Категория уже есть: {cat.name}")

# Создаём блюда
menu_items_data = [
    {"name": "Борщ", "description": "Традиционный борщ со сметаной", "price": "250.00", "category": "Горячие блюда"},
    {"name": "Паста Карбонара", "description": "Спагетти с беконом и сливочным соусом", "price": "450.00", "category": "Горячие блюда"},
    {"name": "Цезарь с курицей", "description": "Салат с курицей, сухариками и соусом Цезарь", "price": "380.00", "category": "Салаты"},
    {"name": "Тирамису", "description": "Итальянский десерт с кофе и маскарпоне", "price": "320.00", "category": "Десерты"},
    {"name": "Кола", "description": "Газированный напиток 0.5л", "price": "120.00", "category": "Напитки"},
    {"name": "Капучино", "description": "Кофе с молочной пенкой", "price": "180.00", "category": "Напитки"},
]

for item_data in menu_items_data:
    category = Category.objects.get(name=item_data["category"])
    item, created = MenuItem.objects.get_or_create(
        name=item_data["name"],
        defaults={
            "description": item_data["description"],
            "price": item_data["price"],
            "category": category,
            "is_available": True,
        }
    )
    if created:
        print(f"Блюдо создано: {item.name}")
    else:
        print(f"Блюдо уже есть: {item.name}")

# Создаём категории обращений
feedback_cats = [
    {"name": "Жалоба", "slug": "complaint"},
    {"name": "Предложение", "slug": "suggestion"},
    {"name": "Вопрос", "slug": "question"},
]

for fc_data in feedback_cats:
    fc, created = FeedbackCategory.objects.get_or_create(
        name=fc_data["name"],
        defaults={"slug": fc_data["slug"]}
    )
    if created:
        print(f"Категория обращений создана: {fc.name}")

# Создаём суперпользователя (если нет)
if not User.objects.filter(username='superadmin').exists():
    User.objects.create_superuser(
        username='superadmin',
        email='pochta@mail.ru',
        password='11111'
    )
    print("Суперпользователь создан: superadmin / 11111")
else:
    print("Суперпользователь уже существует")

print("Seeding completed!")