from django.urls import path
from . import views

urlpatterns = [
    # This path calls the 'product_list_view' function from views.py for the homepage
    path('', views.product_list_view, name='product_list'),
    
    # This path calls the 'product_detail_view' function for individual product pages
    path('product/<int:pk>/', views.product_detail_view, name='product_detail'),
]

