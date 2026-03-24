"""
seed_data management command

Kullanım: python manage.py seed_data

Projeyi sıfırdan kuran birinin tek komutla demo verilerine sahip olması için
bu komutu yazdık. Kategoriler, lokasyonlar, restoranlar, menüler,
çalışma saatleri ve örnek yorumlar oluşturulur.

get_or_create kullanıyoruz ki komut birden fazla çalıştırılsa bile
aynı veri tekrar oluşturulmasın.
"""
import datetime
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from restaurants.models import (
    Category, Location, Restaurant, Review,
    MenuItem, OpeningHours, ReviewReply
)


class Command(BaseCommand):
    help = 'Veritabanını demo için örnek verilerle doldurur'

    def handle(self, *args, **options):
        self.stdout.write('Seed data oluşturuluyor...')

        # ----- Test kullanıcıları -----
        admin_user, _ = User.objects.get_or_create(
            username='admin',
            defaults={'is_staff': True, 'is_superuser': True, 'email': 'admin@flavormap.com'}
        )
        admin_user.set_password('admin123')
        admin_user.save()

        ahmet, _ = User.objects.get_or_create(
            username='ahmet',
            defaults={'first_name': 'Ahmet', 'last_name': 'Yılmaz', 'email': 'ahmet@test.com'}
        )
        ahmet.set_password('test1234')
        ahmet.save()

        elif_, _ = User.objects.get_or_create(
            username='elif',
            defaults={'first_name': 'Elif', 'last_name': 'Demir', 'email': 'elif@test.com'}
        )
        elif_.set_password('test1234')
        elif_.save()

        mehmet, _ = User.objects.get_or_create(
            username='mehmet',
            defaults={'first_name': 'Mehmet', 'last_name': 'Kaya', 'email': 'mehmet@test.com'}
        )
        mehmet.set_password('test1234')
        mehmet.save()

        zeynep, _ = User.objects.get_or_create(
            username='zeynep',
            defaults={'first_name': 'Zeynep', 'last_name': 'Arslan', 'email': 'zeynep@test.com'}
        )
        zeynep.set_password('test1234')
        zeynep.save()

        self.stdout.write('  Kullanıcılar oluşturuldu.')

        # ----- Kategoriler (5 adet) -----
        categories_data = [
            ('Türk Mutfağı', 'turk-mutfagi', 'Geleneksel Türk yemekleri ve lezzetleri'),
            ('İtalyan', 'italyan', 'Pizza, pasta ve İtalyan mutfağının klasikleri'),
            ('Fast Food', 'fast-food', 'Hızlı yemek seçenekleri'),
            ('Deniz Ürünleri', 'deniz-urunleri', 'Taze balık ve deniz mahsulleri'),
            ('Cafe & Pastane', 'cafe-pastane', 'Kahve, tatlı ve hafif atıştırmalıklar'),
        ]
        categories = {}
        for name, slug, desc in categories_data:
            cat, _ = Category.objects.get_or_create(slug=slug, defaults={'name': name, 'description': desc})
            categories[slug] = cat

        self.stdout.write('  Kategoriler oluşturuldu.')

        # ----- Lokasyonlar (3 adet) -----
        loc_kadikoy, _ = Location.objects.get_or_create(city='İstanbul', district='Kadıköy')
        loc_besiktas, _ = Location.objects.get_or_create(city='İstanbul', district='Beşiktaş')
        loc_cankaya, _ = Location.objects.get_or_create(city='Ankara', district='Çankaya')

        self.stdout.write('  Lokasyonlar oluşturuldu.')

        # ----- Restoranlar (10 adet, farklı kategori ve fiyat aralıklarında) -----
        restaurants_data = [
            {
                'name': 'Sultanahmet Köftecisi',
                'description': '1920\'den beri İstanbul\'un en meşhur köftecisi. Özel baharatlarla hazırlanan köfte ve piyaz ile ünlü.',
                'address': 'Moda Caddesi No: 42, Kadıköy',
                'phone': '0216 345 67 89',
                'price_range': '€',
                'category': categories['turk-mutfagi'],
                'location': loc_kadikoy,
                'created_by': admin_user,
            },
            {
                'name': 'Casa Italia',
                'description': 'İtalya\'dan getirilen malzemelerle hazırlanan otantik İtalyan yemekleri. El yapımı makarna ve ödül kazanmış şarabımız ile hizmetinizdeyiz.',
                'address': 'Barbaros Bulvarı No: 15, Beşiktaş',
                'phone': '0212 987 65 43',
                'price_range': '€€€',
                'category': categories['italyan'],
                'location': loc_besiktas,
                'created_by': ahmet,
            },
            {
                'name': 'Burger Lab',
                'description': 'El yapımı burger çeşitleri, özel soslar ve taze patates kızartması. Gençler arasında en popüler mekan.',
                'address': 'Bağdat Caddesi No: 120, Kadıköy',
                'phone': '0216 444 55 66',
                'price_range': '€€',
                'category': categories['fast-food'],
                'location': loc_kadikoy,
                'created_by': admin_user,
            },
            {
                'name': 'Balık Noktası',
                'description': 'Her gün taze gelen balıklar ile Boğaz\'ın eşsiz manzarası eşliğinde deniz ürünleri keyfi.',
                'address': 'Sahil Yolu No: 8, Beşiktaş',
                'phone': '0212 333 44 55',
                'price_range': '€€€',
                'category': categories['deniz-urunleri'],
                'location': loc_besiktas,
                'created_by': elif_,
            },
            {
                'name': 'Kahve Dünyası',
                'description': 'Taze çekilmiş kahve çeşitleri, ev yapımı tatlılar ve sıcak ortam. Çalışırken veya arkadaş buluşmalarında ideal.',
                'address': 'Tunalı Hilmi Caddesi No: 55, Çankaya',
                'phone': '0312 222 33 44',
                'price_range': '€',
                'category': categories['cafe-pastane'],
                'location': loc_cankaya,
                'created_by': admin_user,
            },
            {
                'name': 'Antep Sofrası',
                'description': 'Gerçek Antep usulü lahmacun, kebap ve baklava. Tüm malzemeler Gaziantep\'ten özel olarak getirilmektedir.',
                'address': 'Atatürk Bulvarı No: 200, Çankaya',
                'phone': '0312 111 22 33',
                'price_range': '€€',
                'category': categories['turk-mutfagi'],
                'location': loc_cankaya,
                'created_by': mehmet,
            },
            {
                'name': 'Pizza Roma',
                'description': 'Taş fırında pişirilmiş Napoli usulü pizzalar. İnce hamur, taze malzeme ve bolca peynir.',
                'address': 'Bahariye Caddesi No: 78, Kadıköy',
                'phone': '0216 555 66 77',
                'price_range': '€€',
                'category': categories['italyan'],
                'location': loc_kadikoy,
                'created_by': ahmet,
            },
            {
                'name': 'Karadeniz Pide',
                'description': 'Karadeniz yöresine özgü pide çeşitleri. Tereyağlı, kuşbaşı, kıymalı ve karışık pide seçenekleri.',
                'address': 'Sıraselviler Caddesi No: 30, Beşiktaş',
                'phone': '0212 777 88 99',
                'price_range': '€',
                'category': categories['turk-mutfagi'],
                'location': loc_besiktas,
                'created_by': admin_user,
            },
            {
                'name': 'Deniz Restaurant',
                'description': 'Premium deniz ürünleri restoranı. Izgara levrek, karidesli makarna ve özel meze tabağı ile meşhurdur.',
                'address': 'Caferağa Mah. Sahil No: 5, Kadıköy',
                'phone': '0216 888 99 00',
                'price_range': '€€€',
                'category': categories['deniz-urunleri'],
                'location': loc_kadikoy,
                'created_by': elif_,
            },
            {
                'name': 'The Coffee House',
                'description': 'Specialty coffee ve brunch menüsü. Avokadolu tost, smoothie bowl ve filtre kahve çeşitleri.',
                'address': 'Akaretler No: 12, Beşiktaş',
                'phone': '0212 666 77 88',
                'price_range': '€€',
                'category': categories['cafe-pastane'],
                'location': loc_besiktas,
                'created_by': zeynep,
            },
        ]

        created_restaurants = []
        for data in restaurants_data:
            r, _ = Restaurant.objects.get_or_create(
                name=data['name'],
                defaults=data
            )
            created_restaurants.append(r)

        self.stdout.write('  Restoranlar oluşturuldu.')

        # ----- Menü öğeleri -----
        # Her restorana 2-3 menü öğesi ekleniyor
        menu_data = {
            'Sultanahmet Köftecisi': [
                ('Izgara Köfte Porsiyon', 'Özel baharatlı dana köfte, yanında pilav', 120, 'Ana Yemek'),
                ('Piyaz', 'Kuru fasulye salatası, tahinli sos', 45, 'Başlangıç'),
                ('Ayran', 'Taze yapım ayran', 20, 'İçecek'),
            ],
            'Casa Italia': [
                ('Spaghetti Carbonara', 'Guanciale, yumurta, pecorino peyniri', 220, 'Ana Yemek'),
                ('Margherita Pizza', 'Mozzarella, domates sosu, fesleğen', 180, 'Ana Yemek'),
                ('Tiramisu', 'Klasik İtalyan tiramisu', 95, 'Tatlı'),
            ],
            'Burger Lab': [
                ('Classic Smash Burger', 'Dana eti, cheddar, turşu, özel sos', 150, 'Ana Yemek'),
                ('Truffle Fries', 'Trüf yağlı patates kızartması', 70, 'Başlangıç'),
                ('Milkshake', 'Çikolatalı veya çilekli milkshake', 55, 'İçecek'),
            ],
            'Balık Noktası': [
                ('Izgara Levrek', 'Taze levrek, roka salatası eşliğinde', 280, 'Ana Yemek'),
                ('Karides Tava', 'Tereyağlı sarımsaklı karides', 240, 'Ana Yemek'),
                ('Deniz Mahsulleri Meze', 'Karışık deniz ürünleri tabağı', 180, 'Başlangıç'),
            ],
            'Kahve Dünyası': [
                ('Latte', 'Sütlü espresso', 45, 'İçecek'),
                ('Cheesecake', 'New York usulü cheesecake', 75, 'Tatlı'),
                ('Sandviç', 'Tavuklu ve avokadolu sandviç', 85, 'Ana Yemek'),
            ],
            'Antep Sofrası': [
                ('Adana Kebap', 'Acı kıymalı kebap, lavaş eşliğinde', 160, 'Ana Yemek'),
                ('Lahmacun', 'İnce hamur, kıymalı lahmacun (2 adet)', 90, 'Ana Yemek'),
                ('Künefe', 'Antep fıstıklı sıcak künefe', 110, 'Tatlı'),
            ],
            'Pizza Roma': [
                ('Quattro Formaggi', 'Dört peynirli pizza', 170, 'Ana Yemek'),
                ('Bruschetta', 'Domatesli ve fesleğen soslu ekmek', 65, 'Başlangıç'),
                ('Panna Cotta', 'Vanilya soslu panna cotta', 80, 'Tatlı'),
            ],
            'Karadeniz Pide': [
                ('Kuşbaşı Pide', 'Dana kuşbaşı etli pide', 130, 'Ana Yemek'),
                ('Karışık Pide', 'Sucuk, kaşar, kıymalı pide', 120, 'Ana Yemek'),
                ('Sütlaç', 'Fırın sütlaç', 50, 'Tatlı'),
            ],
            'Deniz Restaurant': [
                ('Karidesli Risotto', 'Parmesan ve karides risottosu', 250, 'Ana Yemek'),
                ('Ahtapot Salata', 'Izgara ahtapot, zeytin ve roka', 190, 'Salata'),
                ('Somon Füme', 'Taze somon füme, kapari sos', 160, 'Başlangıç'),
            ],
            'The Coffee House': [
                ('Pour Over Coffee', 'El demlemesi filtre kahve', 60, 'İçecek'),
                ('Avokadolu Tost', 'Ekşi mayalı ekmek, avokado, yumurta', 110, 'Ana Yemek'),
                ('Acai Bowl', 'Acai, granola, taze meyveler', 95, 'Tatlı'),
            ],
        }

        for r in created_restaurants:
            if r.name in menu_data:
                for item_name, desc, price, cat in menu_data[r.name]:
                    MenuItem.objects.get_or_create(
                        restaurant=r,
                        name=item_name,
                        defaults={'description': desc, 'price': price, 'category': cat}
                    )

        self.stdout.write('  Menü öğeleri oluşturuldu.')

        # ----- Çalışma saatleri -----
        # Çoğu restoran hafta içi 10-22, hafta sonu 10-23 açık olsun
        for r in created_restaurants:
            for day in range(7):
                if day < 5:
                    open_t = datetime.time(10, 0)
                    close_t = datetime.time(22, 0)
                else:
                    open_t = datetime.time(10, 0)
                    close_t = datetime.time(23, 0)

                OpeningHours.objects.get_or_create(
                    restaurant=r,
                    day_of_week=day,
                    defaults={'open_time': open_t, 'close_time': close_t}
                )

        self.stdout.write('  Çalışma saatleri oluşturuldu.')

        # ----- Yorumlar -----
        # Farklı kullanıcılar farklı restoranlara farklı puanlarla yorum yazıyor
        reviews_data = [
            # (restoran_index, user, rating, comment)
            (0, ahmet, 5, 'Köfte harika, piyaz da çok güzel. Kesinlikle tavsiye ederim.'),
            (0, elif_, 4, 'Lezzet güzel ama bekleme süresi biraz uzun.'),
            (0, mehmet, 5, 'İstanbul\'un en iyi köftecisi, başka yerde bu lezzeti bulamazsınız.'),
            (1, zeynep, 5, 'Pasta muhteşemdi. İtalya\'da yediğimden farksız!'),
            (1, mehmet, 4, 'Ortam ve yemekler güzel ama fiyatlar biraz yüksek.'),
            (2, ahmet, 4, 'Burger lezzetli, soslar özel yapım. Patates de çok iyi.'),
            (2, zeynep, 3, 'Fena değil ama çok kalabalıktı, servis yavaş geldi.'),
            (2, elif_, 5, 'En iyi burger burada, özellikle smash burger muhteşem.'),
            (3, ahmet, 5, 'Balık taptaze, manzara muhteşem. Özel günler için ideal.'),
            (3, mehmet, 4, 'Deniz ürünleri gerçekten kaliteli. Fiyat/performans makul.'),
            (4, elif_, 4, 'Kahve çeşitleri çok iyi, cheesecake favorim oldu.'),
            (4, zeynep, 3, 'Kahveler güzel ama oturma alanı dar, yoğun saatlerde yer bulmak zor.'),
            (5, ahmet, 5, 'Gerçek Antep lezzetleri! Lahmacun ve künefe müthiş.'),
            (5, elif_, 4, 'Kebaplar çok lezzetli, porsiyon da doyurucu.'),
            (6, mehmet, 4, 'Hamur ince ve çıtır, tam istediğim gibi pizza.'),
            (6, zeynep, 5, 'Pizza Roma\'nın Quattro Formaggi\'si efsane!'),
            (7, ahmet, 4, 'Tereyağlı kuşbaşı pide muhteşem. Fiyatı da uygun.'),
            (7, elif_, 5, 'En iyi pide burada yenir. Karışık pide tavsiyemdir.'),
            (8, zeynep, 5, 'Premium restoran. Karidesli risotto hayatımda yediğim en iyi şeydi.'),
            (8, mehmet, 4, 'Çok kaliteli bir mekan. Özel geceler için harika.'),
            (9, ahmet, 4, 'Kahve kalitesi üst düzey. Avokadolu tost da çok güzel.'),
            (9, elif_, 5, 'Brunch için en sevdiğim mekan. Her şeyi taze ve lezzetli.'),
        ]

        for r_idx, user, rating, comment in reviews_data:
            Review.objects.get_or_create(
                restaurant=created_restaurants[r_idx],
                user=user,
                defaults={'rating': rating, 'comment': comment}
            )

        self.stdout.write('  Yorumlar oluşturuldu.')

        # ----- Birkaç yorum yanıtı ekleyelim -----
        # İlk restoranın ilk yorumuna yanıtlar
        try:
            first_review = Review.objects.filter(restaurant=created_restaurants[0]).first()
            if first_review:
                ReviewReply.objects.get_or_create(
                    review=first_review,
                    user=admin_user,
                    defaults={'comment': 'Teşekkür ederiz, bekliyoruz tekrar!'}
                )
        except Exception:
            pass

        self.stdout.write(self.style.SUCCESS(
            'Seed data başarıyla oluşturuldu! '
            '5 kategori, 3 lokasyon, 10 restoran, menüler, saatler ve yorumlar eklendi.'
        ))
