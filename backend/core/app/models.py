from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin


# Create your models here.

class UserManager(BaseUserManager):
    def create_user(self, username=None, chat_id=None, password=None, **extra_fields):
        if not username and not chat_id:
            raise ValueError('Users must have username or chat_id')
        if username and username == 'admin':
            user = self.model(username=username, **extra_fields)
            user.set_password(password)
            user.save(using=self._db)
            return user
        if chat_id:
            user = self.model(chat_id=chat_id, **extra_fields)
            user.set_unusable_password()
            user.save(using=self._db)
            return user

    def create_superuser(self, username, password, **extra_fields):
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_staff', True)
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')
        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        return self.create_user(username=username, password=password, **extra_fields)


class User(PermissionsMixin, AbstractBaseUser):
    username = models.CharField(unique=True, max_length=50, blank=True, null=True)
    chat_id = models.CharField(unique=True, max_length=50, blank=True, null=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    coin = models.PositiveIntegerField(default=0)
    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = []

    objects = UserManager()

    def __str__(self):
        return self.chat_id if self.chat_id else self.username