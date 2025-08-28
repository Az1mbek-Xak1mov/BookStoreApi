from django.contrib import admin
from django.contrib.admin import ModelAdmin

from apps.models import Category, OrderItem, Order, Book, User, DeleteUser, Network


# Register your models here.
@admin.register(Category)
class CategoryAdmin(ModelAdmin):
    pass
@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    pass

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    pass

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    pass

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    pass

@admin.register(DeleteUser)
class DeleteUserAdmin(admin.ModelAdmin):
    pass

@admin.register(Network)
class NetworkAdmin(admin.ModelAdmin):
    pass

