"""
Definition of forms.
"""

from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.utils.translation import gettext_lazy as _
from .models import Comment
from .models import Comment, Blog

class BootstrapAuthenticationForm(AuthenticationForm):
    """Authentication form which uses boostrap CSS."""
    username = forms.CharField(max_length=254,
                               widget=forms.TextInput({
                                   'class': 'form-control',
                                   'placeholder': 'Имя'}))
    password = forms.CharField(label=_("Password"),
                               widget=forms.PasswordInput({
                                   'class': 'form-control',
                                   'placeholder':'Пароль'}))

class PoolForm(forms.Form):
    name = forms.CharField(label='Ваше имя', min_length=2, max_length=100)
    city = forms.CharField(label='Ваш город', min_length=2, max_length=100)

    gender = forms.ChoiceField(
        label='Ваш пол',
        choices=[('1', 'Мужской'), ('2', 'Женский')],
        widget=forms.RadioSelect,
        initial=1
    )
    
    internet = forms.ChoiceField(
        label='Как часто вы пользуетесь нашим сайтом?',
        choices=(
            ('1', 'Каждый день'),
            ('2', 'Несколько раз в неделю'),
            ('3', 'Несколько раз в месяц'),
            ('4', 'Не пользуюсь')
        ),
        initial=1
    )
    
    notice = forms.BooleanField(
        label='Получать новости сайта на e-mail?',
        required=False
    )
    
    email = forms.EmailField(label='Ваш e-mail', min_length=7, required=False)
    
    message = forms.CharField(
        label='Ваши пожелания по улучшению сайта',
        widget=forms.Textarea(attrs={'rows': 12, 'cols': 50}),
        required=False
    )

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('text',)
        labels = {'text': "Комментарий"}

class BlogForm(forms.ModelForm):
    class Meta:
        model = Blog
        fields = ('title', 'description', 'content', 'image',)
        labels = {
            'title': "Заголовок",
            'description': "Краткое содержание",
            'content': "Полное содержание",
            'image': "Картинка"
        }