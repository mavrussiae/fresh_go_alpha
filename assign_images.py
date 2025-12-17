"""
Скрипт для привязки загруженных изображений к товарам и категориям
"""

import os
import sys
import django
from django.core.files import File

# Настройка Django
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'freshgo_project.settings')
django.setup()

from products.models import Category, Product

def assign_category_images():
    """Привязываем изображения к категориям"""
    
    category_mapping = {
        'vegetables': 'vegetables.jpg',
        'fruits': 'fruits.jpg',
        'dairy': 'milks.jpg',
        'meat': 'meat.jpg',
        'fish': 'fish.jpg',
        'grocery': 'bakaleya.jpg',
        'drinks': 'drinks.jpg',
        'bakery': 'bread.jpg',
        'semi-finished': 'fabricks.jpg', 
        'eco': 'eco.jpg',
    }
    
    print("=" * 50)
    print("Привязка изображений к категориям")
    print("=" * 50)
    
    for slug, filename in category_mapping.items():
        try:
            category = Category.objects.get(slug=slug)
            image_path = f"media/category_images/{filename}"
            
            if os.path.exists(image_path):
                with open(image_path, 'rb') as f:
                    category.image.save(
                        filename,
                        File(f),
                        save=True
                    )
                print(f"✓ Изображение добавлено для категории: {category.name}")
            else:
                print(f"✗ Файл не найден: {image_path}")
                
        except Category.DoesNotExist:
            print(f"✗ Категория не найдена: {slug}")
        except Exception as e:
            print(f"✗ Ошибка при обработке категории {slug}: {e}")

def assign_product_images():
    """Привязываем изображения к товарам"""
    
    # Словарь соответствия slug товаров и имен файлов
    product_mapping = {
        # Овощи
        'potato-young': 'potato.jpg',
        'tomato-cherry': 'tomates.jpg',
        'cucumber-ground': 'pickles.jpg',
        'carrot-fresh': 'carrot.jpg',
        'onion-bulb': 'onion.jpg',
        
        # Фрукты
        'apples-golden': 'apple.jpg',
        'bananas': 'banan.jpg',
        'oranges': 'orange.jpg',
        'strawberry': 'strawberry.jpg',
        'grapes-kishmish': 'grape.jpg',
        
        # Молочные продукты
        'milk-32': 'milk.jpg',
        'cheese-russian': 'chease.jpg',
        'yogurt-natural': 'yogurt.jpg',
        'cottage-cheese-9': 'curd.jpg',
        'sour-cream-20': 'cream.jpg',
        
        # Мясо и птица
        'chicken-fillet': 'chicken.jpg',
        'beef-tenderloin': 'beef.jpg',
        'pork-neck': 'pork.jpg',
        'chicken-mince': 'farsh.jpg',
        'sausage-doctor': 'doktorskaya.jpg',
        
        # Рыба и морепродукты
        'trout-fresh': 'forel.jpg',
        'shrimp-tiger': 'shrimp.jpg',
        'salmon-lightly-salted': 'semga.jpg',
        
        # Бакалея
        'rice-basmati': 'rice.jpg',
        'pasta-durum': 'maccarons.jpg',
        'olive-oil-extra': 'oil.jpg',
        
        # Напитки
        'orange-juice': 'orange_juice.jpg',
        'mineral-water': 'water.jpg',
        'green-tea': 'tea.jpg',
        
        # Хлеб и выпечка
        'bread-rye': 'black_bread.jpg',
        'buns-sweet': 'white_bread.jpg',
        
        # Полуфабрикаты
        'dumplings-home': 'pelmeni.jpg',
        'vegetable-mix-frozen': 'vegetables.jpg',
        
        # Эко-продукты
        'eggs-village': 'eggs.jpg',
        'honey-floral': 'honey.jpg',
    }
    
    print("\n" + "=" * 50)
    print("Привязка изображений к товарам")
    print("=" * 50)
    
    success_count = 0
    error_count = 0
    
    for slug, filename in product_mapping.items():
        try:
            product = Product.objects.get(slug=slug)
            image_path = f"media/product_images/{filename}"
            
            if os.path.exists(image_path):
                with open(image_path, 'rb') as f:
                    product.image.save(
                        filename,
                        File(f),
                        save=True
                    )
                print(f"✓ Изображение добавлено для товара: {product.name}")
                success_count += 1
            else:
                print(f"✗ Файл не найден: {image_path}")
                error_count += 1
                
        except Product.DoesNotExist:
            print(f"✗ Товар не найден: {slug}")
            error_count += 1
        except Exception as e:
            print(f"✗ Ошибка при обработке товара {slug}: {e}")
            error_count += 1
    
    return success_count, error_count

def check_unassigned_products():
    """Проверяем товары без изображений"""
    
    products_without_images = Product.objects.filter(image='') | Product.objects.filter(image__isnull=True)
    
    print("\n" + "=" * 50)
    print("Товары без изображений")
    print("=" * 50)
    
    if products_without_images.exists():
        print(f"Найдено товаров без изображений: {products_without_images.count()}")
        for product in products_without_images:
            print(f"  - {product.name} (slug: {product.slug})")
    else:
        print("Все товары имеют изображения!")

def main():
    """Основная функция"""
    
    # Проверяем существование папок
    if not os.path.exists("media/product_images"):
        print("ОШИБКА: Папка media/product_images не существует!")
        print("Создайте папку и загрузите в нее изображения товаров")
        return
    
    if not os.path.exists("media/category_images"):
        print("ОШИБКА: Папка media/category_images не существует!")
        print("Создайте папку и загрузите в нее изображения категорий")
        return
    
    # Привязываем изображения
    assign_category_images()
    
    success, errors = assign_product_images()
    
    check_unassigned_products()
    
    print("\n" + "=" * 50)
    print("РЕЗУЛЬТАТЫ:")
    print("=" * 50)
    print(f"Успешно привязано изображений к товарам: {success}")
    print(f"Ошибок/не найдено: {errors}")
    print("\nЗапустите сервер и проверьте результат:")
    print("python manage.py runserver")
    print("\nСсылки для проверки:")
    print("1. Категории: http://127.0.0.1:8000/products/")
    print("2. Пример товара: http://127.0.0.1:8000/products/vegetables/potato-young/")

if __name__ == '__main__':
    main()