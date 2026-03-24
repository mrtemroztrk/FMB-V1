from django.shortcuts import render, get_object_or_404
from .models import Restaurant, Category


def index(request):
    """Ana sayfa - son eklenen 6 restoranı gösterir"""
    # son eklenen 6 restoran, kategori ve lokasyon bilgisiyle beraber çekilir
    # select_related ile N+1 query problemi önlenir (tek sorgu ile FK verileri gelir)
    restaurants = Restaurant.objects.select_related(
        'category', 'location'
    ).order_by('-created_at')[:6]

    context = {
        'restaurants': restaurants,
    }
    return render(request, 'restaurants/index.html', context)


def restaurant_list(request):
    """Tüm restoranları listeler"""
    # select_related: category ve location FK'larını tek sorguda getirir
    # bu sayede her restoran için ekstra sorgu atılmaz (N+1 önlenir)
    restaurants = Restaurant.objects.select_related(
        'category', 'location'
    ).all()

    # kategori listesini sidebar/filtre için gönderiyoruz
    categories = Category.objects.all()

    context = {
        'restaurants': restaurants,
        'categories': categories,
    }
    return render(request, 'restaurants/restaurant_list.html', context)


def restaurant_detail(request, pk):
    """Tek bir restoranın detay sayfası"""
    # get_object_or_404: restoran bulunamazsa otomatik 404 döner
    # objects.get() kullansaydık try/except yazmamız gerekirdi
    restaurant = get_object_or_404(
        Restaurant.objects.select_related('category', 'location', 'created_by'),
        pk=pk
    )

    # ilişkili verileri ayrı sorgularla çekelim
    reviews = restaurant.reviews.select_related('user').all()
    menu_items = restaurant.menu_items.all()
    opening_hours = restaurant.opening_hours.all()

    context = {
        'restaurant': restaurant,
        'reviews': reviews,
        'menu_items': menu_items,
        'opening_hours': opening_hours,
    }
    return render(request, 'restaurants/restaurant_detail.html', context)


def about(request):
    """Hakkımızda sayfası - statik içerik"""
    return render(request, 'restaurants/about.html')


def contact(request):
    """İletişim sayfası - henüz form işlevi yok, sadece görsel"""
    return render(request, 'restaurants/contact.html')
