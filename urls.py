from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('category/<int:id>/', views.category_view, name='category'),
    path('medicine/<int:id>/', views.medicine_detail, name='medicine_detail'),
    path('search/', views.search, name='search'),
    path('cart/', views.cart, name='cart'),
    path('add-to-cart/<int:id>/', views.add_to_cart, name='add_to_cart'),
    path('appointments/', views.book_appointment, name='appointments'),
    path('lab-tests/', views.lab_tests, name='lab_tests'),
    path('accounts/', include('django.contrib.auth.urls')),
]
