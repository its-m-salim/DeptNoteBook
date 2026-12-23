from django.db import models
from accounts.models import User



class Product(models.Model):
    name = models.CharField(max_length=150)
    shop = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.name


class Debt(models.Model):
    STATUS_CHOICES = [
        ("unpaid", "Не оплачен"),
        ("paid", "Оплачен"),
    ]

    shop = models.ForeignKey(User,  on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    customer_name = models.CharField(max_length=100) 
    phone = models.CharField(max_length=20, blank=True) 
    amount = models.DecimalField(max_digits=10, decimal_places=2)  
    caption = models.CharField(max_length=255, blank=True)  
    created_at = models.DateTimeField(auto_now_add=True)  
    due_date = models.DateField()  
    status = models.CharField( max_length=10, choices=STATUS_CHOICES, default="unpaid")
    paid_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.customer_name} - {self.amount}"
