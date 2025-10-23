# product/views.py
from django.shortcuts import render, get_object_or_404, redirect
from .models import Product
from company.models import Company # Import Company to populate dropdowns

def product_list(request):
    # This view acts as the E-commerce shop front
    products = Product.objects.all().select_related('company').order_by('name')
    return render(request, 'product/list.html', {'products': products})

def add_product(request):
    companies = Company.objects.all() # For the dropdown
    if request.method == 'POST':
        name = request.POST.get('name')
        company_id = request.POST.get('company')
        price = request.POST.get('price')
        stock = request.POST.get('stock')
        image=request.FILES.get('image')

        company_instance = get_object_or_404(Company, id=company_id)
        
        Product.objects.create(
            name=name,
            product_image=image,
            company=company_instance,
            price=float(price),
            stock=int(stock)
        )
        return redirect('product_list')
    
    return render(request, 'product/add.html', {'companies': companies})

def edit_product(request, id):
    product = get_object_or_404(Product, id=id)
    companies = Company.objects.all() # For the dropdown
    
    if request.method == 'POST':
        product.name = request.POST.get('name')
        product.company = get_object_or_404(Company, id=request.POST.get('company'))
        product.price = float(request.POST.get('price'))
        product.stock = int(request.POST.get('stock'))
        new_image=request.FILES.get('image')
        if new_image:
            product.product_image=new_image
        product.save()
        return redirect('product_list')
    
    return render(request, 'product/edit.html', {'product': product, 'companies': companies})

def delete_product(request, id):
    product = get_object_or_404(Product, id=id)
    # Note: No POST check, assumes link uses GET. Use POST for a safer real-world delete.
    product.delete()
    return redirect('product_list')