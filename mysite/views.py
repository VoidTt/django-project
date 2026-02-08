from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return render(request,'main/home.html')
def index(request):
    context ={
    'title': 'Магазин Django',
    'context': 'MY SHOP ON JANGO',
    'header': 'SHOP HOME'
    }
def product_list(request, category_slug=None):
    """Отображает список товаров"""
    category = None
    # categories = Category.objects.all()
    # products = Product.objects.filter(available=True)

    # if category_slug:
    #     category = get_object_or_404(Category, slug=category_slug)
    #     products = products.filter(category=category)
    #
    # return render (request, 'products/list.html',{
    #     'category': category,
    #     'categories': categories,
    #     'products':products
    # })
