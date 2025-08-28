from unicodedata import category

from rest_framework import serializers
from rest_framework.relations import SlugRelatedField
from rest_framework.serializers import ModelSerializer, CharField, Serializer,FloatField,CharField,IntegerField

from .models import (
    User, DeleteUser, Category,
    Book, Order, OrderItem, Network
)

class UserSerializer(ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'


class DeleteUserSerializer(ModelSerializer):
    class Meta:
        model = DeleteUser
        fields = '__all__'


class MessageSerializer(Serializer):
    message = serializers.CharField()


class CategorySerializer(ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'


class BookSerializer(ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'

class BookEditSerializer(ModelSerializer):
    class Meta:
        model = Book
        fields = 'id','title','description','page','price','vol','category'



class OrderItemSerializer(ModelSerializer):
    book = SlugRelatedField(
        slug_field='title',
        queryset=Book.objects.all()
    )
    class Meta:
        model = OrderItem
        fields = '__all__'


class OrderSerializer(ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    class Meta:
        model = Order
        fields = ['id', 'user', 'status', 'payment_status', 'items']


class NetworkSerializer(ModelSerializer):
    class Meta:
        model = Network
        fields = '__all__'

class OrderStatusSerializer(ModelSerializer):

    class Meta:
        model = Order
        fields = 'payment_status',

class OrderDetailSerializer(ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    user = UserSerializer(read_only=True)
    class Meta:
        model = Order
        fields = 'id','user','status','payment_status','items'

class BookStatsSerializer(Serializer):
    average_pages= FloatField()
    total_books = FloatField()
    most_common_category = CharField()

class OrderStatsSerializer(Serializer):
    total_orders=IntegerField()
    paid_orders = IntegerField()
    pending_orders = IntegerField()