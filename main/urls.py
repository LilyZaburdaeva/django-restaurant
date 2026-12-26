from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('menu/', views.menu_list, name='menu_list'),
    path('menu/<int:menu_id>/', views.menu_detail, name='menu_detail'),
    path('orders/', views.orders_list, name='orders_list'),
    path('feedback/', views.feedback, name='feedback'),
    path('feedback/success/', views.feedback_success, name='feedback_success'),
    path('feedback/list/', views.feedback_list, name='feedback_list'),
    path('feedback/<int:pk>/', views.feedback_detail, name='feedback_detail'),
    path('my-requests/', views.my_requests, name='my_requests'),
]