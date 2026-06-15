from django import forms

from user.models import User


class UserRegisterForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'phone', 'password']


class UserLoginForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['phone', 'password']
