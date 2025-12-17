from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.contrib import messages
from products.models import Product
from .cart import Cart
from .forms import CartAddProductForm

@require_POST
def cart_add(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    
    if product.stock <= 0 or not product.available:
        messages.error(request, 'Товар временно отсутствует')
        return redirect('products:list')
    
    form = CartAddProductForm(request.POST)
    if form.is_valid():
        cd = form.cleaned_data
        cart.add(
            product=product,
            quantity=cd['quantity'],
            override_quantity=cd['override']
        )
        messages.success(request, f'Товар "{product.name}" добавлен в корзину')
    
    return redirect('cart:detail')

def cart_remove(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    messages.success(request, f'Товар "{product.name}" удален из корзины')
    return redirect('cart:detail')

def cart_detail(request):
    cart = Cart(request)
    
    # Обновляем информацию о наличии товаров
    for item in cart:
        product = Product.objects.get(id=item['product'].id)
        if product.stock <= 0 or not product.available:
            messages.warning(request, f'Товар "{product.name}" временно отсутствует')
    
    return render(request, 'cart/detail.html', {'cart': cart})

def cart_clear(request):
    cart = Cart(request)
    cart.clear()
    messages.success(request, 'Корзина очищена')
    return redirect('cart:detail')