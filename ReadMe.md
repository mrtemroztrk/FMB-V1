# FlavorMap

Restoran keşfetme ve değerlendirme platformu.
Kullanıcılar restoranları keşfedebilir, menülere göz atabilir, yorum yazabilir ve favori listesi oluşturabilir.

**CSE 220 - Web Programming | Acıbadem Üniversitesi | Spring 2026**

---

## Teknolojiler

| Bileşen | Detay |
|---------|-------|
| Dil | Python 3.10+ |
| Framework | Django 5.2 |
| Veritabanı | SQLite |
| Frontend | Bootstrap 5 |

---

## Kurulum

```bash
# 1. Bağımlılıkları kur
pip install -r requirements.txt

# 2. Veritabanını oluştur
python manage.py migrate

# 3. Örnek verileri yükle
python manage.py seed_data

# 4. Sunucuyu başlat
python manage.py runserver
```

Tarayıcıda **http://127.0.0.1:8000** adresini aç.

---

## Admin Paneli

```
http://127.0.0.1:8000/admin/
Kullanıcı: admin
Şifre:     admin123
```

---

## Proje Yapısı

```
FlavorMap/
├── flavormap/              # Proje ayarları
│   ├── settings.py
│   └── urls.py
├── restaurants/            # Ana uygulama
│   ├── models.py           # 8 model (Restaurant, Review, MenuItem...)
│   ├── views.py            # 5 view fonksiyonu
│   ├── urls.py             # 5 URL pattern
│   ├── admin.py            # Admin panel yapılandırması
│   └── management/commands/
│       └── seed_data.py    # Test verisi oluşturma komutu
├── templates/              # HTML şablonları
│   ├── base.html
│   └── restaurants/
│       ├── index.html
│       ├── restaurant_list.html
│       ├── restaurant_detail.html
│       ├── about.html
│       └── contact.html
└── static/css/style.css    # Özel stiller
```

---

## Sayfalar

| URL | Sayfa |
|-----|-------|
| `/` | Ana sayfa - son eklenen restoranlar |
| `/restaurants/` | Tüm restoranlar listesi |
| `/restaurants/<id>/` | Restoran detay (menü, saatler, yorumlar) |
| `/about/` | Hakkımızda |
| `/contact/` | İletişim |
| `/admin/` | Yönetim paneli |

---

## Veritabanı Modelleri

- **Category** - Restoran kategorileri (Türk Mutfağı, İtalyan, Fast Food...)
- **Location** - Şehir ve ilçe bilgisi
- **Restaurant** - Ana model (ad, açıklama, adres, fiyat aralığı, kategori, lokasyon)
- **Review** - Kullanıcı yorumları (1-5 puan, yorum metni)
- **MenuItem** - Menü öğeleri (ad, fiyat, kategori)
- **OpeningHours** - Çalışma saatleri (gün bazında)
- **Favorite** - Kullanıcı favorileri
- **ReviewReply** - Yorumlara yanıtlar

---

## Ekip

| Üye | Sorumluluk |
|-----|-----------|
| Kişi A | Proje altyapısı, URL routing, seed data |
| Kişi B | Template sistemi, Restaurant modeli, dinamik view'lar |
| Kişi C | Liste/detay sayfaları, Review modeli, admin panel |
