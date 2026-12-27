from .models import*
from django.dispatch import receiver
from django.db.models.signals import pre_save



@receiver(pre_save, sender=Product)
def toupper(sender, instance, **kwargs):
        name = instance.name
        instance.name = instance.name.capitalize()
        print(f"capitalized the product name:{name} to {instance.name}")




