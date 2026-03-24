"""
flavormap - Ana URL yapılandırması

Tüm restaurant URL'leri include() ile restaurants app'ine yönlendiriliyor.
Admin paneli /admin/ altında erişime açık.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # restaurants app'indeki tüm URL'leri ana dizine bağla
    path('', include('restaurants.urls')),
]
