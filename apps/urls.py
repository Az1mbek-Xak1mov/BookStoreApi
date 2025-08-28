# apps/urls.py
from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .views import (
    BookListView, BookDeleteGetUpdateView, BookListFilterView, CategoryListView, CategoryDeleteGetUpdateView,
    OrderListApiView, OrderIdApiView, OrderItemListCreateApiView, OrderItemDetailApiView, UserListCreateApiView,
    UserUpdateDeleteApiView, UserDestroyApiView, DeleteUserApiView, NetworkCreateListApiView, UserOrderListApiView,
    OrderDetailApiView, BooksByCategoryApiView, StatsAboutBooksApiView, StatsOrdersApiView, UserOrderedBooksApiView,
    BookSearchApiView, UserFilterApiView
)

urlpatterns = [

    # # ── Books ──────────────────────────────────────────────────────
    path('book', BookListView.as_view(),name='book-list'),
    path('book/<str:filter>/', BookListFilterView.as_view(),name='book-list'),
    path('books/<int:pk>/', BookDeleteGetUpdateView.as_view(),name='book-detail'),

    # # ── Category ──────────────────────────────────────────────────────
    path('category', CategoryListView.as_view(), name='category-list'),
    path('category/<int:pk>/', CategoryDeleteGetUpdateView.as_view(), name='category-detail'),

    # # ── Order ──────────────────────────────────────────────────────
    path('order',OrderListApiView.as_view(),name='order-list'),
    path('order/<int:pk>/',OrderIdApiView.as_view(),name='order-detail'),

    # # ── OrderItem ──────────────────────────────────────────────────────
    path('order_item', OrderItemListCreateApiView.as_view(), name='order-item-list'),
    path('order/<int:pk>/item', OrderItemDetailApiView.as_view(), name='order-item-detail'),

    # # ── User ──────────────────────────────────────────────────────
    path('user', UserListCreateApiView.as_view(), name='user-list'),
    path('user/<int:pk>/', UserUpdateDeleteApiView.as_view(), name='user-detail'),
    path('user_delete/<int:pk>/',UserDestroyApiView.as_view(),name = 'user-delete'),

    # # ── Delete User ──────────────────────────────────────────────────────
    path('delete_user', DeleteUserApiView.as_view(), name='delete-user-list'),

    # # ── Network ──────────────────────────────────────────────────────
    path('network', NetworkCreateListApiView.as_view(), name='network-list'),

    # # ── Get Other Models By Others ──────────────────────────────────────────────────────
    path('user/<int:pk>/orders', UserOrderListApiView.as_view(), name='user-order-list'),
    path('order/<int:pk>/details', OrderDetailApiView.as_view(), name='order-detail-list'),
    path('category/<int:pk>/books', BooksByCategoryApiView.as_view(), name='order-detail-list'),

    # # ── Stats ──────────────────────────────────────────────────────
    path('book/stats',StatsAboutBooksApiView.as_view(),name='stats-book'),
    path('order/stats',StatsOrdersApiView.as_view(),name='stats-order'),

    # # ── User Books ──────────────────────────────────────────────────────
    path('user/<int:user_id>/books',UserOrderedBooksApiView.as_view(),name='user-book'),

    # # ── Search Book ──────────────────────────────────────────────────────
    path('book/search',BookSearchApiView.as_view(),name = 'search - book'),
    path('user/<str:lang>',UserFilterApiView.as_view(),name = 'filter-user'),
]

urlpatterns += [
    # POST with {"username": "...", "password": "..."}
    # returns {"access": "...", "refresh": "..."}
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    # POST with {"refresh": "..."} to get a new access token
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]