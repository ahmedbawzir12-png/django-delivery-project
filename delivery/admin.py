# pyrefly: ignore [missing-import]
from django.contrib import admin
from .models import Delivery, Product

@admin.register(Delivery)
class DeliveryAdmin(admin.ModelAdmin):
    list_display = ('customer_name', 'age', 'address', 'phone', 'status')
    list_filter = ('status','age')
    search_fields = ('customer_name', 'phone', 'address')
    ordering = ('-id',)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'quantity')
    search_fields = ('name', 'description')
    ordering = ('-id',)
