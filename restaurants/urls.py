"""
restaurants app - URL tanımları

5 temel sayfa için URL pattern'leri:
  - Ana sayfa (home)
  - Restoran listesi
  - Restoran detayı (pk ile)
  - Hakkımızda
  - İletişim
"""
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('restaurants/', views.restaurant_list, name='restaurant_list'),
    path('restaurants/<int:pk>/', views.restaurant_detail, name='restaurant_detail'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
]
