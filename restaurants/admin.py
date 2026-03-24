from django.contrib import admin
from .models import (
    Category, Location, Restaurant, Review,
    MenuItem, OpeningHours, Favorite, ReviewReply
)


# ---------------------------------------------------------------------------
# MenuItem ve OpeningHours, restoran detay sayfasında inline olarak gösterilsin
# Böylece admin panelde restoran düzenlerken menüsünü ve saatlerini de görebiliriz
# ---------------------------------------------------------------------------
class MenuItemInline(admin.TabularInline):
    model = MenuItem
    extra = 1  # varsayılan olarak 1 boş satır gösterir


class OpeningHoursInline(admin.TabularInline):
    model = OpeningHours
    extra = 1


# ---------------------------------------------------------------------------
# Category admin - slug alanı otomatik doldurulur
# ---------------------------------------------------------------------------
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)


# ---------------------------------------------------------------------------
# Location admin
# ---------------------------------------------------------------------------
@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ('city', 'district')
    list_filter = ('city',)
    search_fields = ('city', 'district')


# ---------------------------------------------------------------------------
# Restaurant admin - en çok kullanacağımız admin sayfası
# inline'lar sayesinde menü ve saat bilgisini aynı sayfada düzenleyebiliyoruz
# ---------------------------------------------------------------------------
@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'location', 'price_range', 'created_by', 'created_at')
    list_filter = ('category', 'price_range', 'location')
    search_fields = ('name', 'description', 'address')
    inlines = [MenuItemInline, OpeningHoursInline]


# ---------------------------------------------------------------------------
# Review admin
# ---------------------------------------------------------------------------
@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('restaurant', 'user', 'rating', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('comment', 'restaurant__name', 'user__username')


# ---------------------------------------------------------------------------
# MenuItem admin
# ---------------------------------------------------------------------------
@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'restaurant', 'price', 'category')
    list_filter = ('category', 'restaurant')
    search_fields = ('name', 'description')


# ---------------------------------------------------------------------------
# OpeningHours admin
# ---------------------------------------------------------------------------
@admin.register(OpeningHours)
class OpeningHoursAdmin(admin.ModelAdmin):
    list_display = ('restaurant', 'day_of_week', 'open_time', 'close_time')
    list_filter = ('day_of_week', 'restaurant')


# ---------------------------------------------------------------------------
# Favorite admin
# ---------------------------------------------------------------------------
@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ('user', 'restaurant', 'added_at')
    list_filter = ('user',)


# ---------------------------------------------------------------------------
# ReviewReply admin
# ---------------------------------------------------------------------------
@admin.register(ReviewReply)
class ReviewReplyAdmin(admin.ModelAdmin):
    list_display = ('review', 'user', 'created_at')
    search_fields = ('comment',)
