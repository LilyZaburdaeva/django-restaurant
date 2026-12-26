from django.db import migrations


def create_categories(apps, schema_editor):
    FeedbackCategory = apps.get_model('main', 'FeedbackCategory')
    FeedbackCategory.objects.create(name='Жалоба на блюдо', slug='food')
    FeedbackCategory.objects.create(name='Проблема с обслуживанием', slug='service')
    FeedbackCategory.objects.create(name='Другое', slug='other')


def delete_categories(apps, schema_editor):
    FeedbackCategory = apps.get_model('main', 'FeedbackCategory')
    FeedbackCategory.objects.all().delete()


class Migration(migrations.Migration):

    dependencies = [
        ('main', '0002_feedbackcategory_feedbackrequest'),
    ]

    operations = [
        migrations.RunPython(create_categories, delete_categories),
    ]