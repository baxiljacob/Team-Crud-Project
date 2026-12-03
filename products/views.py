from django.shortcuts import render, redirect


# Create your views here.

from django.contrib import messages
from .forms import ProductForm
from .models import Product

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

def product_list(request):
    products = Product.objects.all().order_by('id')

    return render(
        request,
        'products/product_list.html',
        {'products': products}
    )