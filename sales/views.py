from decimal import Decimal, InvalidOperation
from datetime import date

from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db import transaction
from django.utils import timezone

from .models import Sale, SaleItem
from products.models import Product
from inventory.models import Stock
from accounts.decorators import staff_required


@login_required
def sale_list(request):
    sales = Sale.objects.select_related(
        'created_by'
    ).order_by('-id')

    return render(request, 'sales/sale_list.html', {
        'sales': sales
    })


# SALES INVOICE DETAILS
@login_required
def sale_detail(request, sale_id):
    sale = get_object_or_404(
        Sale.objects.select_related(
            'created_by'
        ).prefetch_related(
            'items__product'
        ),
        id=sale_id
    )

    return render(request, 'sales/sale_detail.html', {
        'sale': sale,
        'items': sale.items.all()
    })


@login_required
@staff_required
def add_sale(request):
    products = Product.objects.filter(is_active=True)

    if request.method == 'POST':
        try:
            invoice_number = request.POST.get(
                'invoice_number', ''
            ).strip()

            customer_name = request.POST.get(
                'customer_name', ''
            ).strip()

            customer_phone = request.POST.get(
                'customer_phone', ''
            ).strip()

            sale_date = request.POST.get('sale_date')

            product_ids = request.POST.getlist('product')
            quantities = request.POST.getlist('quantity')
            prices = request.POST.getlist('unit_price')

            if not invoice_number or not customer_name:
                raise ValueError(
                    'Invoice and customer name are required.'
                )

            if not sale_date:
                raise ValueError('Sale date is required.')

            date.fromisoformat(sale_date)

            if Sale.objects.filter(
                invoice_number=invoice_number
            ).exists():
                raise ValueError('Invoice number already exists!')

            if not product_ids:
                raise ValueError('Add at least one product.')

            if not (
                len(product_ids) == len(quantities) == len(prices)
            ):
                raise ValueError('Invalid product details.')

            if len(product_ids) != len(set(product_ids)):
                raise ValueError(
                    'Same product cannot be added twice.'
                )

            with transaction.atomic():

                sale = Sale.objects.create(
                    invoice_number=invoice_number,
                    customer_name=customer_name,
                    customer_phone=customer_phone,
                    sale_date=sale_date,
                    created_by=request.user
                )

                total = Decimal('0.00')

                for product_id, quantity, price in zip(
                    product_ids, quantities, prices
                ):

                    quantity = int(quantity)
                    price = Decimal(price)

                    if quantity <= 0 or price <= 0:
                        raise ValueError(
                            'Enter valid quantity and price.'
                        )

                    product = Product.objects.get(
                        id=product_id,
                        is_active=True
                    )

                    stock = Stock.objects.select_for_update().get(
                        product=product
                    )

                    if stock.quantity < quantity:
                        raise ValueError(
                            f'Insufficient stock for {product.name}. '
                            f'Available: {stock.quantity}'
                        )

                    subtotal = quantity * price

                    SaleItem.objects.create(
                        sale=sale,
                        product=product,
                        quantity=quantity,
                        unit_price=price,
                        subtotal=subtotal
                    )

                    stock.quantity -= quantity
                    stock.save()

                    total += subtotal

                sale.total_amount = total
                sale.save()

            messages.success(
                request,
                'Sale completed and stock updated successfully!'
            )

            return redirect('sale_list')

        except (
            ValueError,
            InvalidOperation,
            Product.DoesNotExist,
            Stock.DoesNotExist
        ) as error:

            messages.error(request, str(error))

    return render(request, 'sales/add_sale.html', {
        'products': products,
        'today': timezone.localdate()
    })