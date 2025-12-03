from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path('game/<int:game_id>/', views.game_detail, name='game_detail'),
    path('cart/', views.cart_detail, name='cart_detail'),
    path('cart/add/<int:game_id>/', views.cart_add, name='cart_add'),
    path('cart/remove/<int:game_id>/', views.cart_remove, name='cart_remove'),
]