from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from app.forms import UserChForm, UserCForm
from app.models import User


# Register your models here.
@admin.register(User)
class UserAdmin(UserAdmin):
    def identify(self, obj):
        return obj.chat_id if obj.chat_id else obj.username
    model = User
    list_display = ('id', 'identify', 'coin')
    form = UserChForm
    add_form = UserCForm
    fieldsets = (
        ('None',{'fields': ('chat_id', 'username', 'coin')}),
    )
    add_fieldsets = (
        ('None',{'fields': ('chat_id', 'username', 'coin')}),
    )