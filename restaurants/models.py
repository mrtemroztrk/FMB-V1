from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator


# ---------------------------------------------------------------------------
# Kategori modeli - restoranlar bir kategoriye ait olabiliyor (Türk, İtalyan vs.)
# ---------------------------------------------------------------------------
class Category(models.Model):
    name = models.CharField(max_length=100)
    # slug alanı URL-friendly versiyonu tutar: örneğin "turk-mutfagi"
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = 'Categories'

    def __str__(self):
        return self.name


# ---------------------------------------------------------------------------
# Lokasyon modeli - şehir ve ilçe bilgisi ayrı tutuldu ki ileride
# hem şehir hem ilçe bazında filtreleme yapabilelim
# ---------------------------------------------------------------------------
class Location(models.Model):
    city = models.CharField(max_length=100)
    district = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.city} / {self.district}"


# ---------------------------------------------------------------------------
# Restaurant modeli - sistemin ana modeli
# ---------------------------------------------------------------------------
class Restaurant(models.Model):
    PRICE_CHOICES = [
        ('€', '€ - Uygun'),
        ('€€', '€€ - Orta'),
        ('€€€', '€€€ - Lüks'),
    ]

    name = models.CharField(max_length=200)
    description = models.TextField()
    address = models.CharField(max_length=300)
    phone = models.CharField(max_length=20)
    # fiyat aralığı choices ile sınırlandırıldı, get_price_range_display() ile okunabilir hali alınır
    price_range = models.CharField(max_length=5, choices=PRICE_CHOICES)
    # kategori silinirse restoran kalmaya devam etsin, sadece kategori null olsun
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='restaurants')
    location = models.ForeignKey(Location, on_delete=models.SET_NULL, null=True, related_name='restaurants')
    # restoranı oluşturan kullanıcı silinirse restoran da silinsin
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='restaurants')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    @property
    def average_rating(self):
        """Restoranın tüm yorumlarının puan ortalamasını hesaplar.
        Hesaplama DB seviyesinde yapılır (aggregate), Python'da değil."""
        from django.db.models import Avg
        avg = self.reviews.aggregate(Avg('rating'))['rating__avg']
        return round(avg, 1) if avg else 0

    @property
    def review_count(self):
        """Toplam yorum sayısı"""
        return self.reviews.count()


# ---------------------------------------------------------------------------
# Review (Yorum) modeli
# unique_together ile bir kullanıcı aynı restorana sadece 1 yorum yazabilir
# ---------------------------------------------------------------------------
class Review(models.Model):
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews')
    # rating 1-5 arası olmalı, validator'lar form ve admin tarafında kontrol sağlar
    rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        # aynı kullanıcı + aynı restoran kombinasyonu tekrar edemez
        unique_together = ('user', 'restaurant')
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} - {self.restaurant.name} ({self.rating}/5)"


# ---------------------------------------------------------------------------
# MenuItem modeli - her restoranın kendi menüsü var
# Restoran silinirse menüsü de silinir (CASCADE)
# ---------------------------------------------------------------------------
class MenuItem(models.Model):
    CATEGORY_CHOICES = [
        ('Ana Yemek', 'Ana Yemek'),
        ('Başlangıç', 'Başlangıç'),
        ('Tatlı', 'Tatlı'),
        ('İçecek', 'İçecek'),
        ('Salata', 'Salata'),
    ]

    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='menu_items')
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)

    def __str__(self):
        return f"{self.name} - {self.price} TL"


# ---------------------------------------------------------------------------
# Çalışma saatleri - haftanın her günü için ayrı kayıt
# unique_together ile aynı güne iki farklı saat girilmesi engellenir
# ---------------------------------------------------------------------------
class OpeningHours(models.Model):
    DAY_CHOICES = [
        (0, 'Pazartesi'),
        (1, 'Salı'),
        (2, 'Çarşamba'),
        (3, 'Perşembe'),
        (4, 'Cuma'),
        (5, 'Cumartesi'),
        (6, 'Pazar'),
    ]

    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='opening_hours')
    # gün bilgisi integer olarak tutuluyor, choices ile okunabilir hali alınır
    day_of_week = models.IntegerField(choices=DAY_CHOICES)
    open_time = models.TimeField()
    close_time = models.TimeField()

    class Meta:
        unique_together = ('restaurant', 'day_of_week')
        ordering = ['day_of_week']
        verbose_name_plural = 'Opening hours'

    def __str__(self):
        return f"{self.restaurant.name} - {self.get_day_of_week_display()}"


# ---------------------------------------------------------------------------
# Favori modeli - kullanıcılar restoranları favorilerine ekleyebilir
# ---------------------------------------------------------------------------
class Favorite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='favorites')
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='favorites')
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'restaurant')

    def __str__(self):
        return f"{self.user.username} -> {self.restaurant.name}"


# ---------------------------------------------------------------------------
# Yoruma yanıt modeli - tek seviye nesting (yanıta yanıt yok)
# ---------------------------------------------------------------------------
class ReviewReply(models.Model):
    review = models.ForeignKey(Review, on_delete=models.CASCADE, related_name='replies')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='review_replies')
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = 'Review replies'
        ordering = ['created_at']

    def __str__(self):
        return f"Yanıt: {self.user.username} -> {self.review}"
