from django.contrib import admin
from .models import Sale, SaleItem


class SaleItemInline(admin.TabularInline):
    model = SaleItem
    extra = 1


@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'invoice_number',
        'customer_name',
        'customer_phone',
        'sale_date',
        'total_amount',
        'created_by'
    )

    search_fields = ('invoice_number', 'customer_name')
    list_filter = ('sale_date',)
    inlines = [SaleItemInline]


@admin.register(SaleItem)
class SaleItemAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'sale',
        'product',
        'quantity',
        'unit_price',
        'subtotal'
    )