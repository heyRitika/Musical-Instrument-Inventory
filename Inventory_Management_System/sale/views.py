# sale/views.py
from django.shortcuts import render, get_object_or_404, redirect
from product.models import Product
from .models import Sale,SaleItem # For Sale record creation (optional, but good practice)
from django.utils import timezone
from django.db import transaction

# Simple session cart structure:
# request.session['cart'] = { product_id: { 'name':..., 'price':..., 'qty': N } }

def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart = request.session.get('cart', {})
    product_id_str = str(product_id)

    item = cart.get(product_id_str, {'name': product.name, 'price': float(product.price), 'qty': 0})
    
    # Check if stock is available for adding one more
    if product.stock <= item['qty']:
        # Not enough stock
        # (Optional: Add a message framework call here)
        return redirect('product_list')

    item['qty'] += 1
    cart[product_id_str] = item
    request.session['cart'] = cart
    request.session.modified = True
    return redirect('view_cart')

def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    cart.pop(str(product_id), None)
    request.session['cart'] = cart
    request.session.modified = True
    return redirect('view_cart')

def change_quantity(request, product_id):
    if request.method == 'POST':
        try:
            new_qty = int(request.POST.get('qty', 0))
            if new_qty < 1:
                return redirect('remove_from_cart', product_id=product_id)
        except (ValueError, TypeError):
            return redirect('view_cart')

        product = get_object_or_404(Product, id=product_id)
        cart = request.session.get('cart', {})
        product_id_str = str(product_id)

        if product_id_str in cart:
            # Check stock before setting new quantity
            if new_qty > product.stock: # **Corrected: used product.stock**
                new_qty = product.stock
                # (Optional: Add a message about stock limit)

            cart[product_id_str]['qty'] = new_qty
            request.session['cart'] = cart
            request.session.modified = True

    return redirect('view_cart')

def view_cart(request):
    cart = request.session.get('cart', {})
    items = []
    total = 0
    for pid, data in cart.items():
        subtotal = data['price'] * data['qty']
        items.append({'product_id': pid, 'name': data['name'], 'price': data['price'], 'qty': data['qty'], 'subtotal': subtotal})
        total += subtotal
    return render(request, 'sale/cart.html', {'items': items, 'total': total})

def checkout(request):
    cart = request.session.get('cart', {})
    if not cart:
        return redirect('product_list')

    items_to_save = []
    final_total = 0

    # 1. FIRST PASS: Prepare items list and calculate total
    for pid, data in cart.items():
        product = get_object_or_404(Product, id=int(pid)) 
        qty = data['qty']
        
        if product.stock < qty:
            qty = product.stock # Limit sale to available stock
            
        if qty <= 0:
            continue
            
        subtotal = float(product.price) * qty
        
        items_to_save.append({
            'product': product, 
            'qty': qty, 
            'subtotal': subtotal
        })
        
        final_total += subtotal
    
    if not items_to_save:
        request.session['cart'] = {}
        request.session.modified = True
        return redirect('product_list')

    
    with transaction.atomic():
        # CREATE THE MASTER SALE OBJECT (Uses 'customer_name' and 'total_amount')
        master_sale = Sale.objects.create(
            customer_name="Guest Customer", 
            total_amount=final_total 
        )
        
        # Iterate and create Sale Item records + update stock
        bill_items_for_template = []
        for item_data in items_to_save:
            product = item_data['product']
            qty = item_data['qty']
            subtotal = item_data['subtotal']
            
            # Create SaleItem (Links to the master_sale)
            SaleItem.objects.create(
                sale=master_sale, 
                product=product,
                quantity=qty,
                price=product.price, 
                subtotal=subtotal
            )
            
            # Reduce product stock and save
            product.stock = max(0, product.stock - qty)
            product.save()
            
            bill_items_for_template.append(item_data)

    # 3. CLEAR THE CART
    request.session['cart'] = {}
    request.session.modified = True

    # 4. PREPARE BILL CONTEXT FOR RENDER
    bill = {
        'bill_no': f"BILL{master_sale.id}",
        'date': master_sale.sale_date.strftime('%Y-%m-%d %H:%M'),
        'items': bill_items_for_template,
        'total': master_sale.total_amount
    }

    return render(request, 'sale/bill.html', {'bill': bill})