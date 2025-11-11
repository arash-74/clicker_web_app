from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm

from app.models import User


class UserChForm(UserChangeForm):
    class Meta:
        model = User
        fields = ('username','chat_id','coin')
class UserCForm(UserCreationForm):
    password1 = forms.CharField(widget=forms.PasswordInput,required=False)
    password2 = forms.CharField(widget=forms.PasswordInput,required=False)
    class Meta:
        model = User
        fields = ('username','chat_id','coin')