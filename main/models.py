from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.conf import settings


# Категория блюд (например: "Горячие блюда", "Напитки", "Десерты")
class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название категории")
    description = models.TextField(blank=True, verbose_name="Описание")

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

    def __str__(self):
        return self.name


# Позиция меню (блюдо)
class MenuItem(models.Model):
    name = models.CharField(max_length=200, verbose_name="Название блюда")
    description = models.TextField(verbose_name="Описание")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='items', verbose_name="Категория")
    is_available = models.BooleanField(default=True, verbose_name="Доступно")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата добавления")

    class Meta:
        verbose_name = "Блюдо"
        verbose_name_plural = "Блюда меню"

    def __str__(self):
        return self.name


# Заказ
class Order(models.Model):
    STATUS_CHOICES = [
        ('new', 'Новый'),
        ('cooking', 'Готовится'),
        ('ready', 'Готов'),
        ('delivered', 'Подан'),
        ('paid', 'Оплачен'),
    ]

    order_number = models.CharField(max_length=50, unique=True, verbose_name="Номер заказа")
    waiter = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        verbose_name="Официант"
    )
    table_number = models.IntegerField(verbose_name="Номер столика")
    items = models.ManyToManyField(MenuItem, through='OrderItem', verbose_name="Блюда")
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name="Общая сумма")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new', verbose_name="Статус")
    created_at = models.DateTimeField(default=timezone.now, verbose_name="Время создания")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Время обновления")

    class Meta:
        verbose_name = "Заказ"
        verbose_name_plural = "Заказы"
        ordering = ['-created_at']

    def __str__(self):
        return f"Заказ #{self.order_number} (стол {self.table_number})"


# Позиция в заказе (связующая таблица)
class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='order_items')
    menu_item = models.ForeignKey(MenuItem, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1, verbose_name="Количество")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена за единицу")

    class Meta:
        verbose_name = "Позиция заказа"
        verbose_name_plural = "Позиции заказов"

    def __str__(self):
        return f"{self.quantity} x {self.menu_item.name}"

    def get_item_total(self):
        return self.quantity * self.price


# Категория обращений в поддержку
class FeedbackCategory(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Название категории")
    slug = models.SlugField(max_length=100, unique=True, verbose_name="Слаг")

    class Meta:
        verbose_name = "Категория обращений"
        verbose_name_plural = "Категории обращений"

    def __str__(self):
        return self.name


# Обращение в поддержку ресторана
class FeedbackRequest(models.Model):
    STATUS_CHOICES = [
        ('new', 'Новое'),
        ('in_progress', 'В работе'),
        ('closed', 'Закрыто'),
    ]

    title = models.CharField(max_length=150, unique=True, verbose_name="Тема обращения")
    description = models.TextField(verbose_name="Описание")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new', verbose_name="Статус")
    name = models.CharField(max_length=100, verbose_name="Имя посетителя")
    email = models.EmailField(verbose_name="E-mail")
    category = models.ForeignKey(
        FeedbackCategory,
        on_delete=models.PROTECT,
        related_name='requests',
        verbose_name="Категория"
    )
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='feedback_requests',
        verbose_name="Владелец"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата изменения")

    class Meta:
        verbose_name = "Обращение в поддержку"
        verbose_name_plural = "Обращения в поддержку"
        ordering = ['-created_at']

    def __str__(self):
        return self.title


# Разрешение на доступ к чужому обращению
class RequestAccess(models.Model):
    request = models.ForeignKey(
        FeedbackRequest,
        on_delete=models.CASCADE,
        related_name='access_grants'
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='access_grants'
    )
    can_edit = models.BooleanField(default=False, verbose_name="Может редактировать")

    class Meta:
        unique_together = ('request', 'user')
        verbose_name = "Разрешение на доступ"
        verbose_name_plural = "Разрешения на доступ"

    def __str__(self):
        return f"{self.user.username} → {self.request.title}"