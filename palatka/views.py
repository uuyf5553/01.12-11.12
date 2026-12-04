from datetime import date
from decimal import Decimal, ROUND_HALF_UP
from django.db.models import Sum
from django.shortcuts import render
from .models import Product, Position


def product_catalog(request):
    # Учебная дата по ТЗ: 1 июня 2027 года
    current_study_date = date(2027, 6, 1)
    may_start = '2027-05-01'
    may_end = '2027-05-31'

    # Находим ID товаров, у которых хотя бы одно исполнение заказывали в мае 2027
    may_ordered_product_ids = set(
        Position.objects.filter(
            order__data_order__gte=may_start,
            order__data_order__lte=may_end
        ).values_list('ispolnenie_tovara__tovar_id', flat=True)
    )

    # Загружаем товары, сразу подтягивая связи и считая сумму остатков по всем исполнениям
    products_queryset = Product.objects.select_related(
        'supplier',
        'podcategory__category'
    ).annotate(
        total_balance=Sum('ispolnenietovara__balance')
    )

    catalog_items = []

    for product in products_queryset:
        # Если исполнений у товара нет, считаем остаток равным 0
        balance = product.total_balance if product.total_balance is not None else 0

        # Определение текстового статуса наличия
        if balance > 5:
            stock_status = "много"
        else:
            stock_status = "мало"

        # Флаг подсветки карточки (остаток от 0 до 3 включительно)
        is_low_stock_highlight = (0 <= balance <= 3)

        # Расчет цены с учетом скидки
        base_price = Decimal(product.price or 0)
        has_discount = product.product_id not in may_ordered_product_ids

        if has_discount:
            discounted_price = base_price * Decimal('0.75')
            final_price = discounted_price.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        else:
            final_price = base_price.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

        # Картинка или заглушка
        image_name = product.pic if product.pic else 'picture.png'

        catalog_items.append({
            'product': product,
            'image_name': image_name,
            'category_name': product.podcategory.category.category_name,
            'supplier_name': product.supplier.supplier_name,
            'stock_status': stock_status,
            'is_low_stock_highlight': is_low_stock_highlight,
            'base_price': base_price,
            'final_price': final_price,
            'has_discount': has_discount,
        })

    context = {
        'catalog_items': catalog_items,
        'study_date': current_study_date,
    }
    return render(request, 'home.html', context)
