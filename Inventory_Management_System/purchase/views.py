from django.shortcuts import render, redirect, get_object_or_404
from .models import Purchase
from product.models import Product


def add_stock(request):
    products = Product.objects.all()
    if request.method == "POST":
        product_id = request.POST['product']
        # Handle potential supplier field from a full form if needed
        # supplier = request.POST.get('supplier', '') 
        quantity = int(request.POST['quantity'])
        product = Product.objects.get(id=product_id)
        # Assuming you've fixed the stock field consistency
        product.stock += quantity
        product.save()
        Purchase.objects.create(product=product, quantity=quantity)
        return redirect('add_stock')
    return render(request, 'purchase/add_stock.html', {'products': products})
        
    

def purchase_list(request):
    """Lists all purchases in a simple table."""
    purchases = Purchase.objects.all().order_by('-purchase_date')
    # You will need to create a template at purchase/list.html
    return render(request, 'purchase/list.html', {'purchases': purchases})

def add_purchase(request):
    products = Product.objects.all()
    if request.method == "POST":
        product_id = request.POST['product']
        quantity = int(request.POST['quantity'])
        # The 'supplier' field seems to be optional in your model's save method, 
        # but required in the view logic below. You might need to adjust the form 
        # or the model/view to handle it consistently.
        supplier = request.POST.get('supplier', '') # Use .get with a default if not required in form
        product = Product.objects.get(id=product_id)
        # Assuming you've fixed the stock field consistency in the Purchase model's save method

        # The Purchase model in the snippet does not have total_cost, so we remove it
        # total_cost = product.price * quantity 
        
        Purchase.objects.create(
            product=product,
            quantity=quantity,
            supplier=supplier,
            # total_cost=total_cost # Remove if not in model
        )
        return redirect('purchase_list') # Or wherever you want to go after success

    # CRITICAL FIX: Use the correct template name
    return render(request, 'purchase/add_stock.html', {'products': products})

def delete_purchase(request, id):
    purchase = get_object_or_404(Purchase, id=id)
    purchase.product.stock -= purchase.quantity
    purchase.product.save()
    purchase.delete()
    return redirect('purchase_list')