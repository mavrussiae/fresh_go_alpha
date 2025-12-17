from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from cart.cart import Cart
from .models import Order, OrderItem
from .forms import OrderCreateForm
from products.models import Product

@login_required
def order_create(request):
    cart = Cart(request)
    
    if len(cart) == 0:
        messages.warning(request, 'Ваша корзина пуста')
        return redirect('products:list')
    
    # Проверяем наличие товаров
    unavailable_products = []
    for item in cart:
        product = Product.objects.get(id=item['product'].id)
        if product.stock < item['quantity'] or not product.available:
            unavailable_products.append(product.name)
    
    if unavailable_products:
        messages.error(request, f'Следующие товары недоступны: {", ".join(unavailable_products)}')
        return redirect('cart:detail')
    
    if request.method == 'POST':
        form = OrderCreateForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            
            if request.user.is_authenticated:
                order.user = request.user
            
            # ВЫЧИСЛЯЕМ общую стоимость из корзины
            total_cost = cart.get_total_price()
            order.total_cost = total_cost
            
            # 1. Сохраняем заказ (с total_cost)
            order.save()
            
            # 2. Создаем OrderItem для каждого товара в корзине
            for item in cart:
                product = item['product']
                quantity = item['quantity']
                price = item['price']
                
                OrderItem.objects.create(
                    order=order,
                    product=product,
                    price=price,
                    quantity=quantity
                )
                
                # Уменьшаем остаток на складе
                product.stock -= quantity
                if product.stock <= 0:
                    product.available = False
                product.save()
            
            # 3. Очищаем корзину
            cart.clear()
            
            messages.success(request, f'Заказ #{order.id} успешно оформлен!')
            return redirect('orders:created', order_id=order.id)
    else:
        # Заполняем форму данными пользователя, если он авторизован
        initial_data = {}
        if request.user.is_authenticated:
            user = request.user
            initial_data = {
                'first_name': user.first_name,
                'last_name': user.last_name,
                'email': user.email,
                'phone': getattr(user, 'phone_number', ''),  # используем getattr на случай отсутствия поля
                'address': getattr(user, 'address', ''),
            }
        
        form = OrderCreateForm(initial=initial_data)
    
    context = {
        'cart': cart,
        'form': form,
    }
    
    return render(request, 'orders/create.html', context)

@login_required
def order_created(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    
    # Проверяем, что заказ принадлежит текущему пользователю
    if order.user and order.user != request.user:
        messages.error(request, 'У вас нет доступа к этому заказу')
        return redirect('core:home')
    
    return render(request, 'orders/created.html', {'order': order})

@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user).order_by('-created')
    return render(request, 'orders/history.html', {'orders': orders})

@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    
    # Проверяем, что заказ принадлежит текущему пользователю
    if order.user != request.user:
        messages.error(request, 'У вас нет доступа к этому заказу')
        return redirect('core:home')
    
    return render(request, 'orders/detail.html', {'order': order})