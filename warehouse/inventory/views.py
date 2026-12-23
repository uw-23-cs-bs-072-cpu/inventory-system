from django.contrib import messages
from django.shortcuts import render, redirect

CATEGORIES = ['Electronics', 'Stationery', 'Furniture']
LOW_STOCK_LIMIT = 10

# Sample data kept in memory: new products disappear when the server restarts.
PRODUCTS = [
    {'id': 101, 'name': 'Monitor', 'category': 'Electronics', 'quantity': 25, 'price': 12000},
    {'id': 102, 'name': 'Keyboard', 'category': 'Electronics', 'quantity': 6, 'price': 2500},
    {'id': 103, 'name': 'Notebook', 'category': 'Stationery', 'quantity': 200, 'price': 150},
    {'id': 104, 'name': 'Office Chair', 'category': 'Furniture', 'quantity': 0, 'price': 8500},
]


def product_list(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        category = request.POST.get('category')
        try:
            quantity = int(request.POST.get('quantity', ''))
            price = float(request.POST.get('price', ''))
        except ValueError:
            quantity = price = -1

        if name and category in CATEGORIES and quantity >= 0 and price >= 0:
            PRODUCTS.append({
                'id': max((p['id'] for p in PRODUCTS), default=100) + 1,
                'name': name, 'category': category,
                'quantity': quantity, 'price': price,
                'description': request.POST.get('description', ''),
            })
            messages.success(request, f'{name} was added.')
        else:
            messages.error(request, 'Product not saved. Check all fields.')
        return redirect('product_list')

    low = sum(0 < p['quantity'] <= LOW_STOCK_LIMIT for p in PRODUCTS)
    out = sum(p['quantity'] == 0 for p in PRODUCTS)
    return render(request, 'inventory/products.html', {
        'products': PRODUCTS, 'categories': CATEGORIES,
        'low_limit': LOW_STOCK_LIMIT, 'low': low, 'out': out,
    })
