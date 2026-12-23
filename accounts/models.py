from django.db import models
from django.contrib.auth.models import AbstractUser



class User(AbstractUser):
    shop_name = models.CharField(max_length=150)  

    def __str__(self):
        return self.shop_name