
from django.shortcuts import render, redirect, get_object_or_404

from django.contrib import messages
from .forms import ProductForm
from .models import Product


# Create Product
def product_create(request):

    if request.method == 'POST':
        form = ProductForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Product added successfully!')
            return redirect('product_create')

    else:
        form = ProductForm()

    return render(
        request,
        'products/product_form.html',
        {'form': form}
    )


# Read Products
def product_list(request):
    products = Product.objects.all().order_by('id')

    return render(
        request,
        'products/product_list.html',
        {'products': products}
    )


# Delete Product
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)

    if request.method == 'POST':
        product.delete()
        messages.success(request, 'Product deleted successfully!')
        return redirect('product_list')

    return render(
        request,
        'products/product_confirm_delete.html',
        {'product': product}
    )
