from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.db.models import F, Sum

from products.models import Product
from suppliers.models import Supplier
from inventory.models import Stock
from purchases.models import Purchase
from sales.models import Sale


@login_required
def dashboard_home(request):

    total_products = Product.objects.count()
    total_suppliers = Supplier.objects.count()

    total_stock = Stock.objects.aggregate(
        total=Sum('quantity')
    )['total'] or 0

    low_stock_count = Stock.objects.filter(
        quantity__lte=F('product__reorder_level')
    ).count()

    total_purchases = Purchase.objects.count()
    total_sales = Sale.objects.count()

    purchase_amount = Purchase.objects.aggregate(
        total=Sum('total_amount')
    )['total'] or 0

    sales_revenue = Sale.objects.aggregate(
        total=Sum('total_amount')
    )['total'] or 0

    context = {
        'total_products': total_products,
        'total_suppliers': total_suppliers,
        'total_stock': total_stock,
        'low_stock_count': low_stock_count,
        'total_purchases': total_purchases,
        'total_sales': total_sales,
        'purchase_amount': purchase_amount,
        'sales_revenue': sales_revenue,
    }

    return render(request, 'dashboard/home.html', context)


@login_required
def low_stock_products(request):
    low_stock = Stock.objects.select_related('product').filter(
        quantity__lte=F('product__reorder_level')
    )

    return render(request, 'dashboard/low_stock.html', {
        'low_stock': low_stock,
        'total_low_stock': low_stock.count()
    })