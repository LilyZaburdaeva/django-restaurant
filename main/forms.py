from django import forms
from django.core.exceptions import ValidationError
from .models import FeedbackCategory, FeedbackRequest


class FeedbackForm(forms.Form):
    title = forms.CharField(
        max_length=150,
        label='Тема обращения',
        widget=forms.TextInput(attrs={'placeholder': 'Кратко опишите тему', 'minlength': '5', 'required': 'required'})
    )
    category = forms.ModelChoiceField(
        queryset=FeedbackCategory.objects.all(),
        label='Категория обращения',
        widget=forms.Select(attrs={'class': 'category-select'})
    )
    status = forms.ChoiceField(
        choices=[('new', 'Новое'), ('in_progress', 'В работе'), ('closed', 'Закрыто')],
        label='Статус',
        widget=forms.RadioSelect,
        initial='new'
    )
    name = forms.CharField(max_length=100, label='Ваше имя')
    email = forms.EmailField(label='Ваш e-mail')
    message = forms.CharField(
        label='Описание обращения',
        widget=forms.Textarea(attrs={'placeholder': 'Подробно опишите ваше обращение', 'minlength': '20', 'required': 'required'})
    )

    def clean_title(self):
        title = self.cleaned_data.get('title', '').strip()
        if len(title) < 5:
            raise ValidationError('Тема должна содержать не менее 5 символов.')
        if FeedbackRequest.objects.filter(title=title).exists():
            raise ValidationError('Обращение с такой темой уже существует.')
        return title

    def clean_message(self):
        message = self.cleaned_data.get('message', '').strip()
        if len(message) < 20:
            raise ValidationError('Описание должно содержать не менее 20 символов.')
        if 'скрипт' in message.lower():
            raise ValidationError('Запрещённое слово в описании.')
        return message