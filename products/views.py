from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from .models import Category, Product, Review  
from .forms import ReviewForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages


def product_list(request, category_slug=None):
    category = None
    categories = Category.objects.all()
    products = Product.objects.filter(available=True)
    
    # Фильтрация по категории
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)
    
    # Поиск
    search_query = request.GET.get('search', '')
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(supplier__icontains=search_query)
        )
    
    # Сортировка
    sort_by = request.GET.get('sort_by', 'name')
    if sort_by == 'price_asc':
        products = products.order_by('price')
    elif sort_by == 'price_desc':
        products = products.order_by('-price')
    elif sort_by == 'newest':
        products = products.order_by('-created')
    else:
        products = products.order_by('name')
    
    # Пагинация (пока без пагинации, можно добавить позже)
    
    context = {
        'category': category,
        'categories': categories,
        'products': products,
        'search_query': search_query,
        'sort_by': sort_by,
    }
    
    return render(request, 'products/product_list.html', context)

def product_detail(request, category_slug, product_slug):
    product = get_object_or_404(
        Product,
        category__slug=category_slug,
        slug=product_slug,
        available=True
    )
    
    # Похожие товары
    similar_products = Product.objects.filter(
        category=product.category,
        available=True
    ).exclude(id=product.id)[:4]
    
    # Отзывы
    reviews = product.reviews.all().order_by('-created')
    
    context = {
        'product': product,
        'similar_products': similar_products,
        'reviews': reviews,
    }
    
    return render(request, 'products/product_detail.html', context)


@login_required
def add_review(request, product_id):
    """Добавление отзыва к товару"""
    product = get_object_or_404(Product, id=product_id)
    
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.product = product
            review.user = request.user
            review.save()
            messages.success(request, 'Ваш отзыв добавлен!')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        messages.error(request, 'Неверный метод запроса')
    
    return redirect('products:detail', 
                    category_slug=product.category.slug, 
                    product_slug=product.slug)


@login_required
def delete_review(request, review_id):
    """Удаление отзыва"""
    review = get_object_or_404(Review, id=review_id)
    
    # Проверяем, что отзыв принадлежит текущему пользователю
    if review.user != request.user:
        messages.error(request, 'Вы не можете удалить этот отзыв')
        return redirect('products:detail', 
                        category_slug=review.product.category.slug, 
                        slug=review.product.slug)
    
    if request.method == 'POST':
        product = review.product
        review.delete()
        messages.success(request, 'Отзыв удален')
        return redirect('products:detail', 
                        category_slug=product.category.slug, 
                        slug=product.slug)
    
    # Если не POST, возвращаем на страницу товара
    return redirect('products:detail', 
                    category_slug=review.product.category.slug, 
                    slug=review.product.slug)