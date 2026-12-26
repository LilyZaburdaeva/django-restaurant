from .models import FeedbackRequest, RequestAccess


def requests_for_user(user):
    """Возвращает обращения, доступные пользователю"""
    if user.is_superuser:
        return FeedbackRequest.objects.all()

    owned = FeedbackRequest.objects.filter(owner=user)
    granted_ids = RequestAccess.objects.filter(user=user).values_list('request_id', flat=True)
    granted = FeedbackRequest.objects.filter(id__in=granted_ids)

    return (owned | granted).distinct()


def get_request_for_user(user, pk):
    """Возвращает одно обращение, если пользователь имеет к нему доступ"""
    if user.is_superuser:
        return FeedbackRequest.objects.get(pk=pk)

    try:
        return FeedbackRequest.objects.get(pk=pk, owner=user)
    except FeedbackRequest.DoesNotExist:
        if RequestAccess.objects.filter(request_id=pk, user=user).exists():
            return FeedbackRequest.objects.get(pk=pk)
        raise FeedbackRequest.DoesNotExist