from django.http import JsonResponse
from django.shortcuts import render
from redis import Redis
from app.models import User

# Create your views here.
def check_user(chat_id):
    if not User.objects.filter(chat_id=chat_id).exists():
        user = User.objects.create(chat_id=chat_id)
    else:
        user = User.objects.get(chat_id=chat_id)
    return user


def home(request, chat_id):
    user = check_user(chat_id)
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        try:
            coin = request.POST.get('coin')[0]
            user.coin = coin
            user.save()
            return JsonResponse({'status': 'ok'})
        except:
            return JsonResponse({'status':'error'})
    context = {'coin': user.coin, 'chat_id': str(chat_id)}
    return render(request, 'html/home.html', context)
