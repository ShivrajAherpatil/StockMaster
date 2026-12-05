from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db import transaction
from django.utils import timezone

from decimal import Decimal, InvalidOperation
from datetime import date

from .models import Purchase, PurchaseItem
from suppliers.models import Supplier
from products.models import Product
from inventory.models import Stock
from accounts.decorators import manager_required


@login_required
def purchase_list(request):
    purchases = Purchase.objects.select_related(
        'supplier', 'created_by'
    ).order_by('-id')

    return render(request, 'purchases/purchase_list.html', {
        'purchases': purchases
    })


# PURCHASE INVOICE DETAILS
@login_required
def purchase_detail(request, purchase_id):
    purchase = get_object_or_404(
        Purchase.objects.select_related(
            'supplier', 'created_by'
        ).prefetch_related(
            'items__product'
        ),
        id=purchase_id
    )

    return render(request, 'purchases/purchase_detail.html', {
        'purchase': purchase,
        'items': purchase.items.all()
    })


@login_required
@manager_required
def add_purchase(request):
    suppliers = Supplier.objects.filter(is_active=True)
    products = Product.objects.filter(is_active=True)

    if request.method == 'POST':
        try:
            supplier_id = request.POST.get('supplier')

            invoice_number = request.POST.get(
                'invoice_number', ''
            ).strip()

            purchase_date = request.POST.get('purchase_date')

            product_ids = request.POST.getlist('product')
            quantities = request.POST.getlist('quantity')
            prices = request.POST.getlist('unit_price')

            if not invoice_number:
                raise ValueError('Invoice number is required.')

            if not purchase_date:
                raise ValueError('Purchase date is required.')

            date.fromisoformat(purchase_date)

            if Purchase.objects.filter(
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
                raise ValueError('Same product cannot be added twice.')

            with transaction.atomic():

                supplier = Supplier.objects.get(
                    id=supplier_id,
                    is_active=True
                )

                purchase = Purchase.objects.create(
                    supplier=supplier,
                    invoice_number=invoice_number,
                    purchase_date=purchase_date,
                    created_by=request.user
                )

                total = Decimal('0.00')

                for product_id, quantity, price in zip(
                    product_ids, quantities, prices
                ):
                    quantity = int(quantity)
                    price = Decimal(price)

                    if quantity <= 0 or price < 0:
                        raise ValueError(
                            'Enter valid quantity and price.'
                        )

                    product = Product.objects.get(
                        id=product_id,
                        is_active=True
                    )

                    subtotal = quantity * price

                    PurchaseItem.objects.create(
                        purchase=purchase,
                        product=product,
                        quantity=quantity,
                        unit_price=price,
                        subtotal=subtotal
                    )

                    stock, created = Stock.objects.get_or_create(
                        product=product
                    )

                    stock.quantity += quantity
                    stock.save()

                    total += subtotal

                purchase.total_amount = total
                purchase.save()

            messages.success(
                request,
                'Purchase added and stock updated successfully!'
            )

            return redirect('purchase_list')

        except (
            ValueError,
            InvalidOperation,
            Supplier.DoesNotExist,
            Product.DoesNotExist
        ) as error:
            messages.error(request, str(error))

    return render(request, 'purchases/add_purchase.html', {
        'suppliers': suppliers,
        'products': products,
        'today': timezone.localdate()
    })