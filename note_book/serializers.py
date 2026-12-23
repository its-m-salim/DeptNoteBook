from rest_framework import serializers
from .models import *




class DebtSerialzier(serializers.ModelSerializer):
    class Meta:
        model = Debt
        fields = '__all__'
        read_only_fields = ['shop', 'status', 'paid_at', 'created_at']

    def validate_amount(self, value):
        if not value.isdigit and value <= 0:
            raise serializers.ValidationError(
                "amount must be more than 0"
            )

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'
        read_only_fields = ['shop']