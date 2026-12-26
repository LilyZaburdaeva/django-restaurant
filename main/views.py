from django.shortcuts import render, get_object_or_404
from django.utils import timezone
from .models import MenuItem, Order, Category
from .forms import FeedbackForm
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
from .services import requests_for_user, get_request_for_user

def index(request):
    title = 'Ресторан "Вкусная Жизнь"'
    subtitle = 'Добро пожаловать в наш уютный ресторан!'
    current_date = timezone.now()
    user_name = request.user.username if request.user.is_authenticated else 'Гость'
    is_authenticated = request.user.is_authenticated
    is_staff = request.user.is_staff if request.user.is_authenticated else False
    menu_items = []
    categories = Category.objects.all()
    orders = Order.objects.all()[:10] if is_staff else []

    context = {
        'title': title,
        'subtitle': subtitle,
        'current_date': current_date,
        'user_name': user_name,
        'is_authenticated': is_authenticated,
        'is_staff': is_staff,
        'menu_items': menu_items,
        'categories': categories,
        'orders': orders,
    }
    return render(request, 'main/index.html', context)
def menu_list(request):
    menu_items = MenuItem.objects.all()
    return render(request, 'main/menu_list.html', {'menu_items': menu_items})
@login_required
def menu_detail(request, menu_id):
    menu_item = get_object_or_404(MenuItem, id=menu_id)
    return render(request, 'main/menu_detail.html', {'menu_item': menu_item})
@login_required
def orders_list(request):
    orders = Order.objects.all()
    return render(request, 'main/orders_list.html', {'orders': orders})
def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, 'main/order_detail.html', {'order': order})

from django.db import transaction, IntegrityError
from .models import FeedbackRequest

@login_required
def feedback(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            try:
                with transaction.atomic():
                    cleaned = form.cleaned_data
                    req = FeedbackRequest.objects.create(
                        title=cleaned['title'],
                        description=cleaned['message'],
                        status=cleaned['status'],
                        name=cleaned['name'],
                        email=cleaned['email'],
                        category=cleaned['category'],
                        owner=request.user,
                    )
                    request.session['last_request_id'] = req.id
                    return redirect('feedback_success')
            except IntegrityError:
                form.add_error('title', 'Обращение с такой темой уже существует.')
    else:
        form = FeedbackForm()
    return render(request, 'main/feedback.html', {'form': form})

@login_required
def feedback_success(request):
    req_id = request.session.get('last_request_id')
    if not req_id:
        return redirect('feedback')
    req = get_object_or_404(FeedbackRequest.objects.select_related('category'), id=req_id)
    return render(request, 'main/feedback_success.html', {'request_obj': req})

@login_required
def feedback_list(request):
    if not (request.user.is_authenticated and request.user.is_staff):
        return redirect('access_denied')
    requests = FeedbackRequest.objects.filter(status__in=['new', 'in_progress', 'closed']).select_related('category')
    return render(request, 'main/feedback_list.html', {'requests': requests})

@login_required
def feedback_detail(request, pk):
    try:
        req = get_request_for_user(request.user, pk)
    except FeedbackRequest.DoesNotExist:
        from django.http import Http404
        raise Http404("Обращение не найдено или доступ запрещён")
    return render(request, 'main/feedback_detail.html', {'request_obj': req})

def access_denied(request):
    return render(request, 'main/access_denied.html')

@login_required
def my_requests(request):
    requests_list = requests_for_user(request.user).select_related('category')
    return render(request, 'main/my_requests.html', {'requests': requests_list})

