from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from .models import Product, Category
from accounts.decorators import manager_required


@login_required
def product_list(request):
    products = Product.objects.select_related('category').all()
    categories = Category.objects.all()

    search_query = request.GET.get('search', '')
    category_id = request.GET.get('category', '')

    if search_query:
        products = products.filter(
            name__icontains=search_query
        ) | products.filter(
            sku__icontains=search_query
        )

    if category_id:
        products = products.filter(category_id=category_id)

    context = {
        'products': products,
        'total_products': products.count(),
        'categories': categories,
        'search_query': search_query,
        'selected_category': category_id,
    }

    return render(request, 'products/product_list.html', context)


@login_required
@manager_required
def add_product(request):
    categories = Category.objects.all()

    if request.method == 'POST':
        name = request.POST.get('name')
        sku = request.POST.get('sku')
        category_id = request.POST.get('category')
        purchase_price = request.POST.get('purchase_price')
        selling_price = request.POST.get('selling_price')
        reorder_level = request.POST.get('reorder_level')
        description = request.POST.get('description')

        if Product.objects.filter(sku=sku).exists():
            messages.error(request, 'SKU already exists!')
        else:
            Product.objects.create(
                name=name,
                sku=sku,
                category_id=category_id,
                purchase_price=purchase_price,
                selling_price=selling_price,
                reorder_level=reorder_level,
                description=description
            )

            messages.success(request, 'Product added successfully!')
            return redirect('product_list')

    return render(request, 'products/add_product.html', {
        'categories': categories
    })


@login_required
@manager_required
def edit_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    categories = Category.objects.all()

    if request.method == 'POST':
        sku = request.POST.get('sku')

        if Product.objects.filter(sku=sku).exclude(id=product.id).exists():
            messages.error(request, 'SKU already exists!')
        else:
            product.name = request.POST.get('name')
            product.sku = sku
            product.category_id = request.POST.get('category')
            product.purchase_price = request.POST.get('purchase_price')
            product.selling_price = request.POST.get('selling_price')
            product.reorder_level = request.POST.get('reorder_level')
            product.description = request.POST.get('description')

            product.save()

            messages.success(request, 'Product updated successfully!')
            return redirect('product_list')

    return render(request, 'products/edit_product.html', {
        'product': product,
        'categories': categories
    })


@login_required
@manager_required
def delete_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if request.method == 'POST':
        product.delete()
        messages.success(request, 'Product deleted successfully!')
        return redirect('product_list')

    return redirect('product_list')