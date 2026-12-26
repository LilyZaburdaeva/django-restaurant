import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'restaurant_project.settings')
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()

if not User.objects.filter(username='superadmin').exists():
    User.objects.create_superuser(
        username='superadmin',
        email='pochta@mail.ru',
        password='11111'
    )
    print("Суперпользователь superadmin создан")
else:
    print("Суперпользователь уже существует")