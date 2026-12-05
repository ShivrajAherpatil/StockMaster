from django.contrib import admin
from .models import Category, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'created_at')
    search_fields = ('name',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'name',
        'sku',
        'category',
        'purchase_price',
        'selling_price',
        'reorder_level',
        'is_active'
    )

    list_filter = ('category', 'is_active')
    search_fields = ('name', 'sku')