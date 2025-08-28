from django.db import models
from django.db.models import Model, CharField, URLField, CASCADE, PROTECT, ForeignKey, PositiveSmallIntegerField, \
    DateTimeField, BigIntegerField, BooleanField, DecimalField, TextField, SET_NULL, ImageField


class User(Model):
    chat_id     = BigIntegerField(primary_key=True)
    username    = CharField(max_length=150, blank=True, null=True)
    full_name   = CharField(max_length=255, blank=True, null=True)
    LANG_CHOICES = [
        ('en', 'English'),
        ('uz', 'Uzbek'),
    ]
    lang        = CharField(max_length=2, choices=LANG_CHOICES, default='en')
    created_at  = DateTimeField(auto_now_add=True)
    updated_at  = DateTimeField(auto_now=True)
    is_admin    = BooleanField(default=False)
    phone_number= CharField(max_length=13, blank=True, null=True)

    def __str__(self):
        return self.username or str(self.chat_id)


class DeleteUser(Model):
    user        = ForeignKey('apps.User', on_delete=SET_NULL,null = True ,related_name='deletions')
    deleted_at  = DateTimeField()
    phone_number= CharField(max_length=13, blank=True, null=True)
    username    = CharField(max_length=150, blank=True, null=True)
    full_name   = CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return f"{self.user} at {self.deleted_at}"


class Category(Model):
    name        = CharField(max_length=100)
    owner       = ForeignKey('apps.User', on_delete=CASCADE, related_name='categories')

    def __str__(self):
        return self.name


class Book(Model):
    MONEY_CHOICES = [
        ('USD', 'US Dollar'),
        ('UZS', 'Uzbek Som'),
        # etc…
    ]
    title       = CharField(max_length=200)
    author      = CharField(max_length=200)
    page        = PositiveSmallIntegerField()
    vol         = CharField(max_length=20)
    price       = DecimalField(max_digits=10, decimal_places=2)
    description = TextField(blank=True)
    created_at  = DateTimeField(auto_now_add=True)
    amount      = PositiveSmallIntegerField(default=1)
    category    = ForeignKey('apps.Category', on_delete=SET_NULL, null=True, related_name='books')
    photo       = ImageField()
    money_type  = CharField(max_length=3, choices=MONEY_CHOICES, default='UZS')

    def __str__(self):
        return self.title


class Order(Model):
    STATUS_CHOICES = [
        ('new', 'New'),
        ('processing', 'Processing'),
        ('done', 'Done'),
        ('cancelled', 'Cancelled'),
    ]
    PAYMENT_CHOICES = [
        ('pending', 'Pending'),
        ('paid', 'Paid'),
        ('failed', 'Failed'),
    ]

    user           = ForeignKey('apps.User', on_delete=CASCADE, related_name='orders')
    status         = CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    payment_status = CharField(max_length=20, choices=PAYMENT_CHOICES, default='pending')

    def __str__(self):
        return f"Order #{self.pk} by {self.user}"


class OrderItem(Model):
    order   = ForeignKey('apps.Order', on_delete=CASCADE, related_name='items')
    book    = ForeignKey('apps.Book', on_delete=PROTECT, related_name='order_items')
    count   = PositiveSmallIntegerField(default=1)

    def __str__(self):
        return f"{self.count}×{self.book.title} in Order #{self.order.pk}"


class Network(Model):
    title   = CharField(max_length=100)
    link    = URLField()

    def __str__(self):
        return self.title
