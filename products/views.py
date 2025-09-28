from django.shortcuts import render, get_object_or_404
from .models import Category, Product

def product_list_view(request):
    """A view to display products grouped by category."""
    # Corrected filter to use the 'products' related_name from the model
    categories = Category.objects.filter(products__isnull=False).distinct()
    context = {'categories': categories}
    return render(request, 'products/product_list.html', context)

def product_detail_view(request, pk):
    """A view to display the details of a single product."""
    product = get_object_or_404(Product, pk=pk)
    context = {'product': product}
    return render(request, 'products/product_detail.html', context)

