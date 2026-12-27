from django.db.models.signals import pre_save, post_save
from django.dispatch import receiver
from .models import User
from .models import Profile


@receiver(post_save, sender=User)
def create_profile(instance, created, **kwargs):
    if created:
        Profile.objects.create(user = instance)
        print(f'created profile for user:{instance.username}') 
            