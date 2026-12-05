from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from .models import Supplier
from accounts.decorators import manager_required


@login_required
def supplier_list(request):
    suppliers = Supplier.objects.all()

    search_query = request.GET.get('search', '')

    if search_query:
        suppliers = suppliers.filter(
            name__icontains=search_query
        ) | suppliers.filter(
            company_name__icontains=search_query
        )

    return render(request, 'suppliers/supplier_list.html', {
        'suppliers': suppliers,
        'total_suppliers': suppliers.count(),
        'search_query': search_query,
    })


@login_required
@manager_required
def add_supplier(request):
    if request.method == 'POST':
        Supplier.objects.create(
            name=request.POST.get('name'),
            company_name=request.POST.get('company_name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            address=request.POST.get('address'),
            gst_number=request.POST.get('gst_number'),
        )

        messages.success(request, 'Supplier added successfully!')
        return redirect('supplier_list')

    return render(request, 'suppliers/add_supplier.html')


@login_required
@manager_required
def edit_supplier(request, supplier_id):
    supplier = get_object_or_404(Supplier, id=supplier_id)

    if request.method == 'POST':
        supplier.name = request.POST.get('name')
        supplier.company_name = request.POST.get('company_name')
        supplier.email = request.POST.get('email')
        supplier.phone = request.POST.get('phone')
        supplier.address = request.POST.get('address')
        supplier.gst_number = request.POST.get('gst_number')

        supplier.save()

        messages.success(request, 'Supplier updated successfully!')
        return redirect('supplier_list')

    return render(request, 'suppliers/edit_supplier.html', {
        'supplier': supplier
    })


@login_required
@manager_required
def delete_supplier(request, supplier_id):
    supplier = get_object_or_404(Supplier, id=supplier_id)

    if request.method == 'POST':
        supplier.delete()
        messages.success(request, 'Supplier deleted successfully!')

    return redirect('supplier_list')