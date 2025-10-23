from django.shortcuts import render, redirect, get_object_or_404
from .models import Company

def company_list(request):
    companies = Company.objects.all()
    return render(request, 'company/list.html', {'companies': companies})

def add_company(request):
    if request.method == "POST":
        name = request.POST['name']
        brand = request.POST['brand']
        price = request.POST['price']
        Company.objects.create(name=name, brand=brand, price=price)
        return redirect('company_list')
    return render(request, 'company/add.html')

def edit_company(request, id):
    company = get_object_or_404(Company, id=id)
    if request.method == "POST":
        company.name = request.POST['name']
        company.brand = request.POST['brand']
        company.price = request.POST['price']
        company.save()
        return redirect('company_list')
    return render(request, 'company/edit.html', {'company': company})

def delete_company(request, id):
    company = get_object_or_404(Company, id=id)
    company.delete()
    return redirect('company_list')