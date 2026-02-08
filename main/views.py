from django.shortcuts import render, get_object_or_404
from .models import Category, Product

def home(request):
    new_products = Product.objects.filter(available=True).order_by('-created')[:6]
    return render(request, 'main/home.html', {'new_products': new_products})

def product_list(request, category_slug=None):
    category = None
    categories = Category.objects.all()
    products = Product.objects.filter(available=True)
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)
    return render(request, 'products/list.html', {
        'category': category,
        'categories': categories,
        'products': products
    })

def product_detail(request, id, slug):
    product = get_object_or_404(Product, id=id, slug=slug, available=True)
    return render(request, 'products/detail.html', {'product': product})
