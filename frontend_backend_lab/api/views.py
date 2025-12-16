from django.http import JsonResponse
from django.shortcuts import render

def products(request):
    products_list = [
        {"id": 1, "name": "Produkt A", "price": 10},
        {"id": 2, "name": "Produkt B", "price": 20},
        {"id": 3, "name": "Produkt C", "price": 30},
    ]
    return JsonResponse(products_list, safe=False)

def index(request):
    return render(request, 'index.html')
