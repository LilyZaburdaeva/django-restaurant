import django, os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'restaurant_project.settings')
django.setup()

from django.db import connection
from main.models import FeedbackRequest

evil = "abc' OR 1=1 --"

# НЕБЕЗОПАСНО
unsafe_sql = "SELECT id, title FROM main_feedbackrequest WHERE title = '%s'" % evil
with connection.cursor() as c:
    c.execute(unsafe_sql)
    unsafe_rows = c.fetchall()
print('Unsafe rows:', len(unsafe_rows))

# БЕЗОПАСНО: параметризованный запрос
with connection.cursor() as c:
    c.execute("SELECT id, title FROM main_feedbackrequest WHERE title = %s", [evil])
    param_rows = c.fetchall()
print('Parametrized rows:', len(param_rows))

# БЕЗОПАСНО: ORM
orm_rows = FeedbackRequest.objects.filter(title=evil)
print('ORM rows:', orm_rows.count())

# БЕЗОПАСНО: raw() с параметрами
raw_rows = list(FeedbackRequest.objects.raw(
    "SELECT id, title FROM main_feedbackrequest WHERE title = %s", [evil]
))
print('Raw rows:', len(raw_rows))