import os
import sys
import django
from django.core.files import File
from io import BytesIO
import requests

# Настройка Django
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'freshgo_project.settings')
django.setup()

from django.contrib.auth import get_user_model
from products.models import Category, Product, Review
from orders.models import Order, OrderItem
from cart.models import Cart, CartItem

User = get_user_model()

def create_categories():
    """Создаем категории товаров"""
    
    categories = [
        {
            'name': 'Овощи',
            'slug': 'vegetables',
            'description': 'Свежие овощи с местных ферм'
        },
        {
            'name': 'Фрукты',
            'slug': 'fruits',
            'description': 'Сезонные фрукты и ягоды'
        },
        {
            'name': 'Молочные продукты',
            'slug': 'dairy',
            'description': 'Молоко, сыры, йогурты'
        },
        {
            'name': 'Мясо и птица',
            'slug': 'meat',
            'description': 'Свежее мясо и птица'
        },
        {
            'name': 'Рыба и морепродукты',
            'slug': 'fish',
            'description': 'Свежая рыба и морепродукты'
        },
        {
            'name': 'Бакалея',
            'slug': 'grocery',
            'description': 'Крупы, макароны, специи'
        },
        {
            'name': 'Напитки',
            'slug': 'drinks',
            'description': 'Соки, вода, чай, кофе'
        },
        {
            'name': 'Хлеб и выпечка',
            'slug': 'bakery',
            'description': 'Свежий хлеб и выпечка'
        },
        {
            'name': 'Полуфабрикаты',
            'slug': 'semi-finished',
            'description': 'Готовые блюда и заготовки'
        },
        {
            'name': 'Эко-продукты',
            'slug': 'eco',
            'description': 'Органические продукты'
        },
    ]
    
    for cat_data in categories:
        category, created = Category.objects.get_or_create(
            slug=cat_data['slug'],
            defaults={
                'name': cat_data['name'],
                'description': cat_data['description']
            }
        )
        if created:
            print(f'Создана категория: {category.name}')
    
    return Category.objects.all()

def create_products():
    """Создаем тестовые продукты"""
    
    categories = Category.objects.all()
    
    products_data = [
        # Овощи
        {
            'category': categories.get(slug='vegetables'),
            'name': 'Картофель молодой',
            'slug': 'potato-young',
            'description': 'Молодой картофель с фермы, идеален для жарки и варки',
            'price': 89.90,
            'supplier': 'Ферма "Зеленый край"',
            'stock': 150
        },
        {
            'category': categories.get(slug='vegetables'),
            'name': 'Помидоры черри',
            'slug': 'tomato-cherry',
            'description': 'Сладкие помидоры черри, идеальны для салатов',
            'price': 249.90,
            'supplier': 'Теплицы "Солнечные"',
            'stock': 75
        },
        {
            'category': categories.get(slug='vegetables'),
            'name': 'Огурцы грунтовые',
            'slug': 'cucumber-ground',
            'description': 'Свежие грунтовые огурцы, хрустящие и ароматные',
            'price': 129.90,
            'supplier': 'Ферма "Огородник"',
            'stock': 120
        },
        {
            'category': categories.get(slug='vegetables'),
            'name': 'Морковь свежая',
            'slug': 'carrot-fresh',
            'description': 'Сладкая морковь, богатая витаминами',
            'price': 79.90,
            'supplier': 'Ферма "Зеленый край"',
            'stock': 200
        },
        {
            'category': categories.get(slug='vegetables'),
            'name': 'Лук репчатый',
            'slug': 'onion-bulb',
            'description': 'Золотистый репчатый лук, отборный',
            'price': 69.90,
            'supplier': 'Ферма "Огородник"',
            'stock': 180
        },
        
        # Фрукты
        {
            'category': categories.get(slug='fruits'),
            'name': 'Яблоки Голден',
            'slug': 'apples-golden',
            'description': 'Сладкие яблоки сорта Голден, идеальны для десертов',
            'price': 149.90,
            'supplier': 'Сад "Яблочный рай"',
            'stock': 100
        },
        {
            'category': categories.get(slug='fruits'),
            'name': 'Бананы',
            'slug': 'bananas',
            'description': 'Спелые бананы, богатые калием',
            'price': 89.90,
            'supplier': 'Импортные фрукты',
            'stock': 150
        },
        {
            'category': categories.get(slug='fruits'),
            'name': 'Апельсины',
            'slug': 'oranges',
            'description': 'Сочные апельсины, источник витамина C',
            'price': 199.90,
            'supplier': 'Импортные фрукты',
            'stock': 80
        },
        {
            'category': categories.get(slug='fruits'),
            'name': 'Клубника',
            'slug': 'strawberry',
            'description': 'Свежая клубника, сладкая и ароматная',
            'price': 399.90,
            'supplier': 'Ягодная ферма',
            'stock': 40
        },
        {
            'category': categories.get(slug='fruits'),
            'name': 'Виноград Кишмиш',
            'slug': 'grapes-kishmish',
            'description': 'Сладкий виноград без косточек',
            'price': 299.90,
            'supplier': 'Виноградники "Солнечные"',
            'stock': 60
        },
        
        # Молочные продукты
        {
            'category': categories.get(slug='dairy'),
            'name': 'Молоко 3.2%',
            'slug': 'milk-32',
            'description': 'Пастеризованное молоко, 1 литр',
            'price': 89.90,
            'supplier': 'Молочная ферма "Буренка"',
            'stock': 200
        },
        {
            'category': categories.get(slug='dairy'),
            'name': 'Сыр Российский',
            'slug': 'cheese-russian',
            'description': 'Твердый сыр, 500г',
            'price': 349.90,
            'supplier': 'Сыроварня "Сырный дом"',
            'stock': 50
        },
        {
            'category': categories.get(slug='dairy'),
            'name': 'Йогурт натуральный',
            'slug': 'yogurt-natural',
            'description': 'Натуральный йогурт без добавок, 500г',
            'price': 129.90,
            'supplier': 'Молочная ферма "Буренка"',
            'stock': 120
        },
        {
            'category': categories.get(slug='dairy'),
            'name': 'Творог 9%',
            'slug': 'cottage-cheese-9',
            'description': 'Деревенский творог, 500г',
            'price': 189.90,
            'supplier': 'Молочная ферма "Буренка"',
            'stock': 80
        },
        {
            'category': categories.get(slug='dairy'),
            'name': 'Сметана 20%',
            'slug': 'sour-cream-20',
            'description': 'Домашняя сметана, 400г',
            'price': 119.90,
            'supplier': 'Молочная ферма "Буренка"',
            'stock': 100
        },
        
        # Мясо и птица
        {
            'category': categories.get(slug='meat'),
            'name': 'Куриное филе',
            'slug': 'chicken-fillet',
            'description': 'Свежее куриное филе, 1кг',
            'price': 349.90,
            'supplier': 'Птицефабрика "Курочка"',
            'stock': 60
        },
        {
            'category': categories.get(slug='meat'),
            'name': 'Говядина вырезка',
            'slug': 'beef-tenderloin',
            'description': 'Нежная говяжья вырезка, 1кг',
            'price': 899.90,
            'supplier': 'Мясная ферма "Бычок"',
            'stock': 30
        },
        {
            'category': categories.get(slug='meat'),
            'name': 'Свиная шея',
            'slug': 'pork-neck',
            'description': 'Сочная свиная шея для шашлыка, 1кг',
            'price': 499.90,
            'supplier': 'Мясная ферма "Бычок"',
            'stock': 40
        },
        {
            'category': categories.get(slug='meat'),
            'name': 'Фарш куриный',
            'slug': 'chicken-mince',
            'description': 'Свежий куриный фарш, 500г',
            'price': 199.90,
            'supplier': 'Птицефабрика "Курочка"',
            'stock': 70
        },
        {
            'category': categories.get(slug='meat'),
            'name': 'Колбаса докторская',
            'slug': 'sausage-doctor',
            'description': 'Вареная колбаса высшего сорта, 500г',
            'price': 299.90,
            'supplier': 'Колбасный цех "Мясник"',
            'stock': 90
        },
        
        # Рыба и морепродукты
        {
            'category': categories.get(slug='fish'),
            'name': 'Форель свежая',
            'slug': 'trout-fresh',
            'description': 'Свежая форель, 1кг',
            'price': 699.90,
            'supplier': 'Рыбное хозяйство "Озерное"',
            'stock': 25
        },
        {
            'category': categories.get(slug='fish'),
            'name': 'Креветки тигровые',
            'slug': 'shrimp-tiger',
            'description': 'Крупные тигровые креветки, 500г',
            'price': 899.90,
            'supplier': 'Морепродукты "Океан"',
            'stock': 20
        },
        {
            'category': categories.get(slug='fish'),
            'name': 'Семга слабосоленая',
            'slug': 'salmon-lightly-salted',
            'description': 'Нежная слабосоленая семга, 300г',
            'price': 499.90,
            'supplier': 'Рыбное хозяйство "Северное"',
            'stock': 35
        },
        
        # Бакалея
        {
            'category': categories.get(slug='grocery'),
            'name': 'Рис Басмати',
            'slug': 'rice-basmati',
            'description': 'Индийский рис Басмати, 1кг',
            'price': 189.90,
            'supplier': 'Бакалея "Восток"',
            'stock': 150
        },
        {
            'category': categories.get(slug='grocery'),
            'name': 'Макароны из твердых сортов',
            'slug': 'pasta-durum',
            'description': 'Итальянские макароны, 500г',
            'price': 129.90,
            'supplier': 'Макаронная фабрика "Италпаста"',
            'stock': 200
        },
        {
            'category': categories.get(slug='grocery'),
            'name': 'Оливковое масло Extra Virgin',
            'slug': 'olive-oil-extra',
            'description': 'Оливковое масло первого отжима, 500мл',
            'price': 449.90,
            'supplier': 'Бакалея "Восток"',
            'stock': 80
        },
        
        # Напитки
        {
            'category': categories.get(slug='drinks'),
            'name': 'Апельсиновый сок',
            'slug': 'orange-juice',
            'description': 'Свежевыжатый апельсиновый сок, 1л',
            'price': 199.90,
            'supplier': 'Соковый бар "Фреш"',
            'stock': 120
        },
        {
            'category': categories.get(slug='drinks'),
            'name': 'Минеральная вода',
            'slug': 'mineral-water',
            'description': 'Газированная минеральная вода, 1.5л',
            'price': 69.90,
            'supplier': 'Воды "Кристальные"',
            'stock': 300
        },
        {
            'category': categories.get(slug='drinks'),
            'name': 'Зеленый чай',
            'slug': 'green-tea',
            'description': 'Листовой зеленый чай, 100г',
            'price': 249.90,
            'supplier': 'Чайная компания "Листок"',
            'stock': 90
        },
        
        # Хлеб и выпечка
        {
            'category': categories.get(slug='bakery'),
            'name': 'Хлеб ржаной',
            'slug': 'bread-rye',
            'description': 'Домашний ржаной хлеб, 500г',
            'price': 89.90,
            'supplier': 'Пекарня "Хлебушко"',
            'stock': 100
        },
        {
            'category': categories.get(slug='bakery'),
            'name': 'Булочки сдобные',
            'slug': 'buns-sweet',
            'description': 'Сдобные булочки, 4шт',
            'price': 119.90,
            'supplier': 'Пекарня "Хлебушко"',
            'stock': 150
        },
        
        # Полуфабрикаты
        {
            'category': categories.get(slug='semi-finished'),
            'name': 'Пельмени домашние',
            'slug': 'dumplings-home',
            'description': 'Домашние пельмени с говядиной, 500г',
            'price': 299.90,
            'supplier': 'Цех полуфабрикатов "Быстрое меню"',
            'stock': 80
        },
        {
            'category': categories.get(slug='semi-finished'),
            'name': 'Овощная смесь замороженная',
            'slug': 'vegetable-mix-frozen',
            'description': 'Смесь замороженных овощей, 400г',
            'price': 149.90,
            'supplier': 'Цех полуфабрикатов "Быстрое меню"',
            'stock': 120
        },
        
        # Эко-продукты
        {
            'category': categories.get(slug='eco'),
            'name': 'Яйца деревенские',
            'slug': 'eggs-village',
            'description': 'Деревенские яйца от свободных кур, 10шт',
            'price': 189.90,
            'supplier': 'Эко-ферма "Свободные куры"',
            'stock': 60
        },
        {
            'category': categories.get(slug='eco'),
            'name': 'Мед цветочный',
            'slug': 'honey-floral',
            'description': 'Натуральный цветочный мед, 500г',
            'price': 399.90,
            'supplier': 'Пасека "Медовый рай"',
            'stock': 40
        },
    ]
    
    created_count = 0
    for product_data in products_data:
        product, created = Product.objects.get_or_create(
            slug=product_data['slug'],
            defaults={
                'category': product_data['category'],
                'name': product_data['name'],
                'description': product_data['description'],
                'price': product_data['price'],
                'supplier': product_data['supplier'],
                'stock': product_data['stock'],
                'available': True
            }
        )
        if created:
            created_count += 1
            print(f'Создан товар: {product.name} - {product.price} руб.')
    
    print(f'\nВсего создано товаров: {created_count}')
    return Product.objects.all()

def create_test_user():
    """Создаем тестового пользователя"""
    
    try:
        user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123',
            first_name='Иван',
            last_name='Иванов',
            phone_number='+7 (999) 111-22-33',
            address='г. Москва, ул. Тестовая, д. 1, кв. 1'
        )
        print(f'Создан тестовый пользователь: {user.username}')
        return user
    except:
        user = User.objects.get(username='testuser')
        print(f'Тестовый пользователь уже существует: {user.username}')
        return user

def create_sample_orders(user):
    """Создаем тестовые заказы"""
    
    # Создаем несколько заказов для тестового пользователя
    from django.utils import timezone
    from datetime import timedelta
    
    orders_data = [
        {
            'status': 'DELIVERED',
            'total_cost': 1258.70,
            'delivery_date': timezone.now().date() - timedelta(days=5),
            'delivery_time': '15:00-18:00',
            'items': [
                {'product_slug': 'potato-young', 'quantity': 2},
                {'product_slug': 'tomato-cherry', 'quantity': 1},
                {'product_slug': 'milk-32', 'quantity': 1},
                {'product_slug': 'bread-rye', 'quantity': 1},
            ]
        },
        {
            'status': 'DELIVERY',
            'total_cost': 1899.60,
            'delivery_date': timezone.now().date() + timedelta(days=1),
            'delivery_time': '12:00-15:00',
            'items': [
                {'product_slug': 'chicken-fillet', 'quantity': 1},
                {'product_slug': 'rice-basmati', 'quantity': 1},
                {'product_slug': 'oranges', 'quantity': 2},
                {'product_slug': 'mineral-water', 'quantity': 2},
            ]
        },
        {
            'status': 'ASSEMBLY',
            'total_cost': 749.70,
            'delivery_date': timezone.now().date() + timedelta(days=2),
            'delivery_time': '18:00-21:00',
            'items': [
                {'product_slug': 'yogurt-natural', 'quantity': 3},
                {'product_slug': 'bananas', 'quantity': 2},
                {'product_slug': 'buns-sweet', 'quantity': 1},
            ]
        },
    ]
    
    for order_data in orders_data:
        order = Order.objects.create(
            user=user,
            first_name=user.first_name,
            last_name=user.last_name,
            email=user.email,
            phone=user.phone_number,
            address=user.address,
            status=order_data['status'],
            total_cost=order_data['total_cost'],
            delivery_date=order_data['delivery_date'],
            delivery_time=order_data['delivery_time'],
            comment='Тестовый заказ'
        )
        
        for item_data in order_data['items']:
            try:
                product = Product.objects.get(slug=item_data['product_slug'])
                OrderItem.objects.create(
                    order=order,
                    product=product,
                    price=product.price,
                    quantity=item_data['quantity']
                )
            except Product.DoesNotExist:
                continue
        
        print(f'Создан заказ #{order.id} на сумму {order.total_cost} руб.')
    
    return Order.objects.filter(user=user)

def create_reviews(user, products):
    """Создаем тестовые отзывы"""
    
    reviews_data = [
        {
            'product_slug': 'potato-young',
            'rating': 5,
            'text': 'Отличный молодой картофель! Очень вкусный и свежий.'
        },
        {
            'product_slug': 'tomato-cherry',
            'rating': 4,
            'text': 'Вкусные помидорки, но немного дороговато.'
        },
        {
            'product_slug': 'milk-32',
            'rating': 5,
            'text': 'Молоко как из деревни! Очень вкусное.'
        },
        {
            'product_slug': 'chicken-fillet',
            'rating': 5,
            'text': 'Курочка свежайшая, готовлю детям, всем нравится!'
        },
        {
            'product_slug': 'orange-juice',
            'rating': 4,
            'text': 'Сок вкусный, но хотелось бы побольше.'
        },
    ]
    
    for review_data in reviews_data:
        try:
            product = Product.objects.get(slug=review_data['product_slug'])
            review, created = Review.objects.get_or_create(
                product=product,
                user=user,
                defaults={
                    'rating': review_data['rating'],
                    'text': review_data['text']
                }
            )
            if created:
                print(f'Создан отзыв на товар: {product.name}')
        except Product.DoesNotExist:
            continue
    
    return Review.objects.filter(user=user)

def main():
    """Основная функция"""
    
    print("=" * 50)
    print("Заполнение базы данных тестовыми данными")
    print("=" * 50)
    
    # 1. Создаем категории
    print("\n1. Создание категорий...")
    categories = create_categories()
    print(f"Создано категорий: {categories.count()}")
    
    # 2. Создаем товары
    print("\n2. Создание товаров...")
    products = create_products()
    print(f"Всего товаров в базе: {products.count()}")
    
    # 3. Создаем тестового пользователя
    print("\n3. Создание тестового пользователя...")
    user = create_test_user()
    
    # 4. Создаем тестовые заказы
    print("\n4. Создание тестовых заказов...")
    orders = create_sample_orders(user)
    print(f"Создано заказов: {orders.count()}")
    
    # 5. Создаем отзывы
    print("\n5. Создание тестовых отзывов...")
    reviews = create_reviews(user, products)
    print(f"Создано отзывов: {reviews.count()}")
    
    print("\n" + "=" * 50)
    print("Заполнение базы данных завершено!")
    print("=" * 50)
    print("\nДанные для входа в тестовый аккаунт:")
    print("Логин: testuser")
    print("Пароль: testpass123")
    print("\nДанные для админки (если создавали):")
    print("Логин: admin")
    print("Пароль: [ваш пароль]")

if __name__ == '__main__':
    main()