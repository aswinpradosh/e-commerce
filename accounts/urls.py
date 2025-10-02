from django.urls import path
from . import views
from accounts.views import products_view 
from accounts.views import home_view
from accounts.views import login_view
urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('order-history/', views.order_history_view, name='order_history'),
    path('cart/', views.cart_view, name='cart'),
    path('products/', products_view, name='products'),  # <--- add this line
    path('', home_view, name='home'),  # assuming you have a home_view
    path('products/', views.products_view, name='products'),
    path('products/delete/<int:product_id>/', views.delete_product, name='delete_product'),
    path('templates/accounts/login/', login_view, name='login'),
    path('cart/', views.cart_view, name='cart'),
    path('cart/add/<int:product_id>/', views.cart, name='add_to_cart'),
    path('cart/remove/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),
]
