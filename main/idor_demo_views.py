from django.shortcuts import get_object_or_404, render
from .models import FeedbackRequest


# НАИВНЫЙ ОБРАБОТЧИК — УЯЗВИМОСТЬ IDOR
def naive_feedback_detail(request, pk):
    """Без проверки владельца — любой может посмотреть чужое обращение"""
    req = get_object_or_404(FeedbackRequest, pk=pk)
    return render(request, 'main/feedback_detail.html', {'request_obj': req})


# ЗАЩИЩЁННЫЙ ОБРАБОТЧИК
def secure_feedback_detail(request, pk):
    """С проверкой владельца"""
    req = get_object_or_404(FeedbackRequest, pk=pk, owner=request.user)
    return render(request, 'main/feedback_detail.html', {'request_obj': req})