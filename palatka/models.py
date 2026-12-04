from django.db import models


class Category(models.Model):
    category_id = models.AutoField(db_column='CategoryID', primary_key=True)
    category_name = models.TextField(db_column='CategoryName', blank=True, null=True)

    def __str__(self):
        return self.category_name or ""

    class Meta:
        managed = False
        db_table = 'Category'
        verbose_name = "Категория"
        verbose_name_plural = "Категории"


class PodCategory(models.Model):
    podcategory_id = models.AutoField(db_column='PodcategoryID', primary_key=True)
    category = models.ForeignKey(Category, models.DO_NOTHING, db_column='categoryes_id')
    podcategory_name = models.TextField(db_column='PodcategoryName')

    def __str__(self):
        return self.podcategory_name

    class Meta:
        managed = False
        db_table = 'PodCategory'
        verbose_name = "Подкатегория"
        verbose_name_plural = "Подкатегории"


class Suppliers(models.Model):
    supplier_id = models.AutoField(db_column='SupplierID', primary_key=True)
    supplier_name = models.TextField(db_column='SupplierName')

    def __str__(self):
        return self.supplier_name

    class Meta:
        managed = False
        db_table = 'Suppliers'
        verbose_name = "Поставщик"
        verbose_name_plural = "Поставщики"


class Ispolnenie(models.Model):
    ispolnenie_id = models.AutoField(db_column='IspolnenieID', primary_key=True)
    ispolnenie_name = models.TextField(db_column='IspolnenieName')

    def __str__(self):
        return self.ispolnenie_name

    class Meta:
        managed = False
        db_table = 'Ispolnenie'
        verbose_name = "Исполнение (размер/объем)"
        verbose_name_plural = "Исполнения"


class Product(models.Model):
    product_id = models.AutoField(db_column='ProductID', primary_key=True)
    article = models.TextField(db_column='Article', unique=True)
    name = models.TextField(db_column='Name', blank=True, null=True)
    description = models.TextField(db_column='Description', blank=True, null=True)
    pic = models.TextField(db_column='Pic', blank=True, null=True)
    material = models.TextField(db_column='Material', blank=True, null=True)
    price = models.IntegerField(db_column='Price', blank=True, null=True)
    supplier = models.ForeignKey(Suppliers, models.DO_NOTHING, db_column='SuppliersID')
    podcategory = models.ForeignKey(PodCategory, models.DO_NOTHING, db_column='PodcategoryesID')

    def __str__(self):
        return f"{self.article} — {self.name}" if self.name else self.article

    class Meta:
        managed = False
        db_table = 'Product'
        verbose_name = "Товар"
        verbose_name_plural = "Товары"


class IspolnenieTovara(models.Model):
    combinations_id = models.AutoField(db_column='CombinationsID', primary_key=True)
    tovar = models.ForeignKey(Product, models.DO_NOTHING, db_column='TovarsID')
    ispolnenie = models.ForeignKey(Ispolnenie, models.DO_NOTHING, db_column='IspolnenieSID')
    balance = models.IntegerField(db_column='Balance')

    def __str__(self):
        return f"{self.tovar.name} ({self.ispolnenie.ispolnenie_name}) - остаток: {self.balance}"

    class Meta:
        managed = False
        db_table = 'IspolnenieTovara'
        verbose_name = "Исполнение товара (остатки)"
        verbose_name_plural = "Исполнения товаров"


class Roles(models.Model):
    roles_id = models.AutoField(db_column='RolesID', primary_key=True)
    role_name = models.TextField(db_column='RoleName', blank=True, null=True)

    def __str__(self):
        return self.role_name or ""

    class Meta:
        managed = False
        db_table = 'Roles'
        verbose_name = "Роль"
        verbose_name_plural = "Роли"


class Users(models.Model):
    user_id = models.AutoField(db_column='UserID', primary_key=True)
    second_name = models.TextField(db_column='SecondName')
    first_name = models.TextField(db_column='FirstName')
    third_role = models.TextField(db_column='ThirdRole', blank=True, null=True)  # Отчество
    login = models.TextField(db_column='Login', unique=True)
    role = models.ForeignKey(Roles, models.DO_NOTHING, db_column='RoleID', blank=True, null=True)

    def __str__(self):
        third = self.third_role if self.third_role else ""
        return f"{self.second_name} {self.first_name} {third}".strip()

    class Meta:
        managed = False
        db_table = 'Users'
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"


class Order(models.Model):
    order_id = models.AutoField(db_column='OrderID', primary_key=True)
    order_number = models.IntegerField(db_column='OrderNumber', unique=True, verbose_name="Номер заказа")
    client = models.ForeignKey(Users, models.DO_NOTHING, db_column='IDClient', verbose_name="Клиент")
    data_order = models.TextField(db_column='DataOrder', verbose_name="Дата заказа")

    def __str__(self):
        return f"Заказ №{self.order_number} от {self.data_order}"

    @property
    def total_sum(self):
        result = 0
        for position in self.position_set.all():
            result += position.quantity * position.price_order
        return result

    class Meta:
        managed = False
        db_table = 'Order'
        verbose_name = "Заказ"
        verbose_name_plural = "Заказы"


class Position(models.Model):
    position_id = models.AutoField(db_column='PositionID', primary_key=True)
    order = models.ForeignKey(Order, models.DO_NOTHING, db_column='IDOrder', verbose_name="Заказ")
    ispolnenie_tovara = models.ForeignKey(
        IspolnenieTovara,
        models.DO_NOTHING,
        db_column='IDIspolnenieTovara',
        verbose_name="Товар и исполнение"
    )
    # В твоей БД опечатка в названии колонки ('Qauntitiy'), маппим её на нормальное имя поля в Python
    quantity = models.IntegerField(db_column='Qauntitiy', verbose_name="Количество")
    price_order = models.FloatField(db_column='PriceOrder', verbose_name="Цена в заказе")

    def __str__(self):
        return f"Заказ №{self.order.order_number}, позиция: {self.ispolnenie_tovara.tovar.name}"

    class Meta:
        managed = False
        db_table = 'Position'
        verbose_name = "Позиция заказа"
        verbose_name_plural = "Позиции заказа"
