from django.contrib import admin
from .models import (
    Category,
    PodCategory,
    Suppliers,
    Ispolnenie,
    Product,
    IspolnenieTovara,
    Roles,
    Users,
    Order,
    Position,
)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('category_id', 'category_name')
    search_fields = ('category_name',)


@admin.register(PodCategory)
class PodCategoryAdmin(admin.ModelAdmin):
    list_display = ('podcategory_id', 'podcategory_name', 'category')
    list_filter = ('category',)
    search_fields = ('podcategory_name',)


@admin.register(Suppliers)
class SuppliersAdmin(admin.ModelAdmin):
    list_display = ('supplier_id', 'supplier_name')
    search_fields = ('supplier_name',)


@admin.register(Ispolnenie)
class IspolnenieAdmin(admin.ModelAdmin):
    list_display = ('ispolnenie_id', 'ispolnenie_name')
    search_fields = ('ispolnenie_name',)


class IspolnenieTovaraInline(admin.TabularInline):
    model = IspolnenieTovara
    extra = 1


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('article', 'name', 'supplier', 'podcategory', 'price')
    list_filter = ('supplier', 'podcategory__category', 'podcategory')
    search_fields = ('article', 'name', 'material')
    inlines = [IspolnenieTovaraInline]


@admin.register(IspolnenieTovara)
class IspolnenieTovaraAdmin(admin.ModelAdmin):
    list_display = ('combinations_id', 'tovar', 'ispolnenie', 'balance')
    list_filter = ('ispolnenie',)
    search_fields = ('tovar__name', 'tovar__article')


@admin.register(Roles)
class RolesAdmin(admin.ModelAdmin):
    list_display = ('roles_id', 'role_name')


@admin.register(Users)
class UsersAdmin(admin.ModelAdmin):
    list_display = ('user_id', 'second_name', 'first_name', 'third_role', 'login', 'role')
    list_filter = ('role',)
    search_fields = ('second_name', 'first_name', 'login')


class PositionInline(admin.TabularInline):
    model = Position
    extra = 1


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('order_number', 'client', 'data_order', 'get_total_sum')
    list_filter = ('data_order',)
    search_fields = ('order_number', 'client__second_name', 'client__login')
    inlines = [PositionInline]

    @admin.display(description='Сумма заказа (руб.)')
    def get_total_sum(self, obj):
        return obj.total_sum


@admin.register(Position)
class PositionAdmin(admin.ModelAdmin):
    list_display = ('position_id', 'order', 'ispolnenie_tovara', 'quantity', 'price_order')
    search_fields = ('order__order_number', 'ispolnenie_tovara__tovar__name')
