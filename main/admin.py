from django.contrib import admin
from .models import Category, MenuItem, Order, OrderItem

# Регистрация категории
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    search_fields = ('name',)
# Регистрация блюда меню
@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'is_available', 'created_at')
    list_filter = ('category', 'is_available')
    search_fields = ('name', 'description')
    ordering = ('category', 'name')
# Позиции заказа (встроенные)
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1
# Регистрация заказа
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('order_number', 'table_number', 'waiter', 'status', 'total_amount', 'created_at')
    list_filter = ('status', 'created_at', 'waiter')
    search_fields = ('order_number', 'table_number')
    ordering = ('-created_at',)
    inlines = [OrderItemInline]
    readonly_fields = ('created_at', 'updated_at')
# Регистрация OrderItem
@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('order', 'menu_item', 'quantity', 'price')
    list_filter = ('order', 'menu_item')

from .models import FeedbackCategory, FeedbackRequest


@admin.register(FeedbackCategory)
class FeedbackCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(FeedbackRequest)
class FeedbackRequestAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'status', 'name', 'email', 'created_at')
    list_filter = ('category', 'status')
    search_fields = ('title', 'description')
    date_hierarchy = 'created_at'
    list_per_page = 20
    readonly_fields = ('created_at', 'updated_at')

from .models import RequestAccess


@admin.register(RequestAccess)
class RequestAccessAdmin(admin.ModelAdmin):
    list_display = ('request', 'user', 'can_edit')