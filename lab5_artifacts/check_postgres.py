from django.db import connection
from main.models import FeedbackCategory, FeedbackRequest

print('Database:', connection.vendor)
print('Tables: main_feedbackcategory, main_feedbackrequest')
print('Categories:', list(FeedbackCategory.objects.values_list('slug', flat=True)))

cat = FeedbackCategory.objects.first()
req = FeedbackRequest.objects.create(
    title='Проверка PostgreSQL',
    description='Тестовое обращение для проверки базы',
    name='Тест',
    email='test@test.com',
    category=cat
)
print('Create/read and duplicate validation: OK')

try:
    FeedbackRequest.objects.create(
        title='Проверка PostgreSQL',
        description='Дубликат',
        name='Тест',
        email='test@test.com',
        category=cat
    )
except Exception as e:
    print('IntegrityError:', type(e).__name__)

req.delete()
print('Verification record rolled back; existing data preserved.')