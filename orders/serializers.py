from rest_framework import serializers
from .models import Order
from django.contrib.auth.models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']

class OrderSerializer(serializers.ModelSerializer):
    customer = UserSerializer(read_only=True)
    order_date = serializers.DateTimeField(format='%Y-%m-%dT%H:%M:%S%z', read_only=True)
    total_price = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=False)

    class Meta:
        model = Order
        fields = ['id', 'customer', 'product_name', 'quantity', 'total_price', 'order_date', 'updated_at']

    def validate_quantity(self, value):
        if value <= 0 or value > 1000:
            raise serializers.ValidationError("Quantity must be between 1 and 1000.")
        return value

    def validate_total_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Total price must be greater than 0.")
        return value