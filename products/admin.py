
from django.contrib import admin
from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("id", "product_name", "category", "price", "quantity")
    search_fields = ("product_name", "category")
    list_filter = ("category",)
