from unicodedata import category

from django.db.models import Avg, Count, Q
from django.utils import timezone
from drf_spectacular.utils import extend_schema
from rest_framework import viewsets, status
from rest_framework.generics import ListAPIView, ListCreateAPIView, RetrieveUpdateDestroyAPIView, RetrieveAPIView, \
    RetrieveUpdateAPIView, DestroyAPIView
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet
from yaml import serialize

from .models import (
    User, DeleteUser, Category,
    Book, Order, OrderItem, Network
)
from .serializers import (
    UserSerializer, DeleteUserSerializer, CategorySerializer,
    BookSerializer, OrderSerializer, OrderItemSerializer, NetworkSerializer, BookEditSerializer, OrderStatusSerializer,
    MessageSerializer, OrderDetailSerializer, BookStatsSerializer, OrderStatsSerializer
)


#Category View
@extend_schema(tags=["Category"])
class CategoryListView(ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


@extend_schema(tags=["Category"])
class CategoryDeleteGetUpdateView(RetrieveUpdateDestroyAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


#Book View
@extend_schema(tags=["Book"])
class BookListView(ListCreateAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    def get_queryset(self):
        qs = super().get_queryset()
        category_id = self.request.query_params.get('category_id')
        if category_id is not None:
            qs = qs.filter(category_id=category_id)
        money_type = self.request.query_params.get('money_type')
        if money_type is not None:
            qs = qs.filter(money_type=money_type)
        return qs

@extend_schema(tags=["Book"])
class BookDeleteGetUpdateView(RetrieveUpdateDestroyAPIView):
    queryset = Book.objects.all()
    serializer_class = BookEditSerializer

"""
GET /api/v1/book/available
Tavsif: Faqat mavjud kitoblarni olish (amount > 0).
Serializer topshirig'i:
BookSerializer dan foydalaniladi.

Alohida class View ochildi filterlaruchun
"""

@extend_schema(tags=["Book"])
class BookListFilterView(ListAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    http_method_names = ['get']

    def get_queryset(self):
        qs = super().get_queryset()
        status = self.request.query_param.get('filter')
        if status=='available':
            qs=qs.filter(amount__gt=0)
        return qs



#Oder View
@extend_schema(tags=['Order'])
class OrderListApiView(ListCreateAPIView):
    queryset =  Order.objects.all()
    serializer_class = OrderSerializer
    def get_queryset(self):
        qs = super().get_queryset()
        user_id = self.request.query_params.get('user_id')
        if user_id is not None:
            qs = qs.filter(user_id=user_id)
        payment_status = self.request.query_params.get('payment_status')
        if payment_status is not None:
            qs = qs.filter(payment_status=payment_status)
        return qs

@extend_schema(tags=['Order'])
class OrderIdApiView(RetrieveUpdateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderStatusSerializer

    def patch(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)


#Oder Items View
@extend_schema(tags=['Order-Item'])
class OrderItemListCreateApiView(ListCreateAPIView):
    queryset = OrderItem.objects.all()
    serializer_class = OrderItemSerializer

@extend_schema(tags=['Order-Item'])
class OrderItemDetailApiView(RetrieveAPIView):
    queryset = OrderItem.objects.all()
    serializer_class = OrderItemSerializer

#Users View
@extend_schema(tags=['User'])
class UserListCreateApiView(ListCreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer

    def get_queryset(self):
        qs = super().get_queryset()
        username = self.request.query_params.get('username')
        if username is not None:
            qs=qs.filter(username=username)
        return qs

@extend_schema(tags=['User'])
class UserUpdateDeleteApiView(RetrieveUpdateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer


@extend_schema(tags=['User'])
class UserDestroyApiView(DestroyAPIView):
    queryset = User.objects.all()
    serializer_class = MessageSerializer

    def destroy(self, request, *args, **kwargs):
        user = self.get_object()
        DeleteUser.objects.create(
            user=user,
            phone_number=user.phone_number,
            username=user.username,
            full_name=user.full_name,
            deleted_at=timezone.now()
        )
        user.delete()

        data = {'message': f'User {user.pk} has been soft‑deleted.'}
        serializer = self.get_serializer(data=data)
        serializer.is_valid(raise_exception=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


#Delete Users View
@extend_schema(tags=['Delete-User'])
class DeleteUserApiView(ListAPIView):
    queryset = DeleteUser.objects.all()
    serializer_class = DeleteUserSerializer

#Networks View
@extend_schema(tags=['Network'])
class NetworkCreateListApiView(ListCreateAPIView):
    queryset = Network.objects.all()
    serializer_class = NetworkSerializer




#Get Other Models By Others View
@extend_schema(tags=['Filter-Order'])
class UserOrderListApiView(ListAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    def get_queryset(self):
        qs=super().get_queryset()
        return qs.filter(user_id = self.kwargs.get('pk'))


@extend_schema(tags=['Filter-Order'])
class OrderDetailApiView(ListAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderDetailSerializer

    def get_queryset(self):
        qs=super().get_queryset()
        return qs.filter(id = self.kwargs.get('pk'))

@extend_schema(tags=['Get-Book-By-Category'])
class BooksByCategoryApiView(ListAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

    def get_queryset(self):
        qs=super().get_queryset()
        return qs.filter(category_id=self.kwargs.get('pk'))

#Stats View
@extend_schema(tags=['Statistics'])
class StatsAboutBooksApiView(APIView):

    def get(self,request,*args,**kwargs):

        stats = Book.objects.aggregate(
            average_pages=Avg('page'),
            total_books=Count('id')
        )
        top=(Book.objects.values('category__name').annotate(count=Count('id')).order_by('-count').first())
        stats['most_common_category'] = top['category__name']
        serializer = BookStatsSerializer(stats)
        return Response(serializer.data)

@extend_schema(tags=['Statistics'])
class StatsOrdersApiView(APIView):

    def get(self,request,*args,**kwargs):
        stats=Order.objects.aggregate(
            total_orders=Count('id'),
            paid_orders = Count('id',filter=Q(payment_status='paid')),
            pending_orders = Count('id',filter=Q(payment_status = 'pending'))
        )
        serializer = OrderStatsSerializer(stats)
        return Response(serializer.data)

@extend_schema(tags=['Books-User'])
class UserOrderedBooksApiView(ListAPIView):
    serializer_class = BookSerializer

    def get_queryset(self):
        user_id = self.kwargs.get('user_id')
        return (
            Book.objects
            .filter(order_items__order__user_id=user_id)
            .distinct()
        )

@extend_schema(tags=['Search Book Title'])
class BookSearchApiView(ListAPIView):
    serializer_class = BookSerializer

    def get_queryset(self):
        qs = Book.objects.all()
        title  = self.request.query_params.get('title')
        if title:
            qs = qs.filter(title__contains=title)
        author  = self.request.query_params.get('author')
        if author:
            qs = qs.filter(author__contains=author)
        return qs
@extend_schema(tags=['Filter User'])
class UserFilterApiView(ListAPIView):
    serializer_class = UserSerializer

    def get_queryset(self):
        qs=User.objects.all()
        lang=self.request.query_params.get('lang')
        if lang:
            qs = qs.filter(lang=lang)
        return qs

