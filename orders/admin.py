from django.contrib import admin
from .models import Role, Order

@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ('user', 'role')
    list_filter = ('role',)
    search_fields = ('user__username', 'role')
    ordering = ('user__username',)

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'product_name', 'quantity', 'total_price', 'order_date', 'updated_at')
    list_filter = ('order_date', 'updated_at', 'customer')
    search_fields = ('customer__username', 'product_name')
    ordering = ('-order_date',)
    date_hierarchy = 'order_date'