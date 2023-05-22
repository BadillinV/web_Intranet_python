from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm, AuthenticationForm

from .models import User


class UserForm(UserCreationForm):
    class Meta:
        model = User
        fields = (
            'first_name', 'last_name', 'username', 'password1', 'password2', 'email', 'is_superuser',
            'is_active', 'areas', 'company', 'groups', 'user_permissions')


class UserChange(UserChangeForm):
    class Meta:
        model = User
        fields = (
            'first_name', 'last_name', 'username', 'email', 'is_superuser',
            'is_active', 'areas', 'company', 'groups', 'user_permissions')


class LoginForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput())
    password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                ':type': 'ty'
            },
        )
    )
