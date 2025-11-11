from django.urls import path
from django.views.decorators.csrf import csrf_exempt

from app import views

app_name = 'app'
urlpatterns = [
    path('airdrop/<str:chat_id>', csrf_exempt(views.home), name='home'),
]